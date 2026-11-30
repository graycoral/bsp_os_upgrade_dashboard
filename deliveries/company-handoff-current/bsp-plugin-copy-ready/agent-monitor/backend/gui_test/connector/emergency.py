"""Stop recorded local processes, then inspect their server-side listener."""
from contextlib import ExitStack, closing, contextmanager
import json
import sqlite3

from ..execution import launch
from ..execution.force_stop import StopResidue, atomic_record, recorded_process_alive, stop_recorded
from . import ssh_ownership
from .windows_processes import discover_windows_processes
from ..execution.launch import LaunchLock, _lock_held, _plain_path


_PROCESS_LOCKS = ('connector-manager.lock', 'runner.lock', 'ssh-tunnel.lock')
_IDLE_SSH_STATES = {'NOT_CONFIGURED', 'CONNECTING', 'RECONNECTING', 'AUTH_OR_CONFIG_ERROR', 'DISCONNECTED', 'STOPPED'}


def _live_receipt(process):
    if process is None:
        return False
    try:
        return recorded_process_alive(launch._identity(process))
    except (OSError, RuntimeError):
        # Inaccessible generations do not authorize signalling providers of this lock.
        return False


def _verify_legacy_ssh(active, stopped):
    """An old launcher starts OpenSSH directly, but may omit its process generation."""
    if active.get('phase') not in {'ssh_starting', 'ssh_running'} or active.get('transport'):
        return
    owner = active.get('owner')
    if owner is None or owner in stopped:
        # Without a recorded parent, only profile-specific discovery can identify SSH.
        return
    launch._identity(owner)
    try:
        processes = launch._windows_process_snapshot()
        candidates = []
        for pid, (parent, image) in processes.items():
            if parent != owner['pid']:
                continue
            if image and image.casefold() != 'ssh.exe':
                continue
            child = launch.process_identity(pid)
            if child is None:
                continue
            if int(child['creation_time']) < int(owner['creation_time']):
                continue
            current_parent = launch.process_identity(owner['pid'])
            if current_parent and current_parent != owner and int(child['creation_time']) > int(current_parent['creation_time']):
                # Child belongs to a later generation that reused the parent's PID.
                continue
            candidates.append(dict(child, role='구형 SSH 후보', parent_pid=parent))
        if candidates:
            raise StopResidue(candidates)
    except OSError as exc:
        raise RuntimeError('FORCE_STOP_PENDING: Windows SSH 프로세스 조회를 완료하지 못했습니다. '
                           '같은 계정에서 다시 실행하세요.') from exc


@contextmanager
def guard_flash_stop(runtime):
    """Fence new BAT launches and inspect execution records before signalling any process."""
    with ExitStack() as stack:
        try:
            stack.enter_context(LaunchLock(runtime / 'flash-write.lock'))
        except RuntimeError as exc:
            raise RuntimeError('FORCE_STOP_BLOCKED: FLASHING 쓰기 또는 종료 확인이 진행 중입니다.') from exc
        db = _plain_path(runtime / 'executions.db')
        if db.exists():
            try:
                connection = stack.enter_context(closing(sqlite3.connect(db.as_uri() + '?mode=rw', uri=True, timeout=2)))
                # Older Hosts persist the phase before starting a BAT. Hold the writer
                # reservation until all stop signals have been issued.
                connection.execute('BEGIN IMMEDIATE')
                tables = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                if 'jobs' not in tables:
                    raise ValueError('Missing jobs table')
                if 'connector_runs' in tables and connection.execute(
                    "SELECT 1 FROM connector_runs WHERE state='FLASHING' LIMIT 1"
                ).fetchone():
                    raise RuntimeError('FORCE_STOP_BLOCKED: FLASHING 작업 중입니다. 종료 확인 후 다시 시도하세요.')
                if 'connector_run_attempts' in tables and connection.execute(
                    "SELECT 1 FROM connector_run_attempts WHERE phase='FLASHING' AND state='RUNNING' LIMIT 1"
                ).fetchone():
                    raise RuntimeError('FORCE_STOP_BLOCKED: FLASHING 작업 중입니다. 종료 확인 후 다시 시도하세요.')
                for data, in connection.execute('SELECT data FROM jobs'):
                    job = json.loads(data)
                    if job.get('phase') == 'FLASHING' or (job.get('process_receipt') or {}).get('state') in {'RUNNING', 'UNKNOWN'}:
                        raise RuntimeError('FORCE_STOP_BLOCKED: FLASHING 프로세스의 종료를 확인하세요.')
            except (sqlite3.Error, ValueError, AttributeError, TypeError) as exc:
                raise RuntimeError('FORCE_STOP_BLOCKED: 퓨징 실행 기록을 확인할 수 없습니다.') from exc
        yield


def force_stop(home):
    home = _plain_path(home)
    runtime = home / 'runtime'
    with LaunchLock(runtime / 'connector-start.lock'), guard_flash_stop(runtime):
        endpoints = []
        try:
            result = _check_profile(home, inspect_only=False, endpoints=endpoints)
        except RuntimeError as initial:
            blocked = str(initial).startswith('FORCE_STOP_BLOCKED:')
            if not blocked and not str(initial).startswith('FORCE_STOP_PENDING:'):
                raise
            # Handles have closed. Verify the same profile once without signalling
            # anything. Preserve checkpoints if a current blocker still exists.
            try:
                result = _check_profile(home, inspect_only=True, endpoints=endpoints)
            except RuntimeError as current:
                if isinstance(initial, StopResidue) or not (blocked or isinstance(current, StopResidue)):
                    raise
                path = runtime / 'force-stop.json'
                detail = f'{initial} / {current}'
                try:
                    record = json.loads(path.read_bytes())
                except FileNotFoundError:
                    raise RuntimeError(detail) from current
                atomic_record(path, dict(record, detail=detail))
                raise RuntimeError(detail) from current
        from .ssh_tunnel import probe_remote_listener
        result['remote_ports'] = [probe_remote_listener(item) for item in endpoints]
        if not endpoints:
            result['remote_ports'] = [{'state': 'UNKNOWN', 'reason': 'NO_RECORDED_ENDPOINT'}]
        atomic_record(runtime / 'force-stop.json', result)
        return result


def check_before_start(home):
    """Caller holds connector-start.lock. Never kills processes or contacts Linux."""
    home = _plain_path(home)
    path = home / 'runtime/force-stop.json'
    if not path.exists():
        return
    record = json.loads(path.read_bytes())
    if not isinstance(record, dict):
        raise ValueError('Invalid force-stop retry record')
    if record.get('state') == 'FORCE_STOPPED':
        return
    if record.get('version') != 1 or record.get('state') not in ('FORCE_STOP_PENDING', 'FORCE_STOPPING'):
        raise ValueError('Invalid force-stop retry record')
    _check_profile(home, inspect_only=True, endpoints=[])


def _check_profile(home, *, inspect_only, endpoints):
    runtime = home / 'runtime'
    def read(name):
        path = _plain_path(runtime / name)
        value = json.loads(path.read_bytes()) if path.exists() else {}
        if not isinstance(value, dict):
            raise ValueError('Invalid connector process receipt')
        return value
    manager = read('connector-manager.json')
    active = read('active-endpoints.json')
    host_active = read('host-active.json')
    ssh_tunnel = read('ssh-tunnel.json')
    ownership = ssh_ownership.read(runtime)

    def remember_endpoints(data):
        for item in [data['last_endpoint'], *(r['endpoint'] for r in data['owners'])]:
            if item and item not in endpoints:
                endpoints.append(item)

    remember_endpoints(ownership)
    try:
        discovered = {} if inspect_only else discover_windows_processes(home)
    except (OSError, ValueError, RuntimeError):
        # Clean proven targets even if discovery is temporarily unavailable.
        # The second scan below is mandatory before confirming completion.
        discovered = {}
    manager_owner = manager.get('owner')
    runner_owners = (active.get('runner'), host_active.get('runner'))
    ssh_owners = (ssh_tunnel.get('transport'), ssh_tunnel.get('dashboard_transport'), active.get('transport'),
                  *(entry['process'] for entry in ownership['owners']))
    targets = [value for value in [
        *(proc for group in discovered.values() for proc in group),
        manager_owner, active.get('owner'), host_active.get('owner'), *runner_owners, *ssh_owners,
    ] if value is not None]
    if not inspect_only:
        if (_lock_held(runtime / 'connector-manager.lock')
                and not (discovered.get('manager') or _live_receipt(manager_owner))):
            raise RuntimeError('FORCE_STOP_BLOCKED: connector-manager.lock의 Manager 소유권을 확인할 수 없습니다.')
        if (_lock_held(runtime / 'runner.lock')
                and not (discovered.get('host') or any(map(_live_receipt, runner_owners)))):
            raise RuntimeError('FORCE_STOP_BLOCKED: runner.lock의 Host 소유권을 확인할 수 없습니다.')
        if (_lock_held(runtime / 'ssh-tunnel.lock')
                and not (discovered.get('ssh') or discovered.get('manager') or any(map(_live_receipt, ssh_owners))
                         or (ssh_tunnel.get('ssh_state') in _IDLE_SSH_STATES and _live_receipt(manager_owner)))):
            raise RuntimeError('FORCE_STOP_BLOCKED: ssh-tunnel.lock의 SSH 터널 소유권을 확인할 수 없습니다.')

    def verify(stopped):
        found = discover_windows_processes(home)
        remaining = [dict(p, role=role) for role, group in found.items() for p in group]
        locks = [name for name in _PROCESS_LOCKS if _lock_held(runtime / name)]
        try:
            _verify_legacy_ssh(active, stopped)
        except StopResidue as exc:
            remaining.extend(exc.processes)
        ownership = ssh_ownership.read(runtime)
        remember_endpoints(ownership)
        if inspect_only or locks:
            owners = [r for r in ownership['owners'] if recorded_process_alive(r['process'])]
        else:
            owners = ssh_ownership.update(runtime, is_alive=recorded_process_alive)['owners']
        remaining.extend(dict(r['process'], role='ssh') for r in owners)
        if remaining or locks:
            raise StopResidue(remaining, locks)

    path = runtime / 'force-stop.json'
    result = stop_recorded(path, targets, verify_stopped=verify, inspect_only=inspect_only)
    if not inspect_only:
        result['discovered_processes'] = discovered
    return result
