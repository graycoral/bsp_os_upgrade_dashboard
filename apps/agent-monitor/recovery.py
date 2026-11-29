"""Offline runtime inspection and consistent backups; never imports an executor."""
from contextlib import ExitStack, contextmanager, closing
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import uuid

GUI_CONTRACTS = {'bsp-upgrade-integration-v1'}
RETRY_POLICIES = {None, 'initial-pass-else-two-of-three-v1', 'fail-stop-analysis-v1'}
ACTIVE = {'RUNNING', 'DISPATCHING', 'CANCEL_REQUESTED', 'UNKNOWN'}
RUN_STATES = ACTIVE | {'QUEUED', 'PAUSED', 'PAUSE_REQUESTED', 'COMPLETED', 'CANCELLED'}
STOPPED_ATTEMPTS = {'PASS', 'FAIL', 'ERROR', 'TIMEOUT', 'CANCELLED'}


def paused_reservation_blocker(run, owner, token, resource, *, allow_queued=False):
    """Prove continuity of a paused reservation without releasing its resource."""
    if run is None: return 'OWNER_MISSING'
    if run.get('id') != owner: return 'OWNER_MISMATCH'
    allowed_states = {'PAUSED', 'QUEUED'} if allow_queued else {'PAUSED'}
    if run.get('state') not in allowed_states: return 'OWNER_NOT_PAUSED'
    if type(run.get('simulation')) is not bool: return 'EXECUTION_MODE_UNKNOWN'
    if not isinstance(resource, str) or not resource: return 'RESOURCE_INVALID'
    if not isinstance(token, str) or not token or token != run.get('lease_token'):
        return 'TOKEN_MISMATCH'
    attempts = run.get('attempts')
    if not isinstance(attempts, list): return 'ATTEMPT_UNCONFIRMED'
    if any(not isinstance(attempt, dict) or attempt.get('terminated') is not True or
           attempt.get('state') not in STOPPED_ATTEMPTS for attempt in attempts):
        return 'ATTEMPT_UNCONFIRMED'
    return integration_blocker(run.get('integration'))


def integration_blocker(meta):
    if not meta: return ''
    if not isinstance(meta, dict): return 'BATCH_UNCONFIRMED'
    if meta.get('cancel_requested') or meta.get('pending_terminal_state') or meta.get('reconcile_requested'):
        return 'BATCH_PENDING'
    batch = meta.get('batch')
    phase = meta.get('phase')
    if not batch and phase in {'PREPARING', 'FAILED'}: return ''
    if not isinstance(batch, dict): return 'BATCH_UNCONFIRMED'
    if batch.get('state') == 'READY' and phase in {'TESTING', 'READY', 'DONE'}: return ''
    if (phase in {'FAILED', 'DONE', 'CANCELLED'} and batch.get('state') in {'FAILED', 'DONE'} and
            (batch.get('terminated') is True or batch.get('not_started') is True)):
        return ''
    return 'BATCH_UNCONFIRMED'


RESET_TABLES = {
    'dashboard.db': {'jobs', 'commands', 'events', 'leases', 'agent_reports', 'report_receipts',
                     'decision_candidates', 'scope_holds', 'orchestration_triggers', 'orchestration_runs',
                     'orchestration_proposals', 'coordinator_lanes', 'launch_receipts'},
    'runs.db': {'runs', 'reservations', 'commands', 'events', 'outbox'},
    'connector-registry.db': {'error_stream', 'connector_errors', 'direct_cache', 'manager_projection', 'manager_sessions', 'manager_commands'},
    'shared-settings.db': set(),
}
SHARED_SETTINGS_TABLES = {'shared_settings', 'timeouts', 'command_profiles', 'sources', 'storage_policy', 'connector_preferences'}
RESET_TABLES['demo-dashboard.db'] = RESET_TABLES['dashboard.db']
RESET_DOCUMENTS = {'integration-preparation', 'failure-analysis', 'analysis-runtime',
                   'session-deletion', 'deleted-run', 'integration-browser-session', 'integration-browser-grant'}


def process_receipt_stopped(receipt):
    process = receipt.get('process_receipt') or {}
    proof = receipt.get('not_launched') or {}
    not_launched = (receipt.get('status') == 'NOT_LAUNCHED' and not process and
                    proof.get('launch_id') == receipt.get('id') and proof.get('intent_nonce') == receipt.get('nonce') and
                    proof.get('source') == 'server-adapter-unentered-branch' and bool(proof.get('reason')))
    simulated = not process and receipt.get('result_envelope', {}).get('transport', {}).get('simulation') is True
    return process.get('phase') == 'TERMINATED' or not_launched or simulated


def reset_plan(runtime, *, allow_batch_release=False):
    """Validate stopped execution before clearing history, including unreserved runs."""
    report = inspect(runtime, include_revision=False, allow_queued_reservations=True)
    if not report['adoptable']:
        raise RuntimeError('RESET_BLOCKED\n' + diagnostic_text(diagnostic_summary(report)))
    plan = []
    for database in report['databases']:
        path = Path(runtime) / database['path']
        if path.name not in RESET_TABLES:
            raise RuntimeError('RESET_BLOCKED: 지원되지 않는 runtime DB가 있습니다.')
        with closing(sqlite3.connect(f'{path.as_uri()}?mode=ro', uri=True)) as connection:
            tables = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            allowed = RESET_TABLES[path.name] | {'meta', 'config', 'documents', 'registration', 'console_projection', 'sqlite_sequence'}
            if path.name == 'shared-settings.db':
                allowed |= SHARED_SETTINGS_TABLES
            if tables - allowed:
                raise RuntimeError('RESET_BLOCKED: 지원되지 않는 DB 테이블이 있습니다.')
            if 'launch_receipts' in tables:
                if any(not process_receipt_stopped(json.loads(row[0])) for row in connection.execute('SELECT data FROM launch_receipts')):
                    raise RuntimeError('RESET_BLOCKED: 외부 프로세스 종료 근거가 필요합니다.')
            if 'jobs' in tables:
                for row in connection.execute('SELECT data FROM jobs'):
                    job = json.loads(row[0])
                    if any(item.get('sync_status') in {'SENDING', 'UNKNOWN'} for item in job.get('decisions', [])):
                        raise RuntimeError('RESET_BLOCKED: Jira 전송 종료 확인이 필요합니다.')
                    if any(item.get('status') in ACTIVE for item in job.get('prompts', [])):
                        raise RuntimeError('RESET_BLOCKED: BSP 질문 실행 종료 확인이 필요합니다.')
                    stages = [job.get('integration', {})]
                    for module in job['modules']:
                        stages.extend(module.get('stages', {}).values())
                    if any(attempt.get('status') in ACTIVE for stage in stages for attempt in stage.get('attempts', [])):
                        raise RuntimeError('RESET_BLOCKED: BSP 실행 시도의 종료 확인이 필요합니다.')
            if 'runs' in tables:
                for row in connection.execute('SELECT data FROM runs'):
                    run = json.loads(row[0])
                    if run.get('state') not in {'QUEUED', 'PAUSED', 'COMPLETED', 'CANCELLED'}:
                        raise RuntimeError('RESET_BLOCKED: 세션 종료 상태를 확인할 수 없습니다.')
                    integration = run.get('integration') or {}
                    checked = integration
                    if (integration and run['state'] in {'COMPLETED', 'CANCELLED'} and
                            (not integration.get('batch') or integration.get('batch_released') is True)):
                        checked = dict(integration, cancel_requested=False)
                        if integration.get('batch_released') and integration.get('pending_terminal_state') == run['state']:
                            checked['pending_terminal_state'] = None
                        if integration.get('phase') == 'CANCELLED':
                            checked['phase'] = 'DONE' if integration.get('batch') else 'FAILED'
                    blocker = integration_blocker(checked)
                    if blocker:
                        raise RuntimeError('RESET_BLOCKED: ' + blocker)
                    if not allow_batch_release and integration.get('batch') and integration.get('batch_released') is not True:
                        raise RuntimeError('RESET_BLOCKED: 커넥터의 이미지 설치 예약 해제 확인이 필요합니다.')
            if 'documents' in tables:
                for row in connection.execute("SELECT data FROM documents WHERE kind IN ('failure-analysis','analysis-runtime')"):
                    item = json.loads(row[0])
                    if item.get('status') == 'LEASED' or item.get('state') in ACTIVE:
                        raise RuntimeError('RESET_BLOCKED: 분석 프로세스 종료 확인이 필요합니다.')
            if 'manager_commands' in tables:
                for (raw,) in connection.execute('SELECT data FROM manager_commands'):
                    if json.loads(raw).get('state') not in {'APPLIED', 'FAILED', 'EXPIRED', 'ABANDONED'}:
                        raise RuntimeError('RESET_BLOCKED: 커넥터 명령의 종료·확인 상태가 필요합니다.')
            plan.append({'path': database['path'], 'tables': sorted(tables & RESET_TABLES[path.name]),
                         'documents': 'documents' in tables})
    return plan


def clear_runtime_records(runtime, plan):
    """Each DB commits atomically. A manager journal protects retries across DBs."""
    for item in plan:
        path = Path(runtime) / item['path']
        with closing(sqlite3.connect(path)) as connection:
            with connection:
                connection.execute('BEGIN IMMEDIATE')
                for table in item['tables']:
                    connection.execute('DELETE FROM "' + table + '"')
                if 'error_stream' in item['tables']:
                    connection.execute('INSERT INTO error_stream VALUES(1, lower(hex(randomblob(16))))')
                if item['documents']:
                    connection.executemany('DELETE FROM documents WHERE kind=?', [(kind,) for kind in sorted(RESET_DOCUMENTS)])


def archive_idle_records(runtime, backup_root, record_backup):
    """Remove backed-up idle records behind the workers' SQLite claim barrier.

    Old supervisors require final review for every remaining BSP job. Reset can
    archive those jobs once all durable execution claims have stopped. Holding
    every runtime DB writer lock prevents a scheduler from claiming them between
    the inspection and deletion. GUI sessions have already used normal cancel.
    """
    runtime = Path(runtime)
    paths = sorted(runtime.rglob('*.db'))
    try:
        with ExitStack() as stack:
            connections = {}
            for path in paths:
                if path.is_symlink():
                    raise RuntimeError('RESET_BLOCKED: runtime DB 경로를 확인할 수 없습니다.')
                connection = stack.enter_context(closing(sqlite3.connect(f'{path.as_uri()}?mode=rw', uri=True, timeout=5)))
                connection.execute('BEGIN IMMEDIATE')
                connections[path.relative_to(runtime).as_posix()] = connection
            plan = reset_plan(runtime)
            if set(connections) != {item['path'] for item in plan}:
                raise RuntimeError('RESET_BLOCKED: runtime DB 구성이 변경되었습니다. reset을 다시 실행하세요.')
            selected = []
            for item in plan:
                connection = connections[item['path']]
                if any(connection.execute('SELECT 1 FROM "'+table+'" LIMIT 1').fetchone() for table in item['tables']):
                    selected.append(item)
            if not selected:
                return 0
            destination = Path(backup_root)/('pre-stop-'+uuid.uuid4().hex)
            destination.mkdir(mode=0o700)
            hashes = {}
            for item in selected:
                name = item['path']
                target = destination/name
                target.parent.mkdir(parents=True, exist_ok=True)
                # Separate reader includes committed WAL while the writer
                # transaction above prevents scheduling or API changes.
                with closing(sqlite3.connect(f'{(runtime/name).as_uri()}?mode=ro', uri=True)) as source, closing(sqlite3.connect(target)) as output:
                    source.backup(output)
                    output.execute('PRAGMA journal_mode=DELETE')
                target.chmod(0o600)
                hashes[name] = file_hash(target)
            manifest = destination/'BACKUP.json'
            manifest.write_text(json.dumps({'runtime':str(runtime), 'files':hashes}, indent=2)+'\n')
            manifest.chmod(0o600)
            record_backup({'path':str(destination), 'files':len(hashes), 'revision':digest(hashes)})
            for item in selected:
                connection = connections[item['path']]
                for table in item['tables']:
                    connection.execute('DELETE FROM "'+table+'"')
                if 'error_stream' in item['tables']:
                    connection.execute('INSERT INTO error_stream VALUES(1, lower(hex(randomblob(16))))')
                if item['documents']:
                    connection.executemany('DELETE FROM documents WHERE kind=?', [(kind,) for kind in sorted(RESET_DOCUMENTS)])
            for connection in connections.values():
                connection.commit()
            return len(selected)
    except sqlite3.Error as exc:
        raise RuntimeError('RESET_BLOCKED: DB 작업이 진행 중이거나 DB 확인에 실패했습니다. reset을 다시 실행하세요. '+type(exc).__name__) from None


def reservation_summary(connection, *, allow_queued=False):
    owners, modes = Counter(), Counter()
    blockers = Counter()
    unconfirmed = preservable = 0
    resources = connection.execute('SELECT COUNT(*) FROM reservations').fetchone()[0]
    if not resources:
        return {'resources': 0, 'owner_states': {}, 'execution_modes': {}, 'unconfirmed_attempts': 0,
                'preservable_resources': 0, 'blockers': {}}
    rows = connection.execute('SELECT r.resource, r.run_id, r.token, t.data FROM reservations r '
                              'LEFT JOIN runs t ON t.id=r.run_id')
    seen = set()
    for resource, owner, token, data in rows:
        run = json.loads(data) if data is not None else None
        blocker = paused_reservation_blocker(run, owner, token, resource, allow_queued=allow_queued)
        if blocker: blockers[blocker] += 1
        else: preservable += 1
        if owner in seen: continue
        seen.add(owner)
        if data is None:
            owners['OWNER_MISSING'] += 1
            continue
        state = run.get('state')
        owners[state if isinstance(state, str) and state in RUN_STATES else 'OTHER'] += 1
        simulation = run.get('simulation')
        mode = 'UNSPECIFIED'
        if simulation is True: mode = 'mock'
        elif simulation is False: mode = 'hardware'
        modes[mode] += 1
        unconfirmed += sum(attempt.get('terminated') is not True or attempt.get('state') not in STOPPED_ATTEMPTS
                           for attempt in run.get('attempts', []))
    return {'resources': resources, 'owner_states': dict(owners), 'execution_modes': dict(modes),
            'unconfirmed_attempts': unconfirmed, 'preservable_resources': preservable, 'blockers': dict(blockers)}


def diagnostic_summary(report):
    """Shareable counts only; no paths, IDs, resource names, tokens or log text."""
    owners, modes, blockers = Counter(), Counter(), Counter()
    resources = unconfirmed = preservable = 0
    for item in report.get('reservation_summaries', []):
        owners.update(item['owner_states'])
        modes.update(item['execution_modes'])
        resources += item['resources']
        unconfirmed += item['unconfirmed_attempts']
        preservable += item['preservable_resources']
        blockers.update(item['blockers'])
    return {'adoptable': report['adoptable'], 'compatible': report['compatible'],
            'issues': dict(Counter(item['code'] for item in report['issues'])),
            'unresolved': dict(Counter(item.get('code') or item['state'] for item in report['unresolved'])),
            'live_states': dict(Counter(item['state'] for item in report['live_states'])),
            'reservations': {'verified': not any(item['code'] == 'DATABASE_UNREADABLE' for item in report['issues']),
                             'resources': resources, 'owner_states': dict(owners),
                             'execution_modes': dict(modes), 'unconfirmed_attempts': unconfirmed,
                             'preservable_resources': preservable, 'blockers': dict(blockers)}}


def diagnostic_text(summary):
    reservations = summary['reservations']
    lines = ['이관 검사 · ' + ('가능' if summary['adoptable'] else '보류')]
    for label, key in [('형식·계약 문제', 'issues'), ('미해결 항목', 'unresolved'), ('실행 상태', 'live_states')]:
        counts = ', '.join(f'{code} {count}' for code, count in sorted(summary[key].items())) or '없음'
        lines.append(f'{label} · {counts}')
    owners = ', '.join(f'{state} {count}' for state, count in sorted(reservations['owner_states'].items())) or '없음'
    modes = ', '.join(f'{mode} {count}' for mode, count in sorted(reservations['execution_modes'].items())) or '없음'
    if reservations['verified']:
        lines.extend([f'예약 자원 · {reservations["resources"]}개 / 예약 세션 · {owners}',
                      f'예약 실행 방식 · {modes}', f'종료 미확인 시도 · {reservations["unconfirmed_attempts"]}개'])
    else:
        lines.append('예약 상세 · DB 내용을 확인할 수 없습니다.')
    if reservations['preservable_resources']:
        lines.append(f'예약 유지 이관 가능 자원 · {reservations["preservable_resources"]}개')
    if reservations['blockers']:
        reasons = ', '.join(f'{code} {count}' for code, count in sorted(reservations['blockers'].items()))
        lines.append('예약 이관 보류 사유 · ' + reasons)
        lines.append('예약 해제는 해당 세션의 취소·종료 확인 절차로 처리합니다.')
    if not summary['adoptable']:
        lines.append('복구 지원에는 위 상태 코드와 건수를 사용하세요.')
    return '\n'.join(lines)


def file_hash(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


@contextmanager
def offline_locks(runtime, lock):
    """Same ownership locks as production workers; no DB or execution mutation."""
    runtime = Path(runtime)
    with ExitStack() as stack:
        stack.enter_context(lock(runtime / 'worker.lock'))
        for path in sorted(runtime.glob('**/runs.db')):
            stack.enter_context(lock(path.with_suffix('.lock')))
        yield


def inspect(runtime, *, include_revision=True, allow_queued_reservations=False):
    runtime = Path(runtime).resolve()
    report = {'runtime': str(runtime), 'supported_contracts': sorted(GUI_CONTRACTS),
              'databases': [], 'files': {}, 'issues': [], 'unresolved': [], 'live_states': [],
              'reservation_summaries': []}
    for path in sorted(runtime.rglob('*')) if runtime.exists() else []:
        if path.is_symlink():
            report['issues'].append({'path': path.relative_to(runtime).as_posix(), 'code': 'SYMLINK'})
            continue
        if not path.is_file() or path.suffix in {'.lock', '.db-wal', '.db-shm'} or path.name.endswith(('-wal', '-shm')):
            continue
        name = path.relative_to(runtime).as_posix()
        if path.suffix != '.db':
            if include_revision:
                report['files'][name] = file_hash(path)
            continue
        try:
            with closing(sqlite3.connect(f'{path.as_uri()}?mode=ro', uri=True)) as c:
                c.execute('BEGIN')
                tables = {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                version = c.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone() if 'meta' in tables else None
                supported = {'1', '2'} if path.name in {'dashboard.db', 'demo-dashboard.db'} else {'1'}
                if path.name in {'dashboard.db', 'demo-dashboard.db', 'runs.db', 'shared-settings.db'} and (not version or version[0] not in supported):
                    report['issues'].append({'path': name, 'code': 'SCHEMA_UNSUPPORTED'})
                database = {'path': name, 'schema_version': version[0] if version else None}
                if include_revision:
                    rows = {}
                    for table in sorted(tables):
                        if table.startswith('sqlite_'): continue
                        # Table names come only from SQLite metadata and are quoted.
                        quoted = '"' + table.replace('"', '""') + '"'
                        values = c.execute('SELECT * FROM ' + quoted).fetchall()
                        rows[table] = sorted([list(row) for row in values], key=lambda r: json.dumps(r, sort_keys=True, default=str))
                    database['content_revision'] = digest(rows)
                report['databases'].append(database)
                if 'runs' in tables:
                    for row in c.execute('SELECT data FROM runs'):
                        run = json.loads(row[0]); identity = run.get('id', '?'); integration = run.get('integration') or {}
                        if integration and integration.get('contract_version') not in GUI_CONTRACTS:
                            report['issues'].append({'path': name, 'id': identity, 'code': 'GUI_CONTRACT_UNSUPPORTED'})
                        policies = ([run['execution_policy']] if 'execution_policy' in run else []) + ([integration['retry_policy']] if 'retry_policy' in integration else [])
                        if any(policy not in RETRY_POLICIES for policy in policies):
                            report['issues'].append({'path': name, 'id': identity, 'code': 'RETRY_POLICY_UNSUPPORTED'})
                        if len(policies)>1 and policies[0]!=policies[1]:
                            report['issues'].append({'path': name, 'id': identity, 'code': 'RETRY_POLICY_CONFLICT'})
                        states = {run.get('state')} | {a.get('state') for a in run.get('attempts', [])}
                        current = run.get('state')
                        if current in ACTIVE:
                            report['live_states'].append({'path': name, 'id': identity, 'state': current})
                        if current == 'UNKNOWN' or any(a.get('state') == 'UNKNOWN' for a in run.get('attempts', []) if a.get('terminated') is not True):
                            report['unresolved'].append({'path': name, 'id': identity, 'code': 'UNKNOWN'})
                        if any(a.get('terminated') is not True or a.get('state') not in STOPPED_ATTEMPTS
                               for a in run.get('attempts', [])):
                            report['unresolved'].append({'path': name, 'id': identity, 'code': 'ATTEMPT_UNCONFIRMED'})
                if 'jobs' in tables:
                    for row in c.execute('SELECT data FROM jobs'):
                        job = json.loads(row[0]); identity = job.get('id', '?')
                        if job.get('profile', {}).get('module_report_version', 1) not in {1, 2}:
                            report['issues'].append({'path': name, 'id': identity, 'code': 'MODULE_CONTRACT_UNSUPPORTED'})
                        if not isinstance(job.get('modules'), list) or not isinstance(job.get('profile'), dict):
                            report['issues'].append({'path': name, 'id': identity, 'code': 'BSP_LAYOUT_UNSUPPORTED'})
                        integration_state=job.get('integration',{}).get('status')
                        if integration_state in ACTIVE:
                            item={'path':name,'id':identity,'stage':'integration','state':integration_state}
                            report['live_states'].append(item)
                            if integration_state=='UNKNOWN':report['unresolved'].append(item)
                        if job.get('session',{}).get('status') in {'CONNECTING','NEEDS_RECONCILIATION','UNKNOWN'}:
                            report['unresolved'].append({'path':name,'id':identity,'code':'SESSION_UNRESOLVED'})
                        for module in job.get('modules', []):
                            for stage, value in module.get('stages', {}).items():
                                if value.get('status') in ACTIVE:
                                    item = {'path': name, 'id': identity, 'stage': stage, 'state': value['status']}
                                    report['live_states'].append(item)
                                    if value['status'] == 'UNKNOWN': report['unresolved'].append(item)
                if 'orchestration_runs' in tables:
                    for row in c.execute("SELECT id,status FROM orchestration_runs WHERE status IN ('RUNNING','UNKNOWN')"):
                        report['unresolved'].append({'path':name,'id':row[0],'code':'ORCHESTRATION_'+row[1]})
                for table in ('leases', 'coordinator_lanes'):
                    if table in tables and c.execute('SELECT 1 FROM '+table+' LIMIT 1').fetchone():
                        report['unresolved'].append({'path': name, 'code': 'HELD_'+table.upper()})
                if 'reservations' in tables:
                    reservations = reservation_summary(c, allow_queued=allow_queued_reservations)
                    report['reservation_summaries'].append(reservations)
                    if reservations['resources'] != reservations['preservable_resources']:
                        report['unresolved'].append({'path': name, 'code': 'HELD_RESERVATIONS'})
                if 'launch_receipts' in tables:
                    for row in c.execute('SELECT data FROM launch_receipts'):
                        value = json.loads(row[0]); phase = (value.get('process_receipt') or {}).get('phase')
                        if phase in {'UNKNOWN', 'LAUNCHED'} or value.get('status') in {'INTENT', 'STARTED', 'UNKNOWN'} and phase != 'TERMINATED':
                            report['unresolved'].append({'path': name, 'id': value.get('id'), 'code': 'PROCESS_UNRESOLVED'})
        except (OSError, ValueError, TypeError, AttributeError, sqlite3.Error) as exc:
            report['issues'].append({'path': name, 'code': 'DATABASE_UNREADABLE', 'error': type(exc).__name__})
    report['compatible'] = not report['issues']
    report['adoptable'] = report['compatible'] and not report['unresolved'] and not report['live_states']
    return report | {'revision': digest(report)} if include_revision else report


def backup(runtime, destination):
    """SQLite backup includes committed WAL bytes; every other file stays local."""
    runtime, destination = Path(runtime).resolve(), Path(destination).resolve()
    if destination.is_relative_to(runtime) or destination.exists():
        raise ValueError('Backup must be a new directory outside runtime')
    destination.mkdir(parents=True, mode=0o700)
    hashes = {}
    for path in sorted(runtime.rglob('*')):
        if path.is_symlink(): raise ValueError('Runtime symlinks require explicit operator review')
        if not path.is_file() or path.suffix == '.lock' or path.name.endswith(('-wal', '-shm')): continue
        name = path.relative_to(runtime).as_posix(); target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix == '.db':
            with closing(sqlite3.connect(f'{path.as_uri()}?mode=ro', uri=True)) as source, closing(sqlite3.connect(target)) as output:
                source.backup(output)
                # A standalone backup must not depend on a retained WAL file.
                output.execute('PRAGMA journal_mode=DELETE')
        else:
            shutil.copyfile(path, target)
        target.chmod(0o600)
        hashes[name] = file_hash(target)
    (destination / 'BACKUP.json').write_text(json.dumps({'runtime': str(runtime), 'files': hashes}, indent=2) + '\n')
    (destination / 'BACKUP.json').chmod(0o600)
    return {'path': str(destination), 'files': len(hashes), 'revision': digest(hashes)}


def release_references(runtime):
    """Retain source releases named by historical runtime receipts/snapshots."""
    import re
    found = set()
    def scan(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key in {'release', 'source_release', 'managed_release', 'package_release'} and isinstance(item,str) and re.fullmatch('[a-f0-9]{64}',item):
                    found.add(item)
                scan(item)
        elif isinstance(value,list):
            for item in value: scan(item)
    runtime = Path(runtime)
    for path in runtime.rglob('*') if runtime.exists() else []:
        if path.is_symlink(): raise ValueError('Runtime symlink prevents safe release cleanup')
        if not path.is_file(): continue
        if path.suffix == '.json': scan(json.loads(path.read_text(encoding='utf-8-sig')))
        elif path.suffix == '.db':
            with closing(sqlite3.connect(f'{path.resolve().as_uri()}?mode=ro',uri=True)) as c:
                for row in c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall():
                    quoted='"'+row[0].replace('"','""')+'"'
                    columns={r[1] for r in c.execute('PRAGMA table_info('+quoted+')')}
                    if 'data' in columns:
                        for value in c.execute('SELECT data FROM '+quoted): scan(json.loads(value[0]))
    return found
