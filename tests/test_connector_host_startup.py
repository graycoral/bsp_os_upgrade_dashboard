"""Windows Manager startup diagnostics without launching a Host or opening ports."""

import json
import os
from pathlib import Path
import threading
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
import pytest

from backend.gui_test.connector import supervisor
from backend.gui_test.core.models import TestError
from backend.gui_test.execution import launch


@pytest.fixture
def host_start(tmp_path, monkeypatch):
    owner = {'pid': os.getpid(), 'creation_time': '100'}
    runner = {'pid': owner['pid'] + 1, 'creation_time': '200'}
    runner_id = 'a' * 32
    manager = supervisor.Manager.__new__(supervisor.Manager)
    manager.home = tmp_path
    manager.runtime = tmp_path / 'runtime'
    manager.remote_runner_port = 8771
    process = Mock(pid=runner['pid'], returncode=None)
    process.poll.return_value = None
    identity = Mock(side_effect={owner['pid']: owner, runner['pid']: runner}.get)
    monkeypatch.setattr(supervisor, 'process_identity', identity)
    monkeypatch.setattr(launch, 'process_identity', identity)
    monkeypatch.setattr(supervisor.time, 'sleep', Mock())
    lock_held = Mock(return_value=True)
    monkeypatch.setattr(supervisor, '_lock_held', lock_held)
    probe = Mock(return_value=httpx.Response(200, json={'runner_id': runner_id}))
    client = Mock()
    client.return_value.__enter__ = Mock(return_value=SimpleNamespace(get=probe))
    client.return_value.__exit__ = Mock(return_value=False)
    monkeypatch.setattr(httpx, 'Client', client)

    def spawn(cmd, **kwargs):
        assert Path(kwargs['stdout'].name) == manager.runtime.resolve() / 'setup-runner.log'
        receipt_path = Path(cmd[cmd.index('--startup-receipt') + 1])
        if fixture.receipt_mode == 'invalid':
            receipt_path.write_text('{', encoding='utf-8')
        elif fixture.receipt_mode != 'missing':
            receipt_runner = runner
            if fixture.receipt_mode == 'foreign':
                receipt_runner = runner | {'creation_time': '150'}
            launch.write_receipt(receipt_path, {
                'version': 1,
                'launch_id': cmd[cmd.index('--launch-id') + 1],
                'owner': owner,
                'runner': receipt_runner,
                'runner_id': runner_id,
                'runner_port': 18772,
            })
        return process

    monkeypatch.setattr(supervisor.subprocess, 'Popen', spawn)
    fixture = SimpleNamespace(manager=manager, owner=owner, runner=runner, identity=identity,
                              process=process, probe=probe, lock_held=lock_held, receipt_mode='valid')
    return fixture


def test_host_start_retries_unavailable_child_identity_before_using_receipt(host_start):
    host_start.identity.side_effect = [host_start.owner, None, host_start.runner,
                                       host_start.runner, host_start.runner]
    result = host_start.manager._spawn_host_process(8772)

    assert result['runner_port'] == 18772
    assert result['runner'] == host_start.runner
    active = json.loads((host_start.manager.runtime / 'host-active.json').read_text(encoding='utf-8'))
    assert active['local_state'] == 'READY'
    host_start.probe.assert_called_once_with('http://127.0.0.1:18772/v1/identity')
    host_start.process.terminate.assert_not_called()


@pytest.mark.parametrize(('failure', 'detail', 'actual_port'), [
    ('identity', 'Host 프로세스 식별 정보 미확인', '미확인'),
    ('missing', '시작 기록 대기 중', '미확인'),
    ('invalid', '시작 기록 검증 실패', '미확인'),
    ('foreign', '시작 기록 검증 실패', '미확인'),
    ('http', '/v1/identity HTTP 503', '18772'),
    ('transport', '/v1/identity 연결 실패 (ConnectError)', '18772'),
    ('json', '/v1/identity 응답 형식 오류', '18772'),
    ('wrong_runner', '/v1/identity runner_id 불일치', '18772'),
    ('lock', 'runner.lock 미확인', '18772'),
])
def test_host_start_timeout_identifies_blocking_gate(host_start, failure, detail, actual_port):
    if failure == 'identity':
        host_start.identity.side_effect = {host_start.owner['pid']: host_start.owner}.get
    elif failure in {'missing', 'invalid', 'foreign'}:
        host_start.receipt_mode = failure
    elif failure == 'http':
        host_start.probe.return_value = httpx.Response(503)
    elif failure == 'transport':
        host_start.probe.side_effect = httpx.ConnectError('fixture')
    elif failure == 'json':
        host_start.probe.return_value = httpx.Response(200, json=[])
    elif failure == 'wrong_runner':
        host_start.probe.return_value = httpx.Response(200, json={'runner_id': 'b' * 32})
    else:
        host_start.lock_held.return_value = False

    with pytest.raises(TestError) as failure_info:
        host_start.manager._spawn_host_process(8772)

    error = failure_info.value
    assert error.code == 'HOST_START_TIMEOUT'
    assert error.status == 500
    assert detail in error.message
    assert f'PID {host_start.process.pid}' in error.message
    assert '요청 포트 8772' in error.message
    assert f'실제 포트 {actual_port}' in error.message
    assert str(host_start.manager.runtime.resolve() / 'setup-runner.log') in error.message
    assert not (host_start.manager.runtime / 'host-active.json').exists()
    if failure in {'identity', 'missing', 'invalid', 'foreign'}:
        host_start.probe.assert_not_called()
    host_start.process.terminate.assert_called_once_with()


def test_host_start_reports_child_exit_before_readiness_checks(host_start):
    host_start.process.returncode = 3
    host_start.process.poll.return_value = 3

    with pytest.raises(TestError) as failure_info:
        host_start.manager._spawn_host_process(8772)

    error = failure_info.value
    assert error.code == 'HOST_START_FAILED'
    assert '코드 3' in error.message
    assert f'PID {host_start.process.pid}' in error.message
    assert str(host_start.manager.runtime.resolve() / 'setup-runner.log') in error.message
    host_start.probe.assert_not_called()
    host_start.process.terminate.assert_not_called()


def test_host_start_never_marks_reused_process_generation_ready(host_start):
    reused = host_start.runner | {'creation_time': '300'}
    host_start.identity.side_effect = [host_start.owner, host_start.runner, reused] + [reused] * 79

    with pytest.raises(TestError) as failure_info:
        host_start.manager._spawn_host_process(8772)

    assert failure_info.value.code == 'HOST_START_TIMEOUT'
    assert 'Host 프로세스 식별 정보 재확인 실패' in failure_info.value.message
    assert not (host_start.manager.runtime / 'host-active.json').exists()


def test_auto_connect_shows_reported_http_status_without_appending_manager_status(host_start, monkeypatch):
    manager = host_start.manager
    manager.control_lock = threading.RLock()
    manager.auto_connect_requested = True
    manager.host_url = None
    manager.ssh_supervisor = None
    manager.mirror_applying = False
    manager.settings = SimpleNamespace(read=lambda: {'_setup': {'server': 'example', 'account': 'bsp'}})
    manager.log = Mock()
    manager.connect = lambda: manager._spawn_host_process(8772)
    host_start.probe.return_value = httpx.Response(503)
    monkeypatch.setattr(supervisor, 'read_active', lambda _: None)
    monkeypatch.setattr(supervisor, 'read_host_active', lambda _: None)

    manager._auto_connect()

    assert manager.auto_connect_error.startswith('자동 연결 실패 · ')
    assert '/v1/identity HTTP 503' in manager.auto_connect_error
    assert manager.auto_connect_error.endswith('(HOST_START_TIMEOUT)')
    assert '500' not in manager.auto_connect_error
    manager.log.error.assert_called_once_with('%s', manager.auto_connect_error)
