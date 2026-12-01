import os
import threading

import pytest

from backend.gui_test.connector.settings import Settings
from backend.gui_test.execution.host import Host
from backend.gui_test.tests.test_serial_multiplexer import BOARD, FakePort, wait_for


def test_console_default_reads_physical_port_and_recovers_after_power_cycle(tmp_path, monkeypatch):
    import serial

    available = threading.Event()
    opened = []

    def serial_port(**settings):
        port = FakePort()
        def open_port():
            assert port.port == 'COM7' and settings['baudrate'] == 9600
            if not available.is_set():
                raise PermissionError('port unavailable')
            opened.append(port)
        port.open = open_port
        return port

    monkeypatch.setattr(serial, 'Serial', serial_port)
    profile = Settings(tmp_path).save({'boards': [BOARD], '_setup': {'server':'linux', 'account':'tester'},
                                       'serial_settings': {'board-a': {'baudrate':9600}}})
    assert profile['serial_transport'] == 'console'
    host = Host(profile, tmp_path/'runtime', ports=lambda: {'COM7'} if available.is_set() else set())
    def board():
        return host.inventory()['boards'][0]
    def console():
        return host.console.projection()['boards'][0]
    try:
        from fastapi.testclient import TestClient
        from backend.gui_test.execution.host import create_app
        client = TestClient(create_app(host), client=('127.0.0.1', 123))
        try:
            rejected = client.post('/v1/serial-control', json={'board_id':'board-a','manual':True})
            assert rejected.status_code == 409 and rejected.json()['code'] == 'SERIAL_SHARING_REQUIRED'
            assert client.get('/v1/identity').json()['serial_proxy_v1'] is False
            change = client.put('/v1/control/settings', json={'patch': {'serial_transport':'proxy'}})
            assert change.status_code == 409 and change.json()['code'] == 'CONNECTOR_BUSY'
            assert host.connector.get_settings()['settings']['serial_transport'] == 'console'
        finally:
            client.close()
        host.recover()
        wait_for(lambda: board()['console_code'] == 'OBSERVER_UNAVAILABLE')
        available.set()
        wait_for(lambda: board()['console_code'] == 'CONSOLE_READY')
        assert board()['serial_transport'] == 'console' and 'serial_proxy' not in board()
        assert host.multiplexers is None and len(opened) == 1
        opened[0].input.put(b'first boot\n')
        wait_for(lambda: 'first boot' in console()['text'])
        epoch = console()['observer_epoch']
        available.clear()
        opened[0].opened = False
        wait_for(lambda: board()['console_code'] == 'OBSERVER_UNAVAILABLE')
        available.set()
        wait_for(lambda: board()['state'] == 'CONNECTED' and board()['console_code'] == 'CONSOLE_READY')
        assert len(opened) == 2 and console()['observer_epoch'] != epoch
        opened[1].input.put(b'second boot\n')
        wait_for(lambda: 'second boot' in console()['text'])
        assert all(not port.written for port in opened)
    finally:
        host.close()
    assert not opened[-1].opened


def test_switch_to_sharing_and_back_survives_managed_start(tmp_path):
    from backend.gui_test.connector.automatic_serial import prepare_locked
    settings = Settings(tmp_path)
    settings.save({'boards': [BOARD], '_setup': {'server':'linux', 'account':'tester'}})
    for mode in ('proxy', 'console'):
        settings.save({'serial_transport':mode})
        prepare_locked(tmp_path)
        assert Settings(tmp_path).read()['serial_transport'] == mode


@pytest.mark.skipif(os.name != 'posix', reason='requires POSIX pseudo-terminals')
def test_direct_console_reopens_same_device_path_after_usb_replacement(tmp_path, monkeypatch):
    import serial

    device = tmp_path / 'uart'
    masters = []
    def attach():
        master, slave = os.openpty()
        masters.append(master)
        device.symlink_to(os.ttyname(slave))
        os.close(slave)
        return master

    # Map the board's Windows COM name to a replaceable local OS device.
    from backend.gui_test.connector import multiplexer
    def open_pty(com, settings):
        assert com == 'COM7'
        return serial.Serial(str(device), baudrate=9600, timeout=.05, exclusive=True)
    monkeypatch.setattr(multiplexer, 'open_board_port', open_pty)
    first = attach()
    host = Host({'boards':[BOARD], 'serial_transport':'console'}, tmp_path/'runtime',
                ports=lambda: {'COM7'} if device.exists() else set())
    def console_text():
        rows = host.console.projection()['boards']
        return rows[0]['text'] if rows else ''
    try:
        host.recover()
        wait_for(lambda: host.inventory()['boards'][0]['console_code'] == 'CONSOLE_READY')
        os.write(first, b'boot one\n')
        wait_for(lambda: 'boot one' in console_text())
        device.unlink()
        os.close(masters.pop())
        wait_for(lambda: host.inventory()['boards'][0]['console_code'] == 'OBSERVER_UNAVAILABLE')
        replacement = attach()
        wait_for(lambda: host.inventory()['boards'][0]['console_code'] == 'CONSOLE_READY')
        os.write(replacement, b'boot two\n')
        wait_for(lambda: 'boot two' in console_text())
    finally:
        host.close()
        for fd in masters:
            os.close(fd)
