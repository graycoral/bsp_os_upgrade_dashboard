"""Select settings reported by peers on the current personal connector transport."""
import time


def connection_peers(tunnel, diag):
    """Yield reports received on this transport, newest first as ordered by the Host."""
    from .ssh_tunnel import _same_linux_host
    since = tunnel.get('transport_started_at') or tunnel.get('connected_since')
    server = tunnel.get('server')
    if not server or not isinstance(since, (int, float)):
        return
    for peer in (diag.get('peers') or {}).get('recent', []):
        if not isinstance(peer, dict):
            continue
        seen = peer.get('observed_at')
        if (peer.get('target_port') == tunnel.get('remote_runner_port') and isinstance(seen, (int, float))
                and since <= seen <= diag.get('checked_at', time.time()) and _same_linux_host(peer.get('linux_host'), server)):
            yield peer


def reported_settings(peer):
    from ..core.connector_diagnostics import settings_preview
    diagnostics = peer.get('linux_diagnostics')
    if not isinstance(diagnostics, dict):
        return None
    settings = settings_preview(diagnostics.get('shared_execution_settings'))
    if settings and settings['revision'] == diagnostics.get('active_shared_revision'):
        return settings


def plugin_receipt(tunnel, diag, runner_id, *, headless_port=None):
    if headless_port is None:
        peers = connection_peers(tunnel, diag)
    else:
        # A personal Host without a Manager only has its own observations and port.
        peers = (p for p in (diag.get('peers') or {}).get('recent', [])
                 if isinstance(p, dict) and p.get('target_port') == headless_port)
    from ..core.connector_diagnostics import plugin_location_preview, settings_preview
    for peer in peers:
        if peer.get('peer_type') != 'plugin':
            continue
        state = 'CONNECTED'
        if peer.get('stale') is not False:
            state = 'STALE'
        elif peer.get('client_status') != 'OK' or peer.get('expected_runner_id') != runner_id:
            state = 'MISMATCH'
        diagnostics = peer.get('linux_diagnostics')
        raw = diagnostics.get('shared_execution_settings') if isinstance(diagnostics, dict) else None
        received = settings_preview(raw)
        if received:
            # The form fills optional defaults. The receipt shows only fields that were sent.
            for group in ('integration', 'timeouts'):
                received[group] = {k: v for k, v in received[group].items() if k in raw[group]}
            received.pop('read_only')
            if isinstance(raw.get('read_only'), bool):
                received['read_only'] = raw['read_only']
        location = plugin_location_preview(diagnostics.get('plugin_location')) if isinstance(diagnostics, dict) else {}
        flash = None
        if state == 'CONNECTED' and received and received['revision'] == diagnostics.get('active_shared_revision'):
            flash = {k: received['integration'][k] for k in ('installer_path', 'flash_profile', 'installer_roots')
                     if k in received['integration']}
        return {'state': state, 'flash': flash, 'location': location, 'observed_at': peer['observed_at'], 'linux_host': peer['linux_host'],
                'port': peer['target_port'], 'settings': received}
    return None
