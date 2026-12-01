# 보드 콘솔 직접 연결과 선택형 포트 공유

RQ-63/66 · T-328 · REG-0158. 기준 `797a43a`, 실행 ID `20261201-console-mode`. 로컬 작업 트리에서 검증했다.

## 동작과 재현

이전 관리 설정은 공유 모드를 강제했다. 이미 연결된 COM이 사라진 뒤 같은 번호로 돌아오는 이전 시험에서는 Host HTTP는 정상으로 응답했지만 보드가 SERIAL_DISCONNECTED에 머물렀다. 변경 전 신규 시험에서도 새 프로필이 proxy로 저장되고 console 값이 거부되어 2건 실패했다.

새 관리 프로필은 console로 저장한다. Windows Host의 콘솔 관찰자가 설정된 물리 COM을 단독으로 열어 UART 출력을 수신한다. 직접 연결에서는 보드별 RPC 및 PuTTY 리스너를 생성하지 않는다. 장치가 사라지면 해당 관찰 세대의 오류를 기록하고 닫는다. 대기 후 원래 COM을 다시 열어 새 세대의 수신을 시작한다. Host의 TCP 상태 조회는 별도 경로다. 저장된 proxy 및 기존 native 관리 마이그레이션은 이전 공유 동작을 유지한다. 모드는 프로필 JSON에 저장하며 DB 이전은 없다.

## 결과

| 검증 | 관찰한 결과 |
|---|---|
| 최초 점유와 전원 재인가 | 모의 COM의 열기 거부 후 수신 시작, 분리·반환 뒤 같은 Host에서 두 번째 부팅 문자열 수신, 두 세대 모두 UART 송신 0건 |
| OS 가상 UART | macOS 가상 터미널에서 첫 부팅 줄 수신, 장치 제거와 연결 끊김 감지, 같은 경로에 교체한 새 터미널의 두 번째 부팅 줄 수신 |
| 제어와 설정 | 직접 콘솔에서 수동 제어와 시리얼 Run 거부, 진행 작업 미생성, 모의 ADB 전용 TC 완료. 실행 중 모드 전환 거부 및 설정 유지. 중지 후 설정 저장·재기동 시 console/proxy 유지 |
| 화면 | 웹에서 모드를 양방향으로 변경하고 다시 읽은 뒤 보드 콘솔 출력과 PuTTY 버튼 상태 확인. Qt 저장·표시, 대시보드 설정 요청, 기존의 숨겨진 RX·비활성 보드 정보 보존 |
| 브라우저·빌드 | 커넥터 Chromium 37 PASS, 대시보드 장비 설정 Chromium 17 PASS, 대시보드 TypeScript/Vite 빌드 PASS |

Python 관련 회귀는 399 PASS, Windows 전용 4 SKIP였다. 단절 오류 기록과 모의 장치 격리를 마지막으로 보완한 뒤 직접 콘솔·설정·ADB 핵심 사례 4건을 다시 실행해 모두 통과했다.

첫 브라우저 실행에서는 기존 PuTTY 안내 문구와 설정 셀렉터의 정확한 레이블 일치 검사에서 각 1건 실패했다. 안내 문구를 복원하고 셀렉터 검사를 접근성 역할과 이름 기준으로 변경한 후 두 브라우저 모음 전체를 재실행했다. 로컬 원본은 `.local-reports/20261201-console-mode/`에 있다. `before.log`, `verified.log`, `reopen.log`, `browser-final.log`, `mirror-final.log`, `build.log`를 참조한다.

주요 사례는 다음 명령으로 재실행한다.

```bash
.venv/bin/python -m pytest -q backend/gui_test/tests/test_direct_board_console.py
.venv/bin/python -m pytest -q tests/test_connector_run_replay.py -k direct_console_rejects
.venv/bin/python scripts/test_connector_browser.py
```

## 회사 Windows·실보드 · NOT_RUN

유휴 보드에서 연결 종료 후 환경설정의 시리얼 연결 방식을 직접 연결로 저장한다. 연결 시작 후 보드 콘솔에서 부팅 출력을 확인한다. 보드를 껐다 켜 같은 COM이 다시 열거되는지, 첫 실행의 Host를 유지한 채 새 부팅 출력이 수신되는지 확인한다. 가상 포트 공유로 전환한 뒤에는 PuTTY 및 회사 시리얼 TC의 입출력을 별도로 확인한다.
