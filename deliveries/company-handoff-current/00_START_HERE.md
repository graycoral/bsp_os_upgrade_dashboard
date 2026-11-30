# PORT-022 회사 전달본

Linux 플러그인과 Windows 커넥터의 고정 소스는 `c24b49d3ec0f71192579fb75c43909e8730e7ac8`, CLI 계약은 `2026-11-29.4`다. Windows 커넥터는 로컬 상태 조회 중 TCP 연결이 초기화되면 새 연결에서 같은 Host인지 확인하고 한 번 재시도한다. 연속 초기화 시 실패한 GET 경로를 표시한다. 개인 직결 화면에서 연결 보고가 아직 없는 경우와 수신한 보고가 현재 연결과 일치하지 않는 경우를 구분한다. [Host 검증 기록](bsp-plugin-copy-ready/agent-monitor/docs/testing/runs/20261130-host-status-recovery.md) · [퓨징 설정 표시 검증 기록](bsp-plugin-copy-ready/agent-monitor/docs/testing/runs/20261130-plugin-flash-source.md)

## 복사 및 전환

| 대상 | 복사 원본 | 회사 적용 위치 |
|---|---|---|
| Linux 플러그인 | [bsp-plugin-copy-ready 폴더 전체](bsp-plugin-copy-ready/README.md) | 회사 플러그인 저장소 또는 설치 경로의 새 버전 디렉터리. 루트에 `plugin.py`, `PLUGIN_PACKAGE.json`, `agent-monitor/`를 함께 둔다. |
| Windows 커넥터 | 패키지 안의 [agent-monitor 폴더 전체](bsp-plugin-copy-ready/agent-monitor/README.md) | Windows PC의 새 커넥터 설치 폴더. 기존 설치와 같은 프로필·runtime을 사용하는지 확인하고 장비가 유휴 상태일 때 기존 Manager를 종료한 뒤 새 폴더의 `board-connector.cmd`로 시작한다. |
| 독립 복구 도구 | [stop-board-connector.py](bsp-plugin-copy-ready/agent-monitor/deliveries/connector-recovery/stop-board-connector.py) | Windows 담당자가 별도로 보관한 기존 스크립트를 함께 갱신한다. 일반 취소·타임아웃 처리는 기존 취소 API를 사용한다. |

1. 장비가 유휴 상태일 때 기존 설치, 프로필과 DB를 백업한다. 기존 회사별 시작 훅·계정·SSH 설정은 현지 위치에서 유지한다.
2. Linux에서 복사 전후 각각 패키지 루트에서 `python3 -IB plugin.py verify . --pristine`을 실행한다. 패키지 manifest와 Windows 폴더의 `AGENT_MONITOR_SOURCE.json` 해시를 아래 표와 대조한 뒤 두 설치를 함께 전환한다.
3. 이전 개인 런타임에 프로젝트별 미리보기 파일이 있으면 다시 미리 보고 첫 실행에 최신 `--preview-revision`을 전달한다. 기존 오류 조회 커서는 응답의 `cursor`와 `epoch`를 함께 저장한다. 공유 환경은 PORT-021 작업 ID와 승인 절차를 유지한다. [적용 및 롤백 절차](bsp-plugin-copy-ready/agent-monitor/docs/porting/PORT-022.md)

## 전달 전 검증

로컬 Host 및 관련 Python 회귀 201개가 통과했고 Windows 전용 1개는 건너뛰었다. TCP 소켓을 한 번 초기화했을 때 조회 복구를 확인했고, 연속 초기화 시 오류에서 실패한 GET 경로를 확인했다. 회사 전달 폴더 복사본에서 Agent Monitor 없이 플러그인 보고를 받는 경우를 포함한 시험 45개가 통과했고, 고정 소스에서 Chromium 시험 35개가 통과했다. 고정 소스의 Git 파일 570개와 새로 빌드한 UI 파일 6개를 manifest와 대조했다. 패키지의 `verify --pristine`과 직전 공식본 대비 `verify-evidence`가 통과했다.

## 회사 인수와 회신

회사 담당자는 설치 커밋·릴리스 ID, Linux/Windows 실제 적용 경로, 시험별 PASS/FAIL/NOT_RUN과 근거를 회사 `APPLIED.md`에 기록한다. 아래 항목은 현장 인수 전이다.

- Windows에서 보드 상태 수신이 끊겼다가 다시 들어오면 Host 표시가 실제 준비 상태로 돌아오고 만료 안내가 사라지는지 확인한다. 같은 시각 로그의 `STATUS_UNAVAILABLE`에 10054가 반복되면 오류의 GET 경로를 기록한다. 개인 직결에서는 Agent Monitor를 끈 채로 평소 Linux 플러그인에서 `bsp gui_test connect`를 실행하고 보고 수신 여부를 확인한다. 자동 연결에서 다시 `HOST_START_TIMEOUT`이 발생하면 오류의 마지막 조건·PID·포트를 같은 시각의 Host 로그와 대조한다.
- Windows에서는 장비가 유휴일 때 시작한 계정과 같은 프로필로 두 종료 경로를 각각 시험한다. 식별된 Python·SSH의 종료, 수동 SSH 보존, 잠금 해제 후 `runtime/force-stop.json`의 `FORCE_STOPPED`를 확인한다.
- 회사 플러그인에서 서로 다른 입력을 미리 본 두 창, 그리고 A→B→C 연속 빌드에서 미리 본 입력과 접수 결과를 대조한다. HTTP 플러그인은 충돌한 선택의 설치 파일과 TC 패턴을 명시한다.
- 회사 SSH 계정에서 배너가 있는 identity·설정 조회와 포트 전달을 확인한다. Windows에서는 COM·PuTTY 점유 상태와 실제 프로세스 보호를 현지 절차에 따라 확인한다.
- 담당자 승인 아래 대표 이미지로 사내 BAT의 비대화형 종료와 보드 선택, 부팅 후 UART→ADB, 필수 TC 결과를 확인한다. [회사 플러그인 인수 항목](bsp-plugin-copy-ready/agent-monitor/docs/agents/BSP_UPGRADE_PLUGIN_REQUEST.md)

## 전달본 확인값

| 항목 | SHA-256 또는 릴리스 ID |
|---|---|
| 릴리스 ID | `021182b5fb4e721a2d67c48efa407ec44940d83e91834eaa876696715f35c3df` |
| PLUGIN_PACKAGE.json | `ec888895d901aa2b8d6ecc62e603daf5011af1106a9b1fed20b2c9a918895d09` |
| AGENT_MONITOR_SOURCE.json | `66f537f3ea5ad1d10df4acc64cf2a27954edaf79e9ec9a9ce871a7796a74d0a6` |
| RELEASE_EVIDENCE.json | `522c1e3bf3197a932282eb5a1a6a221a47527897d6e3d92e8e0c14c9e6527d03` |
| 독립 복구 도구 | `bbc3bcbac1760b9810323698f5ea75a42ae74b9831aac4f25b78de56fb7ba02c` |

직전 공식본의 소스 `dda1a9d` 대비 [변경된 10개 경로와 전후 해시](MANIFEST_DELTA.tsv), [동작 변경](BEHAVIOR_CHANGES.json), [릴리스 증거](RELEASE_EVIDENCE.json)를 제공한다. 현지 배포 전 [Host 재현 및 수정 기록](../../docs/testing/runs/20261130-host-status-recovery.md)을 확인한다.

복구 시 유휴 상태에서 직전 패키지와 전환 전 DB·프로필을 함께 복원하고, 전환 후 이력은 따로 보존한다. 이전 파일은 [직전 전달본이 보존된 커밋](https://github.com/graycoral/bsp_os_upgrade_dashboard/tree/52bb085910698df54e36635de4306a6af360eaa3/deliveries/company-handoff-current)에서 받을 수 있다. 로컬에서 복구하려면 `git worktree add --detach ../bsp-connector-rollback 52bb085910698df54e36635de4306a6af360eaa3`을 실행하고 새 작업 폴더의 `deliveries/company-handoff-current/`를 사용한다.
