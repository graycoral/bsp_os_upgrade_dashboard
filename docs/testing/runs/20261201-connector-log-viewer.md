# 보드 커넥터 UI 실시간 `logs/connector.log` 조회 및 Host 3초 상태 조회 실패·회복 기록

실행 ID `20261201-connector-log-viewer`. 대상 범위: `RQ-63` / `RQ-77`, `T-329`, `REG-0159` (기존 `T-258` / `T-291` 회귀 포함). 로컬 구현·모의/루프백 검증 기록이며, 실제 Windows·SSH·장비 인수는 `NOT_RUN`이다.

## 구현 요약

1. **Host 3초 상태 조회 연속 실패·회복 기록 (`backend/gui_test/connector/supervisor.py`)**
   - `Manager._poll_status_once()`에서 3초 상태 조회(`probe()`) 실패 시 동일 오류 문자열 반복 여부와 관계없이 매 회차 `logs/connector.log`에 기록한다.
     - 1회차: `ERROR STATUS_UNAVAILABLE count=1 at=<YYYY-MM-DD HH:MM:SS> <redacted_reason>`
     - 2회차 이상 연속 실패: `ERROR STATUS_UNAVAILABLE count=<N> first=<최초실패시각> at=<현재시각> <redacted_reason>`
   - 연속 실패 후 `result.get('fresh') is True and not result.get('stale')`인 정상 조회에만 `INFO STATUS_RECOVERED count=<N> first=<최초실패시각> at=<회복시각> state=<state>`를 기록하고 실패 카운터를 초기화한다.
   - `fresh`가 없는 `DISCONNECTED`/`STOPPED` 응답은 회복으로 기록하지 않고 카운터만 조용히 초기화하며, `fresh=False` 중간 상태(`CONNECTING` 등)에서도 회복을 기록하지 않는다. 미사용 실패 상태 변수는 제거했다.
2. **Host 장애 중에도 동작하는 Manager 로컬 로그 조회 (`backend/gui_test/connector/logs.py`, `supervisor.py`, `web_actions.py`, `web.py`, `preview.py`)**
   - `read_connector_log(home, max_bytes=65536, max_lines=1000)`이 Host를 거치지 않고 열린 파일 핸들의 `os.fstat`로 `home/logs/connector.log`를 직접 읽어 파일 기록과 일치시킨다.
   - 64 KiB 경계 이전 바이트가 `\n`이면 온전한 첫 줄을 보존하고, 줄 중간에 걸린 경우 줄 끝(`\n`)까지 제거(줄바꿈이 없으면 빈 문자열)해 긴 단일 줄의 비밀값 뒷부분 노출을 차단한다.
   - 심볼릭 링크 거부(`LOG_UNAVAILABLE`, 409), 이중 마스킹(`redact`), 최대 64 KiB / 1,000줄 tail 제한을 적용한다.
   - Manager IPC `GET /connector-log` (Bearer 인증) 및 웹 UI `GET /ui/<instance>/api/connector-log` (세션 쿠키 인증) 라우트를 추가했다.
3. **웹 UI · Qt UI 가시 탭 전용 비차단 실시간 `커넥터 로그` 탭 (`packages/gui-test-ui/src/connector_web/view.mjs`, `backend/gui_test/connector/web_assets/host.mjs`, `backend/gui_test/connector/gui.py`)**
   - 기존 탭(`보드 콘솔`, `TC 로그`/`TC 실행`, `연결`, `공통 오류`/`플러그인 오류`) 뒤에 `커넥터 로그` 탭을 추가했다.
   - 웹은 `poll()`(상태 조회)과 `pollConnectorLog()`(로그 조회)를 별도 독립 타이머로 분리해 `overview` 화면의 `커넥터 로그` 탭을 보는 동안만 조회하고, Qt도 첫 탭에서 로그 패널이 열리고 인덱스 4(`커넥터 로그`)가 선택된 동안만 `status`와 독립적으로 조회한다.
   - 기존 검색, `오류만` 필터, 복사, 마스킹, 1,000줄·64 KiB 제한, 자동 스크롤/선택 유지, COM 및 신호등 동작을 그대로 보존했다.

## 시험 결과

### 1. Codex 리뷰 재현 스크립트 (`check_tail.py`) — **PASS (2 checks passed)**

- `.local-reports/20261201-host-live-review/check_tail.py` 실행 결과: `2 checks passed`
  - 70,000자 단일 `password=...` 줄 tail 읽기 시 비밀값 뒷부분 미노출 확인
  - 16바이트 정확히 줄바꿈 경계(`previous\n1234567\n1234567\n`)에서 온전한 첫 줄 보존 확인

### 2. Python 단위·통합·회귀 시험 — **PASS (163 PASS, 1 SKIP)**

- 실행 명령:
  ```sh
  .venv/bin/python -m pytest \
    backend/gui_test/tests/test_connector_log_view.py \
    backend/gui_test/tests/test_connector_web.py \
    backend/gui_test/tests/test_board_connector.py \
    backend/gui_test/tests/test_connector_freshness.py \
    backend/gui_test/tests/test_direct_board_console.py \
    backend/gui_test/tests/test_automatic_serial.py \
    backend/gui_test/tests/test_serial_multiplexer.py \
    backend/gui_test/tests/test_auto_serial_proxy.py \
    tests/test_connector_host_startup.py \
    tests/test_direct_connector_unit2.py -q
  ```
- 신규 검증 항목 (`backend/gui_test/tests/test_connector_log_view.py`, 7 PASS):
  - `test_status_poll_logs_consecutive_failures_and_recovery_matching_file`
  - `test_connector_log_available_during_host_outage_without_contacting_host`
  - `test_connector_log_redaction_size_and_line_bounds_and_symlink_rejection`
  - `test_qt_connector_log_tab_search_filter_copy_and_com_preserved`
  - `test_connector_log_tail_boundary_preserves_full_line_and_hides_partial_secret`
  - `test_status_poll_does_not_log_recovery_for_non_fresh_or_disconnected`
  - `test_qt_connector_log_polls_only_when_tab_visible_and_non_blocking`

### 3. Chromium 브라우저 시험 · 38 PASS

`scripts/test_connector_browser.py`로 기존 화면과 새 로그 탭을 검증했다. 로그 탭을 열기 전에는 파일 조회 요청이 0건이었고, 탭을 열면 Host 상태 조회 실패 중에도 로그가 갱신됐다. 다른 탭으로 이동하면 파일 조회가 멈췄다.

별도 루프백 시험에서는 실제 Manager의 Host 조회에만 3초 간격으로 연결 거부를 두 번 주입했다. 같은 Chromium 탭에 `STATUS_UNAVAILABLE count=1`, `count=2`, `STATUS_RECOVERED count=2`가 순서대로 표시됐다. 오류 필터로 실패만 남기고 검색으로 회복 줄을 찾았다. 수정 전에는 같은 오류 두 번 중 첫 줄만 파일에 남고 회복 기록도 없었다.

로컬 실행 원본은 `.local-reports/20261201-host-live-review/`의 `baseline-repeat.log`, `python.log`, `browser-final.log`, `live-browser-final.log`에 있다.

### 4. 실제 Windows · SSH · 장비 인수 — **NOT_RUN**

- 실제 Windows Host/Manager, `WinError 10054` 현장 재현, 실장비 COM/신호 검증은 별도 Windows 현장 인수 범위다.
