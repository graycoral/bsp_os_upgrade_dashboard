# 외부 프로그램이 점유한 COM 반환 후 보드 상태 갱신

RQ-63/66 · T-327 · REG-0157. 기준 `6fc819e`, 수정본은 로컬 작업 트리다.

## 재현

점유 중인 COM도 Windows의 포트 목록에는 나타날 수 있다. 이 조건을 재현하기 위해 COM7을 계속 열거하고, 외부 소유자가 반환할 때까지 포트 열기에 권한 오류를 주었다. Host를 한 번 시작한 후 `/v1/inventory`로 상태를 관찰했다. 기준 코드에서는 점유 중 보드가 `ERROR`였고 점유 해제 후에도 `CONNECTED`로 전환되지 않아 신규 API TC가 실패했다. 멀티플렉서는 최초 열기 전에 시작 플래그를 설정했고 실패 후 다시 열기를 시도하는 경로가 없었다.

## 수정 및 검증

보드별로 최초 COM 열기가 운영체제 오류로 실패하면 1초 뒤 재시도한다. 포트와 로컬 리스너가 준비되면 콘솔 구독과 기존 상태 조회 경로가 보드와 화면을 갱신한다. 이미 통신 중이던 포트가 분리되면 기존 실행 오류 처리를 따른다. DB 및 API 형식 변경은 없다.

| 시험 | 관찰 결과 |
|---|---|
| Host API와 모의 COM | 점유 중 포트 감지, 보드 오류, PuTTY 포트 미발급, 수동 제어 HTTP 409. 반환 후 동일 Host에서 단 한 번 열기 성공, 보드 CONNECTED, 콘솔 READY, 수동 제어 HTTP 200, 수신 문자열 확인. 복구 중 송신 0바이트. |
| 별도 프로세스와 macOS 가상 시리얼 | 자식 프로세스가 pySerial로 가상 터미널을 배타적으로 점유하자 커넥터 열기가 실패했다. 자식이 포트를 닫은 뒤 같은 멀티플렉서가 READY로 돌아왔고 새로 보낸 바이트를 읽었다. |
| 점유 중 종료 | 반복해서 거부되는 동안 커넥터를 닫으면 재시도 스레드가 종료됐다. |
| Chromium 및 모의 상태 응답 | 같은 화면에서 다음 정기 조회로 보드 ERROR → CONNECTED 및 PuTTY 비활성 → 활성 전환을 확인했다. 기존 Host 만료와 조회 실패 후 복구도 통과했다. |

수정 전 API 사례 1 FAIL. 수정 후 Python 회귀 135 PASS, Windows 백엔드 전용 1 SKIP. Chromium 3 PASS. 첫 샌드박스 재시험은 로컬 리스너 생성 권한이 없어 실패했으며, 루프백을 허용한 뒤 재실행했다. 원본 로그는 로컬 `.local-reports/20261201-serial-release/`의 `before.log`, `after-sandbox.log`, `web-sandbox.log`, `regression.log`, `web.log`에 보존한다.

```bash
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -rs \
  backend/gui_test/tests/test_serial_multiplexer.py backend/gui_test/tests/test_automatic_serial.py \
  backend/gui_test/tests/test_auto_serial_proxy.py backend/gui_test/tests/test_board_connector.py \
  backend/gui_test/tests/test_putty_control.py backend/gui_test/tests/test_connector_web.py
.venv/bin/python scripts/test_connector_browser.py -g 'board indicator and PuTTY|board status watchdog|cached Host READY'
```

## 회사 Windows 실물 확인 · NOT_RUN

1. 유휴 보드의 COM을 별도 시리얼 터미널에서 연 상태로 수정된 커넥터를 시작한다.
2. 해당 보드가 오류로 표시되고 커넥터의 PuTTY 버튼이 비활성인지 확인한다.
3. 외부 터미널에서 COM을 닫고 커넥터 화면을 그대로 둔다. 보드가 연결됨으로 바뀌고 PuTTY 버튼이 활성화되는지 확인한다.
4. 보드가 다음 콘솔 출력을 보낼 때 수신되는지 확인하고, 점유 해제 시각과 보드 표시 변경 시각을 기록한다.
