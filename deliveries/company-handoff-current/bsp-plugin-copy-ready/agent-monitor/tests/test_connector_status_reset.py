import errno
from types import SimpleNamespace

import httpx
import pytest

from backend.gui_test.connector.supervisor import Manager, stale_display
from backend.gui_test.core.models import TestError


@pytest.fixture
def status_probe(tmp_path, monkeypatch):
    manager = object.__new__(Manager)
    manager.home = tmp_path
    manager.host_url = 'http://127.0.0.1:8772'
    manager.host_runner_id = 'runner-1'
    manager.error = ''
    manager.settings = SimpleNamespace(read=lambda: {'_setup': {}})
    manager.ssh_supervisor = SimpleNamespace(snapshot=lambda: {'ssh_state': 'CONNECTED'})
    manager.storage_cache = {}
    manager.storage_checked = 0
    manager.console_cursor = 4
    manager.console_epoch = 'epoch-1'
    shared_calls = []
    monkeypatch.setattr(manager, '_direct_shared_settings', lambda *args: shared_calls.append(args) or {})
    monkeypatch.setattr('backend.gui_test.connector.monitor_tasks.admin_headers', lambda _: {})

    def setup(failures, identities=None, sharing=False):
        requests = []
        connections = []
        responses = {
            '/v1/inventory': {'runner_id': 'runner-1', 'boards': [], 'checked_at': 10,
                              'host_busy': False, 'reserved': False},
            '/v1/console': {'cursor': 8, 'epoch': 'epoch-2'},
            '/v1/sharing/tasks': {'tasks': []},
        }
        identities = iter(identities or ['runner-1', 'runner-1'])

        def handler(request):
            assert request.method == 'GET'
            path = request.url.path
            requests.append(str(request.url.raw_path, 'ascii'))
            errors = failures.get(path)
            if errors:
                error = errors.pop(0)
                if error:
                    raise error
            body = responses.get(path, {})
            if path == '/v1/identity':
                body = {'runner_id': next(identities), 'sharing_enabled': sharing}
            return httpx.Response(200, json=body)

        original_client = httpx.Client

        def client(**kwargs):
            connections.append(kwargs)
            return original_client(transport=httpx.MockTransport(handler), **kwargs)

        monkeypatch.setattr('httpx.Client', client)
        return requests, connections

    return manager, setup, shared_calls


def windows_reset():
    os_error = OSError('connection reset')
    os_error.winerror = 10054
    error = httpx.ReadError('http://operator:private-value@127.0.0.1:8772')
    error.__cause__ = os_error
    return error


def wrapped_reset():
    os_error = OSError(errno.ECONNRESET, 'Connection reset by peer')
    backend_error = RuntimeError('backend read failure')
    backend_error.__context__ = os_error
    error = httpx.ReadError('HTTPX read failure')
    error.__cause__ = backend_error
    return error


@pytest.mark.parametrize(('path', 'error'), [
    ('/v1/identity', windows_reset),
    ('/v1/inventory', wrapped_reset),
    ('/v1/recent-executions', lambda: httpx.ReadError('[WinError 10054] 원격 호스트에 의해 연결이 강제로 끊겼습니다')),
])
def test_one_reset_retries_local_reads_with_new_connection_and_original_console_cursor(status_probe, path, error):
    manager, setup, shared_calls = status_probe
    requests, connections = setup({path: [error()]})
    value = manager._probe_direct(None)

    assert value['fresh'] is True and value['last_checked_at'] == 10
    assert value['runner_id'] == 'runner-1'
    assert len(connections) == 2 and all(options['timeout'] == 3 for options in connections)
    assert requests.count('/v1/identity') == 2
    assert requests.count('/v1/console?after=4&epoch=epoch-1') == (2 if path.endswith('recent-executions') else 1)
    assert (manager.console_cursor, manager.console_epoch) == (8, 'epoch-2')
    assert len(shared_calls) == 1


def test_repeated_reset_reports_only_safe_path_and_reason_and_leaves_cache_stale(status_probe):
    manager, setup, shared_calls = status_probe
    requests, connections = setup({'/v1/recent-executions': [windows_reset(), windows_reset()]})
    with pytest.raises(RuntimeError, match=r'GET /v1/recent-executions.*10054') as caught:
        manager._probe_direct(None)

    value = stale_display({'boards': [{'state': 'CONNECTED'}]}, str(caught.value))
    assert value['fresh'] is False and value['boards'][0]['state'] == 'UNKNOWN'
    assert 'private-value' not in value['error']
    assert len(connections) == 2 and requests.count('/v1/identity') == 2
    assert (manager.console_cursor, manager.console_epoch) == (4, 'epoch-1')
    assert not shared_calls


def test_retry_rejects_changed_runner_even_without_receipt_pin(status_probe):
    manager, setup, shared_calls = status_probe
    manager.host_runner_id = None
    requests, connections = setup({'/v1/inventory': [wrapped_reset()]}, identities=['runner-1', 'runner-2'])
    with pytest.raises(TestError) as caught:
        manager._probe_direct(None)

    assert caught.value.code == 'RUNNER_CHANGED'
    assert len(connections) == 2 and requests == ['/v1/identity', '/v1/inventory', '/v1/identity']
    assert not shared_calls


def test_other_network_error_is_never_retried(status_probe):
    manager, setup, shared_calls = status_probe
    requests, connections = setup({'/v1/inventory': [httpx.ReadTimeout('slow')]})
    with pytest.raises(httpx.ReadTimeout):
        manager._probe_direct(None)

    assert len(connections) == 1 and requests == ['/v1/identity', '/v1/inventory']
    assert not shared_calls


def test_later_settings_failure_does_not_retry_local_reads_or_advance_console(status_probe, monkeypatch):
    manager, setup, _ = status_probe
    requests, connections = setup({})

    def fetch_settings(*args):
        raise windows_reset()

    monkeypatch.setattr(manager, '_direct_shared_settings', fetch_settings)
    with pytest.raises(httpx.ReadError):
        manager._probe_direct(None)

    assert len(connections) == 1 and requests.count('/v1/identity') == 1
    assert (manager.console_cursor, manager.console_epoch) == (4, 'epoch-1')


def test_shared_task_get_also_retries_without_requesting_shared_settings(status_probe):
    manager, setup, shared_calls = status_probe
    requests, connections = setup({'/v1/sharing/tasks': [windows_reset()]}, sharing=True)
    value = manager._probe_direct(None)

    assert value['fresh'] is True and 'shared_monitor' in value
    assert len(connections) == 2 and requests.count('/v1/sharing/tasks') == 2
    assert not shared_calls
