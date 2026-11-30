# 웹 커넥터 Host 신호등과 만료 안내

RQ-63 · T-258 · REG-0153. 수정 전 기준 `b44aab5d780a95613f3f6a94981f99ce70b84b1b`. 실행 ID `20261130-host-status-recovery`. 구현·시험 커밋 `212c13ff3d7ebc9a06cd5597eb29eef0ef739f7c`.

회사 Windows에서 Host가 초록과 노랑을 오가며 보드가 정상으로 돌아온 뒤에도 만료 문구가 남는다는 보고를 받았다. 로컬 Chromium과 모의 커넥터에서 브라우저 시간을 제어해 보드 상태의 유효 시간 15초를 넘기고 조회를 재개했다.

- 상태 만료 뒤 Host와 제어는 정상으로 돌아왔지만 화면에는 이전 경고가 남았다.
- 조회 실패 뒤 `fresh=false`, `stale=false`, `stages.local=READY`가 전달되면 화면이 이전 준비 상태로 Host를 초록으로 그렸다. Manager가 이전 단계 값을 보존하고, 웹 API는 전체 상태가 CONNECTED일 때만 최상위 stale 플래그를 설정하는 경로에서 발생한다.
- 회사 PC가 상태를 제때 받지 못한 원인과 실제 Windows·SSH·장비 동작은 현장 확인 대상이다.

## 웹 화면 시험

수정 전 Chromium 사례 3개에서 만료 경고 잔류, 실패 직후 Host 초록 표시, 조회 오류 안내 잔류를 각각 재현했다. 수정 후 같은 사례를 포함해 `scripts/test_connector_browser.py`가 실행한 웹 커넥터 시험 33개가 통과했다. 최신 응답을 받기 전에는 보드 조작이 차단됐고, 복구된 뒤에는 사용자의 연결 점검 결과 메시지를 유지했다.

`backend/gui_test/tests/test_connector_web.py`는 테스트용 루프백을 허용해 39 PASS였다. 첫 실행은 샌드박스 포트 제한으로 1 FAIL, 38 PASS였다. 로컬 실행 로그는 `.local-reports/20261130-board-status-notice/`와 `.local-reports/host-freshness-review.4R5zWU/`에 보관했다.

## 자동 연결 시작 실패

현지에서 추가로 보고한 `HOST_START_TIMEOUT`은 Manager가 새 Windows Host의 시작 준비를 확인하는 단계에서 반환하는 오류다. 당시 출력 끝의 500은 이 Manager 오류에 부여된 상태 코드다. 시작 기록 검증, 그 포트의 identity, 실행 잠금 중 어느 단계에서 막혔는지는 당시 단일 오류 문구만으로 판별할 수 없다.

T-291 · RQ-77 · REG-0155. 사용자 회신에 따르면 시작 로그에 `Application startup complete`가 있었다. 로그는 여러 시작 시도의 출력을 합치므로 회사 PC에서 해당 실행의 PID·시각과 대조하는 절차가 남아 있다. 수정 전 시작 모의 시험 11건이 실패했다. 수정 후에는 같은 프로세스가 살아 있는 동안 최초 PID 생성 시각 조회를 재시도하며 READY 기록 전에 생성 시각을 다시 확인한다. 진단 메시지에는 마지막 미충족 단계, PID, 요청 포트와 검증된 실제 포트, Host 로그 경로가 나온다. 준비 대기 횟수와 15초 보드 상태 만료 기준은 그대로다. 관련 원본 로그는 `.local-reports/20261130-host-startup-diagnostics/`에 보관했다.

최종 작업 트리에서 `tests/test_connector_host_startup.py`, `tests/test_runner_ports.py`, `tests/test_direct_connector_unit2.py`, `backend/gui_test/tests/test_connector_server_port.py`, `backend/gui_test/tests/test_connector_web.py`를 함께 실행해 134 PASS, 1 SKIP를 확인했다. 같은 트리에서 만료→복구, 과거 READY 거부, HTTP 오류 후 복구의 Chromium 세 사례도 모두 통과했다.
