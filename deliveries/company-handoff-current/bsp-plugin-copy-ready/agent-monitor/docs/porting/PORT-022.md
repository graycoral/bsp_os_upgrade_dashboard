# PORT-022 · 퓨징 입력 확인, 비상 종료와 커넥터 조회 복구

원본 변경 범위는 PORT-021 포함 기준 `a07120750f5450f67ff25e4855076261544dce22`에서 구현 `9f889c770fc8dd101fc972a2443aba5e2fd85c83`까지다. Linux 참조 CLI와 Windows 커넥터를 같은 소스로 갱신한다. 구형 Windows Host 또는 이미 복사해 둔 비상 종료 스크립트에는 새 퓨징 보호가 없으므로 Windows 담당자가 두 버전을 함께 확인한다.

| 회사 적용 위치 | 변경 내용 |
|---|---|
| 패키지 루트 `plugin.py`, 내부 `agent-monitor/apps/agent-monitor/`, `agent-monitor/backend/gui_test/standalone/`, `agent-monitor/contracts/` | CLI 계약 2026-11-29.4. 개인 모드 퓨징 미리보기가 실제 보드·소스·설치물·프로파일을 확인하고 입력 버전을 반환한다. 여러 창에서 실행할 때 회사 화면이 받은 버전을 같은 프로젝트의 실행에 전달한다. 공유 모드는 PORT-021의 작업별 승인을 계속 사용한다. |
| Windows 커넥터 소스의 `backend/gui_test/connector/{emergency,ssh_tunnel,console}.py`, `backend/gui_test/execution/flashing.py` | Windows 쓰기 잠금·실행 이력 검사, 종료 불명 프로세스의 쓰기 보호, SSH 응답 경계, Host 오류 재조회. |
| 독립 복구 도구 `deliveries/connector-recovery/stop-board-connector.py` | 운영자가 별도 보관한 단일 파일도 교체한다. 임의의 비상 종료 자동화를 일반 취소와 연결하지 않는다. |
| Linux `backend/gui_test/connector/{registry,api}.py`, `apps/agent-monitor/recovery.py` | 오류 스트림의 SQLite 세대와 이력 초기화 절차. 플러그인 조회자는 반환된 epoch와 cursor를 함께 보관한다. |

후속 이식은 기준 `dff049d`에서 수정 `ef7560e60d13dea6574318ec082ce8385c1f82b9`까지다. 개인 직결의 `backend/gui_test/standalone/direct_connector_client.py`와 Monitor HTTP 참조 구현의 `backend/gui_test/standalone/plugin_runtime.py`, 두 계약 JSON을 대조한다. [T-326 실행 기록](../testing/runs/20261129-preview-followup.md)

## Windows 강제 종료 후속 수정

기준 `64552b0a8967c2e392c0bec7d3e6d52018bd400d`, 구현·시험 `aa8f8626b1aa3c2bd38e02c5b895bf0946c23f0d`. Windows 설치의 `backend/gui_test/connector/emergency.py`와 별도 보관한 `deliveries/connector-recovery/stop-board-connector.py`를 같은 전달본에서 갱신한다. 단독 파일은 Python 3.11 이상에서 동작한다. 커넥터 시작 계정·프로필 경로·SSH 설정을 유지한다. 이 수정에는 DB 이전이 없다.

회사 Windows에서 임시 유휴 프로필로 두 경로를 각각 실행한다. 기존 수동 SSH가 살아 있고 확인된 커넥터 프로세스만 종료되는지 확인한다. PID가 재사용됐거나 소유자가 불명인 잠금이 남으면 결과의 PID·잠금명을 확인한다. 롤백 시 직전 전달 커밋 `64552b0`의 커넥터와 단일 파일을 함께 복원한다. [재현·검증 기록](../testing/runs/20261130-ssh-stop-parity.md)

## 웹 커넥터 Host 상태와 시작 진단

직전 전달 커밋은 `b44aab5d780a95613f3f6a94981f99ce70b84b1b`, Host 수정·시험은 `212c13ff3d7ebc9a06cd5597eb29eef0ef739f7c`다. 같은 전달본에 앞선 `1f233c3`의 개인 플러그인 퓨징 정보 표시도 포함한다. Windows 커넥터 폴더의 `backend/gui_test/connector/supervisor.py`와 `packages/gui-test-ui/src/connector_web/view.mjs`에서 상태 복구와 시작 진단을 확인할 수 있다. 유휴 시간에 기존 Manager를 종료하고 새 폴더에서 같은 프로필로 시작한다. 이번 변경에 DB 이전은 없다.

현지에서는 상태 수신 지연 후 최신 보드 상태가 들어왔을 때 Host 표시가 초록으로 돌아가고 만료 안내가 사라지는지 확인한다. 자동 연결 준비 실패 시 표시한 단계와 PID·포트를 같은 시도의 Host 로그와 대조한다. 롤백은 직전 전달 커밋의 전체 폴더로 전환한다. [Host 회귀 시험](../testing/runs/20261130-host-status-recovery.md) · [퓨징 정보 표시 시험](../testing/runs/20261130-plugin-flash-source.md)

## Windows 상태 조회 중 10054와 플러그인 보고 대기

기준 전달 커밋은 `52bb085`다. Windows 복사본의 `backend/gui_test/connector/supervisor.py`와 `packages/gui-test-ui/src/connector_web/view.mjs`를 함께 갱신한다. 기존 설치 폴더를 보관하고 장비가 유휴일 때 같은 프로필로 새 Manager를 시작한다. DB 이전은 없다. 회사에서는 반복 단절 시 실패한 로컬 GET 경로를 확인하고, 일반 플러그인 연결 보고가 Windows 화면에 반영되는지 대조한다. [재현 및 시험](../testing/runs/20261130-host-status-recovery.md#연결-초기화와-플러그인-보고-대기)

## 적용과 데이터 복원

유휴 상태에서 기존 설치 폴더, 프로필과 runtime을 보관한다. 기존 전달본은 [회사 전달 안내](https://github.com/graycoral/bsp_os_upgrade_dashboard/blob/main/deliveries/company-handoff-current/00_START_HERE.md)에서 확인한다. 이 문서는 원본 변경의 이식 안내이며 회사 설치 커밋과 현지 경로는 회사 APPLIED.md에 기록한다.

- 기존 오류 DB를 열면 `connector-registry.db`에 단일 행 `error_stream` 테이블을 추가한다. 이전 이벤트와 seq를 유지한다. 이력 초기화는 새 epoch를 발급한다. 정수 커서만 전송하는 구버전은 숫자가 역전된 경우 복구한다. 같은 DB 백업에서 복원한 뒤 번호가 다시 진행한 경우 운영자는 보관했던 커서를 초기화하고 event_id로 중복을 제거한다.
- 개인 모드의 Linux runtime은 `flash-preview.json`과 같은 이름의 `.lock`을 공유한다. 호출 폴더나 프로젝트가 달라져도 실행은 같은 기록과 대조한다. TC 루트의 절대 경로도 입력에 포함된다. 접수 전 서로 다른 미리보기가 겹치면 최신 화면의 `--preview-revision`을 지정한다. 정상 접수 후 다음 빌드는 단일 미리보기로 실행할 수 있다. 응답을 확인하지 못한 경우 미리보기를 소비하지 않는다.
- 전환은 개인 런타임을 사용하는 CLI를 함께 갱신한 뒤 진행한다. 이전 `flash-preview-*.json`만 남아 있으면 새 버전으로 다시 미리 보고 그 버전을 첫 실행에 전달한다. 이후 새 기록을 사용하며 이전 파일은 롤백용으로 보존한다. DB 스키마 추가 변경은 없다.
- Monitor HTTP 참조 클라이언트에서 같은 프로젝트의 창들이 서로 다른 설치 파일 또는 TC 패턴을 미리 봤다면 최신 선택의 설치 파일과 순서가 같은 TC 패턴을 모두 전달한다. 충돌한 선택의 접수 후에는 새 미리보기가 필요하다. 한 번만 미리 본 경우 패턴을 생략하면 그 선택을 사용한다.
- 퓨징 승인과 응답 유실 복구에는 [같은 파일의 prepare/send](PORT-018.md)를 사용한다. TC 단독 실행은 미리보기 버전을 요구하지 않는다.
- Windows runtime의 `flash-write.lock`은 OS 잠금이다. 설치 프로세스의 종료를 감독하는 동안에도 잡고 있으며 파일의 존재 자체가 진행 중이라는 뜻은 아니다. 보호 차단 시 현재 Run과 시도의 종료 상태를 확인한다.
- 롤백은 장비 유휴를 확인한 뒤 직전 패키지와 전환 전 DB·프로필을 함께 복원한다. 전환 후 실행 이력과 미확인 Run은 별도로 보존한다. 이전 복구 도구는 쓰기 중 중단을 차단하지 않으므로 버전을 구분한다.

## 검증

[원본 회귀 기록](../testing/runs/20261129-plugin-input-guards.md)과 [회사 인수 항목](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md)을 따른다. 실제 회사 계정·Windows 프로세스·장비 퓨징 인수 결과는 현지에서 기록한다.
