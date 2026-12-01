"""Identical redaction for file, GUI and clipboard; bounded rotating files."""
import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
import re

from ..core.models import TestError

CONNECTOR_LOG_MAX_BYTES = 65536
CONNECTOR_LOG_MAX_LINES = 1000


def redact(text):
    text = str(text)
    text = re.sub(r'(?i)(Bearer\s+)[A-Za-z0-9._~+/=-]+', r'\1[REDACTED]', text)
    return re.sub(r'(?im)((?:token|password|secret|authorization)[\w-]*\s*[:=]\s*)[^\r\n,}]+', r'\1[REDACTED]', text)


class SafeFormatter(logging.Formatter):
    def format(self, record): return redact(super().format(record))


def logger(home):
    folder = Path(home) / 'logs'; folder.mkdir(parents=True, exist_ok=True)
    value = logging.getLogger('connector.' + str(folder))
    if not value.handlers:
        handler = RotatingFileHandler(folder / 'connector.log', maxBytes=1024 * 1024, backupCount=3, encoding='utf-8')
        handler.setFormatter(SafeFormatter('%(asctime)s %(levelname)s %(message)s'))
        value.addHandler(handler); value.setLevel(logging.INFO); value.propagate = False
    return value


def _drop_partial_leading_line(raw):
    newline = raw.find(b'\n')
    if newline < 0:
        return b''
    return raw[newline + 1:]


def _tail_utf8_lines(text, max_bytes):
    encoded = text.encode('utf-8')
    if len(encoded) <= max_bytes:
        return text, False
    start = len(encoded) - max_bytes
    prev_byte = encoded[start - 1:start]
    tail = encoded[start:]
    if prev_byte != b'\n':
        tail = _drop_partial_leading_line(tail)
    return tail.decode('utf-8', errors='replace'), True


def read_connector_log(home, *, max_bytes=CONNECTOR_LOG_MAX_BYTES, max_lines=CONNECTOR_LOG_MAX_LINES):
    """Read bounded tail of home/logs/connector.log directly without contacting Host."""
    max_bytes = max(1, min(int(max_bytes), CONNECTOR_LOG_MAX_BYTES))
    max_lines = max(1, min(int(max_lines), CONNECTOR_LOG_MAX_LINES))
    folder = Path(home) / 'logs'
    path = folder / 'connector.log'
    if folder.is_symlink() or path.is_symlink():
        raise TestError('로그 파일 경로가 안전하지 않습니다.', 'LOG_UNAVAILABLE', 409)
    if not path.is_file():
        return {
            'path': 'logs/connector.log',
            'exists': False,
            'text': '',
            'truncated': False,
            'total_bytes': 0,
            'returned_bytes': 0,
            'line_count': 0,
            'max_bytes': max_bytes,
            'max_lines': max_lines,
            'updated_at': None,
        }
    try:
        with path.open('rb') as stream:
            stat = os.fstat(stream.fileno())
            total_bytes = stat.st_size
            updated_at = stat.st_mtime
            byte_truncated = total_bytes > max_bytes
            if byte_truncated:
                start = total_bytes - max_bytes
                stream.seek(start - 1)
                chunk = stream.read(max_bytes + 1)
                prev_byte, raw = chunk[:1], chunk[1:]
                if prev_byte != b'\n':
                    raw = _drop_partial_leading_line(raw)
            else:
                raw = stream.read(max_bytes)
    except OSError as exc:
        raise TestError('connector.log를 읽을 수 없습니다.', 'LOG_UNAVAILABLE', 503) from exc
    decoded = raw.decode('utf-8', errors='replace')
    lines = decoded.splitlines()
    line_truncated = len(lines) > max_lines
    if line_truncated:
        lines = lines[-max_lines:]
    text = redact('\n'.join(lines))
    text, redacted_truncated = _tail_utf8_lines(text, max_bytes)
    final_lines = text.splitlines() if text else []
    if len(final_lines) > max_lines:
        final_lines = final_lines[-max_lines:]
        text = '\n'.join(final_lines)
        line_truncated = True
    return {
        'path': 'logs/connector.log',
        'exists': True,
        'text': text,
        'truncated': bool(byte_truncated or line_truncated or redacted_truncated),
        'total_bytes': total_bytes,
        'returned_bytes': len(text.encode('utf-8')),
        'line_count': len(final_lines),
        'max_bytes': max_bytes,
        'max_lines': max_lines,
        'updated_at': updated_at,
    }
