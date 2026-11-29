"""Reference bsp-upgrade host adapter. It never owns or stops the backend process."""
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.parse import urlsplit, urlencode, quote

import httpx
from ..core.integration import CONTRACT_VERSION, resolve_patterns
from ..core.models import TestError
from ..core.diagnostics import DiagnosticRecorder


class SystemdService:
    """Installed unit, fixed argv, no shell; lifecycle outlives plugin requests."""
    def __init__(self, unit='bsp-gui-test.service', *, user=False):
        if not re.fullmatch(r'[A-Za-z0-9_.@-]+\.service', unit):
            raise ValueError('Expected an installed systemd service unit')
        self.unit, self.user = unit, user

    def start(self):
        subprocess.run(['systemctl', *(['--user'] if self.user else []), 'start', self.unit],
                       check=True, timeout=30, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL, shell=False)


class PluginClient:
    def connector_mirror(self):
        return self.request('GET', '/api/v1/gui-test/live/connector/mirror')

    def connector_command(self, action, body, *, key, snapshot):
        """Reuse key + the original snapshot on uncertain HTTP acceptance."""
        projection = snapshot['projection']
        return self.request('POST', '/api/v1/gui-test/live/connector/mirror/commands', {
            'idempotency_key': key, 'runner_id': snapshot['inventory']['runner_id'],
            'session_id': projection['session_id'], 'revision': projection['revision'],
            'action': action, 'body': body})

    def connector_command_receipt(self, command_id):
        if not re.fullmatch(r'[a-f0-9]{32}', command_id):
            raise ValueError('Invalid mirror command ID')
        return self.request('GET', '/api/v1/gui-test/live/connector/mirror/commands/' + command_id)

    def acknowledge_unknown_connector_command(self, command_id, *, snapshot, expected_updated_at):
        if not re.fullmatch(r'[a-f0-9]{32}', command_id):
            raise ValueError('Invalid mirror command ID')
        return self.request('POST', '/api/v1/gui-test/live/connector/mirror/commands/' + command_id + '/abandon', {
            'runner_id': snapshot['inventory']['runner_id'], 'session_id': snapshot['projection']['session_id'],
            'expected_updated_at': expected_updated_at})

    def __init__(self, url, token=None, expected_identity=None, *, client=None, starter=None, clock=time.monotonic, sleep=time.sleep,
                 log_dir=None, diagnostic_callback=None, diagnostics=None):
        parsed = urlsplit(url)
        if (parsed.scheme != 'http' or parsed.hostname not in {'localhost', '127.0.0.1'} or parsed.path not in {'', '/'} or
                parsed.username or parsed.password or parsed.query or parsed.fragment):
            raise ValueError('Use the loopback service endpoint')
        self.url, self.expected = url.rstrip('/'), dict(expected_identity or {})
        required = {'runtime_id', 'package_version'}
        if not required <= self.expected.keys():
            raise ValueError('Pin stable runtime/package identity')
        self.client = client or httpx.Client(timeout=5, follow_redirects=False, trust_env=False)
        self.starter, self.clock, self.sleep = starter, clock, sleep
        self.diagnostics = diagnostics or DiagnosticRecorder(log_dir, diagnostic_callback)
        self.last_diagnostic = None

    def _diagnostic_error(self, code, phase, cause, hint, *, started=None, attempt=1, correlation_id=None, status=503):
        self.last_diagnostic = self.diagnostics.record(phase, self.url, code, cause, hint, attempt=attempt,
            duration_ms=(self.clock() - started) * 1000 if started is not None else 0, correlation_id=correlation_id)
        error = TestError(cause + ' ' + hint, code, status)
        error.diagnostic = self.last_diagnostic
        return error

    def request(self, method, path, body=None, key=None, *, diagnostic_attempt=1, correlation_id=None, text_response=False):
        headers = {'X-Bsp-Service': 'plugin', 'X-Bsp-Client': 'dashboard',
                   'X-Bsp-Runtime-Id': self.expected['runtime_id'],
                   'X-Bsp-Package-Version': self.expected['package_version']}
        if getattr(self, 'service_scope', None):
            headers['X-Bsp-Scope'] = self.service_scope
        if key is not None:
            if not isinstance(key, str) or not 1 <= len(key) <= 180:
                raise ValueError('Reuse a stable idempotency key for one execution intent')
            headers['Idempotency-Key'] = key
        started = self.clock()
        try:
            response = self.client.request(method, self.url + path, headers=headers,
                                           **({'json': body} if body is not None else {}))
        except httpx.TransportError:
            raise self._diagnostic_error('SERVICE_CONNECTION_FAILED', 'backend-connect', 'GUI Test backend connection failed.',
                'Check the installed service, loopback port and service logs; retry with the same request key.',
                started=started, attempt=diagnostic_attempt, correlation_id=correlation_id) from None
        if response.status_code not in {200, 202}:
            code = 'SERVICE_AUTH_FAILED' if response.status_code in {401, 403} else 'INTEGRATION_REJECTED'
            try:
                rejection = response.json()
            except ValueError:
                rejection = {}
            if response.status_code == 409 and isinstance(rejection, dict) and isinstance(rejection.get('code'), str):
                raise TestError(rejection.get('message', 'Revision conflict'), rejection['code'], 409)
            if (response.status_code not in {401, 403} and isinstance(rejection, dict)
                    and isinstance(rejection.get('code'), str)
                    and re.fullmatch(r'[A-Z][A-Z0-9_]{0,79}', rejection['code'])):
                from ..connector.logs import redact
                message = rejection.get('message')
                message = redact(message)[:4000] if isinstance(message, str) else 'Service rejected the request.'
                raise self._diagnostic_error(rejection['code'], 'backend-request', message,
                    'Inspect the current settings and execution state before retrying.', started=started,
                    attempt=diagnostic_attempt, correlation_id=correlation_id, status=response.status_code)
            raise self._diagnostic_error(code, 'backend-auth' if code == 'SERVICE_AUTH_FAILED' else 'backend-request',
                'GUI Test backend rejected the request.', 'Check the loopback address, plugin client/service versions and integration configuration.',
                started=started, attempt=diagnostic_attempt, correlation_id=correlation_id, status=response.status_code)
        if text_response:
            return response.text
        try:
            return response.json()
        except ValueError:
            raise self._diagnostic_error('SERVICE_RESPONSE_INVALID', 'backend-response', 'GUI Test returned an invalid response.',
                'Check that the configured port belongs to the matching GUI Test package.', started=started,
                attempt=diagnostic_attempt, correlation_id=correlation_id) from None

    def connector_test_status(self):
        """Read the selected common TC folder without preparing or starting a Run."""
        return self.request('GET', '/api/v1/gui-test/live/connector/test-status')

    def connector_inventory(self):
        # Discovery stays usable before TC/flash execution defaults are ready.
        value = self.request('GET', '/api/v1/gui-test/live/connector/inventory')
        if self.expected.get('runner_id') is not None and value.get('runner_id') != self.expected['runner_id']:
            raise TestError('Connector identity mismatch', 'RUNNER_CHANGED')
        return value

    def board_console(self):
        # Read-only discovery; execution still uses strict health/preparation pins.
        value = self.request('GET', '/api/v1/gui-test/live/connector/console')
        if self.expected.get('runner_id') is not None and value.get('runner_id') != self.expected['runner_id']:
            raise TestError('Console identity mismatch', 'RUNNER_CHANGED')
        return value

    def connector_errors(self, after=0, *, epoch=None):
        if type(after) is not int or after < 0: raise ValueError('Invalid error cursor')
        query = {'after': after}
        if epoch is not None:
            query['epoch'] = epoch
        return self.request('GET', '/api/v1/gui-test/live/connector/errors?' + urlencode(query))

    def health(self, *, attempt=1, correlation_id=None):
        started = self.clock()
        health = self.request('GET', '/api/v1/health', diagnostic_attempt=attempt, correlation_id=correlation_id)
        if health.get('integration_contract_version') != CONTRACT_VERSION or any(health.get(k) != v for k, v in self.expected.items() if k != 'config_revision'):
            raise self._diagnostic_error('SERVICE_IDENTITY_MISMATCH', 'backend-identity',
                'Existing service identity/configuration does not match this plugin.',
                'Check runtime, package, contract, config and Runner identity; use the installed matching service.', started=started,
                attempt=attempt, correlation_id=correlation_id)
        if not health.get('service_instance_id') or type(health.get('worker_epoch')) is not int or not health.get('worker_running'):
            raise self._diagnostic_error('SERVICE_NOT_READY', 'backend-worker', 'GUI worker is not ready.',
                'Check the worker OS lock and service startup/recovery logs.', started=started,
                attempt=attempt, correlation_id=correlation_id)
        self.last_diagnostic = self.diagnostics.record('backend-ready', self.url, 'READY', 'GUI Test service identity and worker verified.',
            'Use existing Run ID/key when reconnecting.', attempt=attempt, duration_ms=(self.clock() - started) * 1000,
            correlation_id=correlation_id)
        return health

    def ensure_service(self, timeout=30):
        from uuid import uuid4
        correlation = uuid4().hex
        try:
            return self.health(correlation_id=correlation)
        except TestError as exc:
            if exc.code != 'SERVICE_CONNECTION_FAILED':
                raise
            if self.starter is None:
                raise
        # Identity/authentication failures never start a second competing service.
        try:
            self.starter.start()
        except Exception:
            raise self._diagnostic_error('SERVICE_START_FAILED', 'backend-start', 'Installed GUI Test service could not be started.',
                'Check the installed service name, service-account permissions and supervisor logs.', correlation_id=correlation) from None
        deadline = self.clock() + timeout
        attempt = 2
        while self.clock() < deadline and attempt <= 6:
            try:
                return self.health(attempt=attempt, correlation_id=correlation)
            except TestError as exc:
                if exc.code not in {'SERVICE_CONNECTION_FAILED', 'SERVICE_NOT_READY'}:
                    raise
                self.sleep(min(2 ** (attempt - 2), 8, max(0, deadline - self.clock())))
                attempt += 1
        raise self._diagnostic_error('SERVICE_NOT_READY', 'backend-start', 'Installed service did not become ready.',
            'Inspect service startup, worker recovery and connection logs at the diagnostic path.', attempt=attempt - 1,
            correlation_id=correlation)

    def preview(self, installer_path, patterns):
        return self.request('POST', '/api/v1/gui-test/live/integration/preview',
                            {'installer_path': installer_path, 'tc_patterns': patterns})

    def browser_access(self, scopes=None):
        """Short-lived read-only bootstrap URL, containing no service credential."""
        value = self.request('POST', '/api/v1/gui-test/live/integration/browser-session',
                             {'scopes': scopes} if scopes is not None else None)
        return value | {'url': self.url + value['path']}

    def settings(self):
        return self.request('GET', '/api/v1/gui-test/live/integration/settings')

    def source(self):
        return self.request('GET', '/api/v1/gui-test/live/source')

    def inspect_source(self, location, *, kind='server-folder'):
        return self.request('POST', '/api/v1/gui-test/live/source/inspect', {'kind': kind, 'location': location})

    def apply_source(self, inspection_id, expected_version, *, ref=None):
        return self.request('PUT', '/api/v1/gui-test/live/source',
                            {'inspection_id': inspection_id, 'expected_version': expected_version, 'ref': ref})

    def catalog(self, branch=None):
        return self.request('GET', '/api/v1/gui-test/live/catalog' +
                            ('?' + urlencode({'branch': branch}) if branch is not None else ''))

    def runs(self):
        return self.request('GET', '/api/v1/gui-test/live/runs')

    def command_profiles(self):
        return self.request('GET', '/api/v1/gui-test/live/integration/profiles/commands')

    def save_command_profile(self, name, template, *, expected_revision=None):
        return self.request('PUT', '/api/v1/gui-test/live/integration/profiles/commands/' + quote(name, safe=''),
                            dict(template, expected_revision=expected_revision))

    def flash_profiles(self):
        return self.request('GET', '/api/v1/gui-test/live/integration/profiles/flash')

    def flash_setup(self, *, discover_devices=False):
        return self.request('POST' if discover_devices else 'GET',
                            '/api/v1/gui-test/live/integration/profiles/flash/' +
                            ('discover-devices' if discover_devices else 'discovery'))

    def save_flash_profile(self, name, profile, *, runner_id, expected_revision, expected_profile_revision=None):
        return self.request('PUT', '/api/v1/gui-test/live/integration/profiles/flash/' + quote(name, safe=''),
                            {'profile': profile, 'runner_id': runner_id, 'expected_revision': expected_revision,
                             'expected_profile_revision': expected_profile_revision})

    def select_profile(self, kind, name, *, revision, expected_settings_revision):
        if kind not in {'commands', 'flash'}:
            raise ValueError('Expected commands or flash profile')
        return self.request('POST', '/api/v1/gui-test/live/integration/profiles/' + kind + '/' + quote(name, safe='') + '/select',
                            {'revision': revision, 'expected_settings_revision': expected_settings_revision})

    @staticmethod
    def _run_path(run_id, *, integration=False):
        if not isinstance(run_id, str) or not re.fullmatch('[a-f0-9]{32}', run_id):
            raise ValueError('Invalid Run ID')
        return '/api/v1/gui-test/live/' + ('integration/' if integration else '') + 'runs/' + run_id

    def action(self, run_id, action, *, key, expected_version, data=None):
        if action not in {'pause', 'resume', 'cancel', 'reconcile', 'transfer-control'}:
            raise ValueError('Unsupported integration action')
        return self.request('POST', self._run_path(run_id, integration=True) + '/actions/' + action,
                            {'expected_version': expected_version, 'data': data or {}}, key)

    def delete_run(self, run_id, expected_version):
        """Explicit permanent deletion; server verifies owner, version and stopped work."""
        return self.request('DELETE', self._run_path(run_id, integration=True), {'expected_version': expected_version})

    def events(self, run_id):
        return self.request('GET', self._run_path(run_id) + '/events')

    def attempt_log(self, run_id, attempt_id, stream='stdout'):
        if not isinstance(attempt_id, str) or not re.fullmatch('[a-f0-9]{32}', attempt_id):
            raise ValueError('Invalid Attempt ID')
        if stream not in {'stdout', 'stderr'}:
            raise ValueError('Invalid log stream')
        return self.request('GET', self._run_path(run_id) + '/logs/' + attempt_id + '/' + stream, text_response=True)

    def export_connector_bootstrap(self, *, server, account, ssh_port, remote_dashboard_port, path=None):
        """Export only an explicit reachable endpoint and server-owned stable identity."""
        from ..core.connector_bootstrap import ConnectorEndpoint, ConnectorBootstrap, write_profile, verify_service
        endpoint = ConnectorEndpoint(server=server, account=account, ssh_port=ssh_port,
                                     remote_dashboard_port=remote_dashboard_port)
        value = ConnectorBootstrap.model_validate(self.request('POST', '/api/v1/gui-test/live/integration/connector-bootstrap',
                                                               endpoint.model_dump())).model_dump()
        verify_service(value, self.expected)
        if path is not None:
            write_profile(path, value)
        return value

    def save_settings(self, value):
        # Accept the editable response shape as a convenience, stripping receipts.
        body = {'expected_revision': value.get('expected_revision', value.get('revision')),
                'integration': value['integration'],
                'timeouts': {k: v for k, v in value['timeouts'].items() if k != 'revision'}}
        return self.request('PUT', '/api/v1/gui-test/live/integration/settings', body)

    def storage_policy(self):
        return self.request('GET', '/api/v1/gui-test/live/integration/storage-policy')

    def save_storage_policy(self, value):
        body = {key: value[key] for key in ('enabled', 'max_age_seconds', 'max_bytes')}
        body['expected_revision'] = value.get('expected_revision', value.get('revision'))
        return self.request('PUT', '/api/v1/gui-test/live/integration/storage-policy', body)

    def cleanup_snapshots(self, *, dry_run=True):
        return self.request('POST', '/api/v1/gui-test/live/integration/storage-cleanup', {'dry_run': dry_run})

    def export_storage_policy(self, path=None):
        value = self.storage_policy()
        body = {'format': 'snapshot-storage-policy-v1', 'expected_revision': value['revision'],
                **{key: value[key] for key in ('enabled', 'max_age_seconds', 'max_bytes')}}
        if path is not None:
            Path(path).write_text(json.dumps(body, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        return body

    def import_storage_policy(self, value):
        from ..core.retention import StorageFile
        if isinstance(value, (str, Path)):
            value = json.loads(Path(value).read_text(encoding='utf-8'))
        body = StorageFile.model_validate(value).model_dump(exclude={'format'})
        return self.save_storage_policy(body)

    def suggest_patterns(self, module_key, override=None):
        value = self.settings()['integration']
        return resolve_patterns(module_key, value['module_defaults'], value['global_defaults'], override)

    def save_pattern_defaults(self, module_key, patterns):
        from ..core.integration import validate_patterns
        value = self.settings()
        patterns = validate_patterns(patterns)
        if module_key is None:
            value['integration']['global_defaults'] = patterns
        else:
            value['integration']['module_defaults'][module_key] = patterns
        return self.save_settings(value)

    def export_settings(self, path=None):
        value = self.request('GET', '/api/v1/gui-test/live/integration/settings/file')
        if path is not None:
            target = Path(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        return value

    def import_settings(self, value, *, validate_only=False):
        if isinstance(value, (str, Path)):
            value = json.loads(Path(value).read_text(encoding='utf-8'))
        suffix = '/validate' if validate_only else ''
        return self.request('POST', '/api/v1/gui-test/live/integration/settings/file' + suffix, value)

    def paths(self, kind, path=None):
        from urllib.parse import urlencode
        if kind not in {'installer', 'source'}:
            raise ValueError('Invalid server root kind')
        return self.request('GET', '/api/v1/gui-test/live/integration/paths?' +
                            urlencode({'kind': kind, **({'path': path} if path else {})}))

    def save_connector_settings(self, value):
        return self.request('PUT', '/api/v1/gui-test/live/integration/connector-settings', value)

    def analysis_status(self):
        return self.request('GET', '/api/v1/gui-test/live/integration/analyses/runtime')

    def analyses(self):
        return self.request('GET', '/api/v1/gui-test/live/integration/analyses')

    def claim_analysis(self, consumer='plugin-analysis', lease_seconds=60):
        return self.request('POST', '/api/v1/gui-test/live/integration/analyses/claim',
                            {'consumer': consumer, 'lease_seconds': lease_seconds})

    def analysis(self, analysis_id):
        if not re.fullmatch('[a-f0-9]{64}', analysis_id):
            raise ValueError('Invalid analysis ID')
        return self.request('GET', '/api/v1/gui-test/live/integration/analyses/' + analysis_id)

    def requeue_analysis(self, analysis_id, expected_version):
        if not re.fullmatch('[a-f0-9]{64}', analysis_id):
            raise ValueError('Invalid analysis ID')
        return self.request('POST', '/api/v1/gui-test/live/integration/analyses/' + analysis_id + '/requeue',
                            {'expected_version': expected_version})

    def submit_analysis(self, analysis_id, value):
        if not re.fullmatch('[a-f0-9]{64}', analysis_id):
            raise ValueError('Invalid analysis ID')
        return self.request('POST', '/api/v1/gui-test/live/integration/analyses/' + analysis_id + '/submit', value)

    def connect(self, timeout=30):
        """Connect/doctor hook for a plugin status panel; never claims hardware."""
        backend = self.ensure_service(timeout)
        started = self.clock()
        capabilities = self.request('GET', '/api/v1/gui-test/live/capabilities')
        connection = capabilities.get('connection', {})
        if not connection.get('ready'):
            error = self._diagnostic_error('RUNNER_UNAVAILABLE', 'runner-connect', 'TEST BOARD CONNECTOR connection is not ready.',
                'Check the TEST BOARD CONNECTOR service, SSH tunnel and matching capability version.', started=started)
            remote = connection.get('diagnostic')
            if isinstance(remote, dict):
                error.diagnostic['backend_diagnostic'] = {k: remote[k] for k in ('correlation_id', 'code', 'phase', 'log_path', 'log_error') if k in remote}
            raise error
        event = self.diagnostics.record('runner-ready', self.url, 'READY', 'Backend reports the TEST BOARD CONNECTOR connection ready.',
            'Board boot and TC readiness are checked separately during preparation.', duration_ms=(self.clock() - started) * 1000)
        self.last_diagnostic = event
        return {'backend': backend, 'runner': connection, 'diagnostic': event}

    def preparation(self, preparation_id):
        if not re.fullmatch('[a-f0-9]{32}', preparation_id):
            raise ValueError('Invalid preparation ID')
        return self.request('GET', '/api/v1/gui-test/live/integration/preparations/' + preparation_id)

    def start(self, key, installer_path, patterns, prepared_token=None):
        body = {'installer_path': installer_path, 'tc_patterns': patterns}
        if prepared_token is not None:
            body['prepared_token'] = prepared_token
        return self.request('POST', '/api/v1/gui-test/live/integration/runs', body, key)

    def run(self, run_id):
        if not re.fullmatch('[a-f0-9]{32}', run_id):
            raise ValueError('Invalid Run ID')
        value = self.request('GET', '/api/v1/gui-test/live/runs/' + run_id)
        diagnostic = value.get('integration', {}).get('diagnostic')
        if isinstance(diagnostic, dict):
            self.last_diagnostic = self.diagnostics.record('run-connection', self.url, diagnostic.get('code', 'RUNNER_UNAVAILABLE'),
                'Backend recorded a connection/preparation failure for this Run.',
                'Inspect the Run reason and linked backend/Runner diagnostic; reconnect using the same Run ID.')
            self.last_diagnostic['backend_diagnostic'] = {k: diagnostic[k] for k in ('correlation_id', 'code', 'phase', 'log_path', 'log_error') if k in diagnostic}
        return value


class PatternDefaults:
    """Plugin-owned defaults; per-execution edits are never implicitly saved."""
    def __init__(self, path):
        self.path = Path(path)

    def read(self):
        return json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else {'modules': {}, 'global': []}

    def suggest(self, module_key, override=None):
        value = self.read()
        return resolve_patterns(module_key, value['modules'], value['global'], override)

    def save(self, module_key, patterns):
        from ..core.integration import validate_patterns
        # A plugin host with concurrent settings writers should inject its own
        # transactional configuration store instead of this single-writer example.
        value = self.read()
        patterns = validate_patterns(patterns)
        if module_key is None:
            value['global'] = patterns
        else:
            value['modules'][module_key] = patterns
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.path.with_suffix(self.path.suffix + '.tmp')
        temporary.write_text(json.dumps(value, indent=2), encoding='utf-8')
        temporary.replace(self.path)
