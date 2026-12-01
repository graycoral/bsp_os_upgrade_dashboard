"""Real-time connector.log viewing, 3s Host status failure/recovery logging, and Manager isolation."""
import json
import os
import threading
import time

import pytest
from fastapi.testclient import TestClient

from backend.gui_test.connector.logs import (
    CONNECTOR_LOG_MAX_BYTES,
    CONNECTOR_LOG_MAX_LINES,
    logger as connector_logger,
    read_connector_log,
)
from backend.gui_test.connector.preview import MockConnector
from backend.gui_test.connector.settings import Settings
from backend.gui_test.connector.supervisor import Manager, create_manager_app
from backend.gui_test.core.models import TestError

ORIGIN = 'http://127.0.0.1:18775'
TOKEN = 'fixture-log-view-' + 'x' * 32


def _make_stub_manager(home):
    manager = object.__new__(Manager)
    manager.home = home
    manager.runtime = home / 'runtime'
    manager.settings = Settings(home)
    manager.log = connector_logger(home)
    manager.control_lock = threading.RLock()
    manager.probe_lock = threading.RLock()
    manager.putty_cleanup = {}
    manager.ssh_supervisor = None
    manager.host_url = None
    manager.thread = None
    manager.auto_connect_requested = False
    manager.auto_connect_error = ''
    manager._status_failure_count = 0
    manager._status_failure_first_ts = None
    manager.cached = {
        'state': 'CONNECTED',
        'local_state': 'READY',
        'ssh_state': 'CONNECTED',
        'overall_connection_state': 'CONNECTED',
        'fresh': True,
        'last_checked_at': time.time(),
        'boards': [{'board_id': 'board-a', 'com': 'COM7', 'state': 'CONNECTED'}],
        'error': '',
        'stages': {'local': 'READY', 'ssh': 'CONNECTED', 'overall': 'CONNECTED'},
        'console': {'boards': [], 'errors': []},
        'executions': [],
    }
    return manager


def _login_browser(app, client):
    ticket_resp = client.post('/browser-ticket', headers={'Authorization': 'Bearer ' + TOKEN}, json={})
    assert ticket_resp.status_code == 200
    ticket = ticket_resp.json()['url'].split('#ticket=')[1]
    ui = app.state.browser_ui
    sess = client.post(ui.prefix + '/session', headers={'Origin': ORIGIN}, json={'ticket': ticket})
    assert sess.status_code == 200
    return ui, {'Origin': ORIGIN, 'X-Connector-CSRF': sess.json()['csrf']}


def test_status_poll_logs_consecutive_failures_and_recovery_matching_file(tmp_path, monkeypatch):
    manager = _make_stub_manager(tmp_path)
    timestamps = iter([1764590400.0, 1764590403.0, 1764590406.0, 1764590409.0])
    monkeypatch.setattr('backend.gui_test.connector.supervisor.now', lambda: next(timestamps))

    attempts = [
        RuntimeError('Windows Host GET /v1/inventory: WinError 10054 (Connection reset by peer) token=secret-123'),
        RuntimeError('Windows Host GET /v1/inventory: WinError 10054 (Connection reset by peer) token=secret-123'),
        RuntimeError('Windows Host GET /v1/console: WinError 10054 (Connection reset by peer)'),
        {
            'state': 'CONNECTED',
            'local_state': 'READY',
            'ssh_state': 'CONNECTED',
            'overall_connection_state': 'CONNECTED',
            'fresh': True,
            'last_checked_at': 1764590409.0,
            'boards': [{'board_id': 'board-a', 'com': 'COM7', 'state': 'CONNECTED'}],
            'error': '',
            'stages': {'local': 'READY', 'ssh': 'CONNECTED', 'overall': 'CONNECTED'},
            'console': {'boards': [], 'errors': []},
            'executions': [],
        },
    ]

    def fake_probe():
        outcome = attempts.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    manager.probe = fake_probe

    # 3 consecutive failures (including identical error message twice)
    manager._poll_status_once()
    assert manager.cached['state'] == 'ERROR' and manager.cached['fresh'] is False
    manager._poll_status_once()
    assert manager._status_failure_count == 2
    manager._poll_status_once()
    assert manager._status_failure_count == 3

    # Recovery on 4th poll
    manager._poll_status_once()
    assert manager._status_failure_count == 0
    assert manager.cached['state'] == 'CONNECTED' and manager.cached['fresh'] is True

    log_file = tmp_path / 'logs' / 'connector.log'
    assert log_file.is_file()
    file_text = log_file.read_text(encoding='utf-8').strip()

    assert 'STATUS_UNAVAILABLE count=1 at=' in file_text
    assert 'STATUS_UNAVAILABLE count=2 first=' in file_text
    assert 'STATUS_UNAVAILABLE count=3 first=' in file_text
    assert 'STATUS_RECOVERED count=3 first=' in file_text
    assert 'state=CONNECTED' in file_text
    assert 'secret-123' not in file_text
    assert '[REDACTED]' in file_text

    # Manager API and Browser UI API must match the file content exactly
    app = create_manager_app(manager, TOKEN, browser_origin=ORIGIN)
    with TestClient(app, base_url=ORIGIN, client=('127.0.0.1', 2345)) as client:
        ipc_resp = client.get('/connector-log', headers={'Authorization': 'Bearer ' + TOKEN})
        assert ipc_resp.status_code == 200
        assert ipc_resp.json()['text'] == file_text

        ui, _ = _login_browser(app, client)
        web_resp = client.get(ui.prefix + '/api/connector-log')
        assert web_resp.status_code == 200
        payload = web_resp.json()
        assert payload['exists'] is True
        assert payload['path'] == 'logs/connector.log'
        assert payload['text'] == file_text


def test_connector_log_available_during_host_outage_without_contacting_host(tmp_path):
    manager = _make_stub_manager(tmp_path)

    def failing_probe():
        raise RuntimeError('Windows Host GET /v1/identity: ECONNRESET (Connection reset by peer)')

    manager.probe = failing_probe
    manager._poll_status_once()

    # After outage, Host must NOT be contacted when reading connector.log
    def forbidden_probe():
        raise AssertionError('Host probe must not be called for /connector-log')

    manager.probe = forbidden_probe
    app = create_manager_app(manager, TOKEN, browser_origin=ORIGIN)
    with TestClient(app, base_url=ORIGIN, client=('127.0.0.1', 2346)) as client:
        # Unauthenticated requests remain blocked
        assert client.get('/connector-log').status_code == 401
        ui, _ = _login_browser(app, client)
        assert client.get(ui.prefix + '/api/status').json()['state'] == 'ERROR'

        web_resp = client.get(ui.prefix + '/api/connector-log')
        assert web_resp.status_code == 200
        body = web_resp.json()
        assert 'STATUS_UNAVAILABLE count=1' in body['text']
        assert '/v1/identity' in body['text']


def test_connector_log_redaction_size_and_line_bounds_and_symlink_rejection(tmp_path):
    logs_dir = tmp_path / 'logs'
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / 'connector.log'

    # Redaction check on raw file contents
    log_file.write_text(
        '2026-12-01 09:00:00,000 INFO Authorization: Bearer topsecret.jwt.token\n'
        '2026-12-01 09:00:03,000 ERROR STATUS_UNAVAILABLE password=my-pass-value secret=xyz\n',
        encoding='utf-8',
    )
    redacted = read_connector_log(tmp_path)
    assert 'topsecret.jwt.token' not in redacted['text']
    assert 'my-pass-value' not in redacted['text']
    assert 'xyz' not in redacted['text']
    assert '[REDACTED]' in redacted['text']

    # Line bound (1,000 lines max)
    log_file.write_text(
        '\n'.join(f'2026-12-01 09:00:00,000 INFO line-{i}' for i in range(1500)) + '\n',
        encoding='utf-8',
    )
    bounded_lines = read_connector_log(tmp_path)
    assert bounded_lines['truncated'] is True
    assert bounded_lines['line_count'] <= CONNECTOR_LOG_MAX_LINES
    assert 'line-1499' in bounded_lines['text']
    assert 'line-0\n' not in bounded_lines['text']

    # Byte bound (64 KiB max)
    log_file.write_text(
        '\n'.join(f'2026-12-01 09:00:00,000 INFO {"A" * 200} idx={i}' for i in range(600)) + '\n',
        encoding='utf-8',
    )
    bounded_bytes = read_connector_log(tmp_path)
    assert bounded_bytes['truncated'] is True
    assert bounded_bytes['returned_bytes'] <= CONNECTOR_LOG_MAX_BYTES
    assert 'idx=599' in bounded_bytes['text']

    # Symlink safety
    secret_target = tmp_path / 'outside.txt'
    secret_target.write_text('outside-content', encoding='utf-8')
    log_file.unlink()
    log_file.symlink_to(secret_target)
    with pytest.raises(TestError) as exc_info:
        read_connector_log(tmp_path)
    assert exc_info.value.code == 'LOG_UNAVAILABLE'
    assert exc_info.value.status == 409


def test_qt_connector_log_tab_search_filter_copy_and_com_preserved(tmp_path):
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    from PySide6.QtCore import QThreadPool
    from PySide6.QtWidgets import QApplication
    from backend.gui_test.connector.gui import ConnectorWindow

    logs_dir = tmp_path / 'logs'
    logs_dir.mkdir(parents=True, exist_ok=True)
    (logs_dir / 'connector.log').write_text(
        '2026-12-01 10:00:00,000 INFO CONNECTOR_STARTED\n'
        '2026-12-01 10:00:03,000 ERROR STATUS_UNAVAILABLE count=1 at=2026-12-01 10:00:03 token=qt-secret-99\n'
        '2026-12-01 10:00:06,000 INFO STATUS_RECOVERED count=1 first=2026-12-01 10:00:03 at=2026-12-01 10:00:06 state=CONNECTED\n',
        encoding='utf-8',
    )

    app = QApplication.instance() or QApplication([])
    adapter = MockConnector(tmp_path)
    adapter.connect()
    window = ConnectorWindow(adapter)
    window.timer.stop()
    window.load_settings(adapter.settings())
    window.render(adapter.status())
    window.connector_log_data = adapter.connector_log()

    # Switch to 커넥터 로그 tab (index 4); existing tabs 0..3 remain intact
    assert window.log_source.count() == 5
    assert window.log_source.tabText(4) == '커넥터 로그'
    window.log_source.setCurrentIndex(4)
    text = window.log_text.toPlainText()
    assert 'STATUS_UNAVAILABLE count=1' in text
    assert 'STATUS_RECOVERED count=1' in text
    assert 'qt-secret-99' not in text
    assert '[REDACTED]' in text

    # Error-only filter keeps ERROR line and hides INFO lines
    window.errors_only.setChecked(True)
    filtered = window.log_text.toPlainText()
    assert 'STATUS_UNAVAILABLE count=1' in filtered
    assert 'STATUS_RECOVERED' not in filtered

    # Search filter works together
    window.errors_only.setChecked(False)
    window.search.setText('RECOVERED')
    searched = window.log_text.toPlainText()
    assert 'STATUS_RECOVERED count=1' in searched
    assert 'STATUS_UNAVAILABLE' not in searched

    # Copy preserves redaction
    window.copy.click()
    assert 'STATUS_RECOVERED count=1' in QApplication.clipboard().text()
    assert 'qt-secret-99' not in QApplication.clipboard().text()

    # Existing COM board selection & console tab (0) remain preserved
    window.search.setText('')
    window.log_source.setCurrentIndex(0)
    assert 'Starting kernel' in window.log_text.toPlainText()
    assert window.selected_board() == 'board-a'

    window.close()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()


def test_connector_log_tail_boundary_preserves_full_line_and_hides_partial_secret(tmp_path):
    logs_dir = tmp_path / 'logs'
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / 'connector.log'

    # 1) Single line exceeding 64 KiB with secret suffix: must drop partial line completely
    suffix = 'single-secret-line'
    log_file.write_text('password=' + 'X' * 70_000 + suffix, encoding='utf-8')
    res = read_connector_log(tmp_path)
    assert res['truncated'] is True
    assert suffix not in res['text']
    assert res['text'] == ''

    # 2) Exact newline boundary: byte immediately before tail is '\n', so full first line is kept
    log_file.write_text('previous\n1234567\n1234567\n', encoding='utf-8')
    res_exact = read_connector_log(tmp_path, max_bytes=16)
    assert res_exact['truncated'] is True
    assert res_exact['text'].splitlines() == ['1234567', '1234567']

    # 3) Mid-line boundary followed by complete line: partial credential line dropped, next line kept
    log_file.write_text('password=leaked-mid-secret\nsecond-ok-line\n', encoding='utf-8')
    res_mid = read_connector_log(tmp_path, max_bytes=len('mid-secret\nsecond-ok-line\n'))
    assert res_mid['truncated'] is True
    assert 'leaked-mid-secret' not in res_mid['text']
    assert 'mid-secret' not in res_mid['text']
    assert res_mid['text'].splitlines() == ['second-ok-line']


def test_status_poll_does_not_log_recovery_for_non_fresh_or_disconnected(tmp_path, monkeypatch):
    manager = _make_stub_manager(tmp_path)
    ticks = iter([1764591000.0, 1764591003.0, 1764591006.0, 1764591009.0, 1764591012.0])
    monkeypatch.setattr('backend.gui_test.connector.supervisor.now', lambda: next(ticks))

    outcomes = [
        RuntimeError('Windows Host GET /v1/inventory: WinError 10054'),
        {'state': 'DISCONNECTED', 'local_state': 'STOPPED', 'boards': [], 'error': '', 'stages': {}, 'console': {'boards': [], 'errors': []}, 'executions': []},
        RuntimeError('Windows Host GET /v1/inventory: WinError 10054'),
        {'state': 'CONNECTING', 'local_state': 'STARTING', 'fresh': False, 'boards': [], 'error': '', 'stages': {}, 'console': {'boards': [], 'errors': []}, 'executions': []},
        {'state': 'CONNECTED', 'local_state': 'READY', 'fresh': True, 'stale': False, 'last_checked_at': 1764591012.0,
         'boards': [{'board_id': 'board-a', 'com': 'COM7', 'state': 'CONNECTED'}], 'error': '', 'stages': {'local': 'READY'}, 'console': {'boards': [], 'errors': []}, 'executions': []},
    ]

    def fake_probe():
        item = outcomes.pop(0)
        if isinstance(item, Exception):
            raise item
        return item

    manager.probe = fake_probe

    # Failure -> DISCONNECTED (no fresh): no STATUS_RECOVERED logged, counter reset
    manager._poll_status_once()
    assert manager._status_failure_count == 1
    manager._poll_status_once()
    assert manager._status_failure_count == 0
    text_after_disconnect = (tmp_path / 'logs' / 'connector.log').read_text(encoding='utf-8')
    assert 'STATUS_RECOVERED' not in text_after_disconnect

    # Failure -> CONNECTING (fresh=False): still no STATUS_RECOVERED logged
    manager._poll_status_once()
    assert manager._status_failure_count == 1
    manager._poll_status_once()
    assert manager._status_failure_count == 1
    text_after_connecting = (tmp_path / 'logs' / 'connector.log').read_text(encoding='utf-8')
    assert 'STATUS_RECOVERED' not in text_after_connecting

    # Finally fresh=True CONNECTED: logs STATUS_RECOVERED once
    manager._poll_status_once()
    assert manager._status_failure_count == 0
    final_text = (tmp_path / 'logs' / 'connector.log').read_text(encoding='utf-8')
    assert final_text.count('STATUS_RECOVERED') == 1
    assert 'STATUS_RECOVERED count=1' in final_text


def test_qt_connector_log_polls_only_when_tab_visible_and_non_blocking(tmp_path):
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    from PySide6.QtCore import QThreadPool
    from PySide6.QtWidgets import QApplication
    from backend.gui_test.connector.gui import ConnectorWindow

    app = QApplication.instance() or QApplication([])
    adapter = MockConnector(tmp_path)
    adapter.connect()
    log_calls = []
    status_calls = []
    orig_log = adapter.connector_log
    orig_status = adapter.status
    adapter.connector_log = lambda: (log_calls.append(1), orig_log())[1]
    adapter.status = lambda: (status_calls.append(1), orig_status())[1]

    window = ConnectorWindow(adapter)
    window.timer.stop()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    log_calls.clear()
    status_calls.clear()

    # Log panel hidden -> poll() must NOT fetch connector_log
    assert not window.log_panel.isVisible()
    window.poll()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    assert len(log_calls) == 0
    assert len(status_calls) == 1

    # Log panel open on console tab (0) -> still must NOT fetch connector_log
    window.log_toggle.setChecked(True)
    window.log_source.setCurrentIndex(0)
    window.poll()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    assert len(log_calls) == 0

    # Switch to 커넥터 로그 tab (4) -> fetches immediately
    window.log_source.setCurrentIndex(4)
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    assert len(log_calls) == 1

    # Pending status does NOT block connector_log polling, and vice versa
    window.pending = True
    window.poll()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    assert len(log_calls) == 2

    window.pending = False
    window.connector_log_pending = True
    before_status = len(status_calls)
    window.poll()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    assert len(status_calls) == before_status + 1
    assert len(log_calls) == 2
    window.connector_log_pending = False

    # Switching to Settings tab (index 1) stops connector_log polling
    window.tabs.setCurrentIndex(1)
    window.poll()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
    assert len(log_calls) == 2

    window.close()
    QThreadPool.globalInstance().waitForDone(5000)
    app.processEvents()
