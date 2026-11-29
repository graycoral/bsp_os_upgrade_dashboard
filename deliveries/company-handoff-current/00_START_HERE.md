# PORT-022 회사 전달본

Linux 플러그인과 Windows 커넥터의 고정 소스는 `77fb95c65d8dbaf224caf3da8da803ee199661a7`, CLI 계약은 `2026-11-29.4`다. 제품 수정은 `ef7560e`, 독립 검토 승인 대상은 `f8762c1`이다. 이번 전달에는 두 UI 빌드와 독립 복구 도구, 인수 근거 문서가 들어 있다.

## 복사 및 전환

| 대상 | 복사 원본 | 회사 적용 위치 |
|---|---|---|
| Linux 플러그인 | [bsp-plugin-copy-ready 폴더 전체](bsp-plugin-copy-ready/README.md) | 회사 플러그인 저장소 또는 설치 경로의 새 버전 디렉터리. 루트에 `plugin.py`, `PLUGIN_PACKAGE.json`, `agent-monitor/`를 함께 둔다. |
| Windows 커넥터 | 패키지 안의 [agent-monitor 폴더 전체](bsp-plugin-copy-ready/agent-monitor/README.md) | Windows PC의 새 커넥터 설치 폴더. 기존 설치와 같은 프로필·runtime을 사용하는지 확인하고 유휴 상태에서 새 폴더의 `board-connector.cmd`로 시작한다. |
| 독립 복구 도구 | [stop-board-connector.py](bsp-plugin-copy-ready/agent-monitor/deliveries/connector-recovery/stop-board-connector.py) | Windows 담당자가 별도로 보관한 기존 스크립트를 함께 갱신한다. 일반 취소·타임아웃 처리는 기존 취소 API를 사용한다. |

1. 장비가 유휴 상태일 때 기존 설치, 프로필과 DB를 백업한다. 기존 회사별 시작 훅·계정·SSH 설정은 현지 위치에서 유지한다.
2. Linux에서 복사 전후 각각 패키지 루트에서 `python3 -IB plugin.py verify . --pristine`을 실행한다. 패키지 manifest와 Windows 폴더의 `AGENT_MONITOR_SOURCE.json` 해시를 아래 표와 대조한 뒤 두 설치를 함께 전환한다.
3. 이전 개인 런타임에 프로젝트별 미리보기 파일이 있으면 다시 미리 보고 첫 실행에 최신 `--preview-revision`을 전달한다. 기존 오류 조회 커서는 응답의 `cursor`와 `epoch`를 함께 저장한다. 공유 환경은 PORT-021 작업 ID와 승인 절차를 유지한다. [적용 및 롤백 절차](bsp-plugin-copy-ready/agent-monitor/docs/porting/PORT-022.md)

## 회사 인수와 회신

회사 담당자는 설치 커밋·릴리스 ID, Linux/Windows 실제 적용 경로, 시험별 PASS/FAIL/NOT_RUN과 근거를 회사 `APPLIED.md`에 기록한다. 아래 항목은 현장 인수 전이다.

- 회사 플러그인에서 서로 다른 입력을 미리 본 두 창, 그리고 A→B→C 연속 빌드에서 미리 본 입력과 접수 결과를 대조한다. HTTP 플러그인은 충돌한 선택의 설치 파일과 TC 패턴을 명시한다.
- 회사 SSH 계정에서 배너가 있는 identity·설정 조회와 포트 전달을 확인한다. Windows에서는 COM·PuTTY 점유 상태와 실제 프로세스 보호를 현지 절차에 따라 확인한다.
- 담당자 승인 아래 대표 이미지로 사내 BAT의 비대화형 종료와 보드 선택, 부팅 후 UART→ADB, 필수 TC 결과를 확인한다. [회사 플러그인 인수 항목](bsp-plugin-copy-ready/agent-monitor/docs/agents/BSP_UPGRADE_PLUGIN_REQUEST.md)

## 전달본 확인값

| 항목 | SHA-256 또는 릴리스 ID |
|---|---|
| 릴리스 ID | `a2825d29dbfff7eb951e882cd72ffba4a831fa77841ab5205758ea78276e6a15` |
| PLUGIN_PACKAGE.json | `0e640c64926e260ba3536d3f9fd99f71483cab0a69ddfa3da94854c067042159` |
| AGENT_MONITOR_SOURCE.json | `cbb4871c785e689b7b2d870a4d8ae41fb4015de22d1d8ec792ca3832359bf866` |
| RELEASE_EVIDENCE.json | `c46cc844a893cebbed15f32bc0bed1df796b59c08f8eb0b0afeb629d8b2d45e9` |
| 독립 복구 도구 | `6ca1553b53a9be6b7eb9f8b763061ce3d769747e8e3ddb7a1fca3db568364db9` |

직전 공식본 `c02d60e` 대비 [변경된 70개 경로와 전후 해시](MANIFEST_DELTA.tsv), [동작 변경](BEHAVIOR_CHANGES.json), [릴리스 증거](RELEASE_EVIDENCE.json)를 제공한다. 현지 배포 전 [패키지 검증 기록](../../docs/testing/runs/20261130-port022-release.md)을 확인한다.

복구 시 유휴 상태에서 직전 패키지와 전환 전 DB·프로필을 함께 복원하고, 전환 후 이력은 따로 보존한다. 이전 파일은 [직전 전달본이 보존된 커밋](https://github.com/graycoral/bsp_os_upgrade_dashboard/tree/a75fff27dbeae987f83c8563775249d775fccfd8/deliveries/company-handoff-c02d60e)에서 받을 수 있다. 로컬에서 복구하려면 `git worktree add --detach ../bsp-port021-rollback a75fff27dbeae987f83c8563775249d775fccfd8`을 실행하고 새 작업 폴더의 `deliveries/company-handoff-c02d60e/`를 사용한다.
