# PORT-022 회사 전달본

Linux 플러그인과 Windows 커넥터의 고정 소스는 `7023e1860b0ce4bbad9fd6a4b4e7601c7da79ee9`, CLI 계약은 `2026-11-29.4`다. Windows 강제 종료 명령과 단독 복구 도구가 SSH 터널 상태 파일이 없을 때도 프로필 소유 기록과 실행 중인 프로세스를 확인한다. [변경 검증](bsp-plugin-copy-ready/agent-monitor/docs/testing/runs/20261130-ssh-stop-parity.md)

## 복사 및 전환

| 대상 | 복사 원본 | 회사 적용 위치 |
|---|---|---|
| Linux 플러그인 | [bsp-plugin-copy-ready 폴더 전체](bsp-plugin-copy-ready/README.md) | 회사 플러그인 저장소 또는 설치 경로의 새 버전 디렉터리. 루트에 `plugin.py`, `PLUGIN_PACKAGE.json`, `agent-monitor/`를 함께 둔다. |
| Windows 커넥터 | 패키지 안의 [agent-monitor 폴더 전체](bsp-plugin-copy-ready/agent-monitor/README.md) | Windows PC의 새 커넥터 설치 폴더. 기존 설치와 같은 프로필·runtime을 사용하는지 확인하고 유휴 상태에서 새 폴더의 `board-connector.cmd`로 시작한다. |
| 독립 복구 도구 | [stop-board-connector.py](bsp-plugin-copy-ready/agent-monitor/deliveries/connector-recovery/stop-board-connector.py) | Windows 담당자가 별도로 보관한 기존 스크립트를 함께 갱신한다. 일반 취소·타임아웃 처리는 기존 취소 API를 사용한다. |

1. 장비가 유휴 상태일 때 기존 설치, 프로필과 DB를 백업한다. 기존 회사별 시작 훅·계정·SSH 설정은 현지 위치에서 유지한다.
2. Linux에서 복사 전후 각각 패키지 루트에서 `python3 -IB plugin.py verify . --pristine`을 실행한다. 패키지 manifest와 Windows 폴더의 `AGENT_MONITOR_SOURCE.json` 해시를 아래 표와 대조한 뒤 두 설치를 함께 전환한다.
3. 이전 개인 런타임에 프로젝트별 미리보기 파일이 있으면 다시 미리 보고 첫 실행에 최신 `--preview-revision`을 전달한다. 기존 오류 조회 커서는 응답의 `cursor`와 `epoch`를 함께 저장한다. 공유 환경은 PORT-021 작업 ID와 승인 절차를 유지한다. [적용 및 롤백 절차](bsp-plugin-copy-ready/agent-monitor/docs/porting/PORT-022.md)

## 전달 전 검증

커넥터와 전달 관련 6개 시험 파일에서 198 PASS, 37 SKIP를 확인했다. 고정 소스의 Git 파일 565개와 직전 공식본의 UI 산출물 6개를 대조했다. 복사한 패키지에서 강제 종료 회귀를 다시 실행한 결과는 82 PASS, 1 SKIP였다. 최종 폴더의 `verify --pristine`과 직전 공식본 대비 `verify-evidence`를 통과했다.

## 회사 인수와 회신

회사 담당자는 설치 커밋·릴리스 ID, Linux/Windows 실제 적용 경로, 시험별 PASS/FAIL/NOT_RUN과 근거를 회사 `APPLIED.md`에 기록한다. 아래 항목은 현장 인수 전이다.

- Windows에서는 장비가 유휴일 때 시작한 계정과 같은 프로필로 두 종료 경로를 각각 시험한다. 식별된 Python·SSH의 종료, 수동 SSH 보존, 잠금 해제 후 `runtime/force-stop.json`의 `FORCE_STOPPED`를 확인한다.
- 회사 플러그인에서 서로 다른 입력을 미리 본 두 창, 그리고 A→B→C 연속 빌드에서 미리 본 입력과 접수 결과를 대조한다. HTTP 플러그인은 충돌한 선택의 설치 파일과 TC 패턴을 명시한다.
- 회사 SSH 계정에서 배너가 있는 identity·설정 조회와 포트 전달을 확인한다. Windows에서는 COM·PuTTY 점유 상태와 실제 프로세스 보호를 현지 절차에 따라 확인한다.
- 담당자 승인 아래 대표 이미지로 사내 BAT의 비대화형 종료와 보드 선택, 부팅 후 UART→ADB, 필수 TC 결과를 확인한다. [회사 플러그인 인수 항목](bsp-plugin-copy-ready/agent-monitor/docs/agents/BSP_UPGRADE_PLUGIN_REQUEST.md)

## 전달본 확인값

| 항목 | SHA-256 또는 릴리스 ID |
|---|---|
| 릴리스 ID | `761e7cd0b4442c3972575266af9ced62fe37fb11dd6443992eb967be1c1b4861` |
| PLUGIN_PACKAGE.json | `e71c7f7729120243d5c5676201fa6bdd36764db81b06b9dac1814e3a2134f759` |
| AGENT_MONITOR_SOURCE.json | `6e93ac079acc9e7911ae3a94072207688c1eee7a0fa52b7e8af1cf73d4f568e2` |
| RELEASE_EVIDENCE.json | `5c524feb4ac491b06e2d94443aa93b756d090cc43d91e637a447c009c55748ad` |
| 독립 복구 도구 | `bbc3bcbac1760b9810323698f5ea75a42ae74b9831aac4f25b78de56fb7ba02c` |

직전 공식본 `77fb95c` 대비 [변경된 12개 경로와 전후 해시](MANIFEST_DELTA.tsv), [동작 변경](BEHAVIOR_CHANGES.json), [릴리스 증거](RELEASE_EVIDENCE.json)를 제공한다. 현지 배포 전 [패키지 검증 기록](../../docs/testing/runs/20261130-ssh-stop-parity.md)을 확인한다.

복구 시 유휴 상태에서 직전 패키지와 전환 전 DB·프로필을 함께 복원하고, 전환 후 이력은 따로 보존한다. 이전 파일은 [직전 전달본이 보존된 커밋](https://github.com/graycoral/bsp_os_upgrade_dashboard/tree/64552b0a8967c2e392c0bec7d3e6d52018bd400d/deliveries/company-handoff-current)에서 받을 수 있다. 로컬에서 복구하려면 `git worktree add --detach ../bsp-connector-rollback 64552b0a8967c2e392c0bec7d3e6d52018bd400d`을 실행하고 새 작업 폴더의 `deliveries/company-handoff-current/`를 사용한다.
