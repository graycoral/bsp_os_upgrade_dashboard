# PORT-011 · 플러그인 사용자 명령과 연결·설정 동기화

공유 작업과 개인 퓨징 보호를 포함한 최신 복사본은 [회사 전달 안내](https://github.com/graycoral/bsp_os_upgrade_dashboard/blob/main/deliveries/company-handoff-current/00_START_HERE.md)에서 확인한다.

## 현재 유효 기준

회사 시작 훅에서 Agent Monitor를 준비하고 Windows에서 여는 후속 변경은 [PORT-020](PORT-020.md)에 있다. 기존 `monitor` 명령은 사용자가 직접 화면에 접속할 때 사용한다.

회사 플러그인의 명령·훅 동작과 인수 기준은 [직결 연동 절차](../agents/BOARD_CONNECTOR_PLUGIN_WORKFLOW.md)를 참조한다. 이 문서를 포함한 패키지는 루트 README에서도 해당 절차를 연결한다. 이전 고정본 `14634ed`을 적용할 때는 원본 저장소의 절차 문서를 참조한다.

현재 원본의 `plugin.py`는 기본 명령을 직결 커넥터에 연결한다. Agent Monitor를 열려면 `monitor` 명령을 사용한다. 직결 동작과 선행 pin은 [PORT-013](PORT-013.md), 회사 포트·home/runtime 격리는 [PORT-014](PORT-014.md), 회사 소스 소유권은 [이동 절차](#보드-커넥터-재시작과-코드-소유권-이동)를 따른다.

### 폴더 전달과 검증

원본 전달 담당자는 Node.js 22.12+와 npm으로 두 UI를 빌드한 뒤 원본 트리 밖의 새 디렉터리에 내보낸다. `$PACKAGE`는 아직 존재하지 않는 전달 경로다.

```sh
bash scripts/build-ui.sh all
python3 apps/agent-monitor/plugin.py export --output "$PACKAGE"
python3 -I "$PACKAGE/plugin.py" verify "$PACKAGE" --pristine
```

플러그인에는 `plugin.py`·`PLUGIN_PACKAGE.json`·`agent-monitor/`가 있는 전달 폴더 전체를 복사한다. Windows 기본 배포는 그 안의 `agent-monitor/` 전체를 복사해 루트의 `board-connector.bat` 또는 `board-connector.cmd`로 실행한다. 연결 profile을 함께 전달하려면 별도의 새 폴더(`$WINDOWS_PACKAGE`)를 생성하며 Windows 최초 실행은 그 안의 `start-board-connector.bat`를 사용한다.

```sh
python3 plugin.py --home "$PLUGIN_HOME" --runtime "$PLUGIN_RUNTIME" --project PROJECT connect --watch
python3 plugin.py --home "$PLUGIN_HOME" --runtime "$PLUGIN_RUNTIME" --project PROJECT connect export --server HOST --account ACCOUNT --output "$WINDOWS_PACKAGE"
```

Linux SSH 접속 정보를 한 번 저장해 이후 Windows 실행 폴더 생성에 재사용하려면 [PORT-015](PORT-015.md)를 따른다.

Windows 실행 환경은 [사용 가이드](../gui_test/TEST_BOARD_CONNECTOR_GUI.md)를 확인한다. 완성된 사전 빌드 UI를 그대로 사용하는 수신자는 UI 빌드 단계를 생략한다. 회사에서 UI 소스를 바꾸거나 자체 빌드하면 [PORT-013의 빌드 접점](PORT-013.md#1-이식-범위-및-핵심-변경-위치)을 따른다. `--without-ui`는 headless 검증용 선택이다. 기본 export의 양 UI와 참조 자산 완전성, 새 디렉터리 smoke, 수신 환경은 [전달 검증](review/DOC_CLEANUP_RESULT.md#회복과-03-전달-조건)에서 확인할 항목이다. 서비스 전환 시 `plugin.py monitor status`에서 manifest release, 설치 release, 서비스 health의 release와 실제 로드 경로를 대조하고 Windows Manager 실행 소스는 Windows에서 확인한다. [회사 스모크](review/COMPANY_SMOKE_TEST.md)와 [롤백 절차](review/ROLLBACK.md)를 따른다. 작업·예약·UNKNOWN에 대한 안전 갱신과 복원은 [설치본 이력의 운영 절차](#이미-실행-중인-설치본-갱신)를 참고하되 전달 파일 경로는 현재 폴더를 사용한다.

### 모드별 명령과 설정

- 직결 hook은 `connect --watch`로 연결·단절·runner 변경을 감시한다. `test list`는 가능한 경우 Windows에 TC projection을 게시하고 통신 오류 시 로컬 목록으로 폴백한다. Agent Monitor용 `PluginClient.connector_test_status()`의 읽기 전용 GET 계약은 [TC 조회 계약](../design/BOARD_CONNECTOR_CONTRACT.md#tc-목록과-상태-조회--rq-73d-79)을 따른다.
- 직결 CLI는 `settings export --file NEW_FILE`과 `settings import --file PATH`를 제공한다. 내보낸 파일의 `expected_revision`이 DB와 일치해야 가져오기가 적용된다. 직결에서 `settings file sync/push`를 호출하면 파일 및 DB를 수정하기 전에 거부한다. 회사에서 기존 파일 bridge가 필요한 경우 HTTP 세션을 사용한다.
- 회사가 기존 Agent Monitor HTTP 세션을 재사용하는 경우 `PluginSession`과 `SettingsFileBridge`의 동작은 [공개 연동 안내](../agents/PLUGIN_CONTROL_API.md)와 [설정 파일 계약 이력](#설정-파일데이터-소유와-동기화)을 따른다. 직결·Monitor 런타임과 설정은 [PORT-013](PORT-013.md)의 데이터/복구 조건을 대조한다.

아래 날짜별 절은 원래 배포의 ZIP·소스 pin과 결과를 재현하는 이력이다.

## 2026-11-18 · TC 목록 포함 전달 후속

RQ-73/D-79/T-280~281·T-284. 당시 이전 전달물에 TC 목록 WIP가 빠져 창에서 목록을 볼 수 없었다. 사용자가 패키지 반영·커밋·main 머지를 명시했다. 이 절의 pin과 ZIP은 TC 목록을 추가한 2026-11-18 전달 기준이다.

- 통합 기준: `7b96ad590af1759bab2fe699d138bf082ec441c0`. 신규 코드·시험 고정 커밋 `665eeb164dbc756426f17323e2cd5d2c6846455f`. 로컬 검증 tree `b8896960bd5c7716838822770fb0f8e25e59b94a`와 게시 tree가 같음을 확인했다.
- 코드: `connector/test_status.py`, `api.py`, `supervisor.py`, `gui.py`, `preview.py`; `core/discovery.py`의 discover_contents; ConnectorMirror·공통 browser view/CSS. 기본 timeout600과 models/timeouts/timeout UI·Mock WIP는 포함하지 않는다.
- 클라이언트: `PluginClient.connector_test_status()`와 `test list`는 같은 GET을 사용한다. BAT가 없어도 공통 TC 경로를 조회하고 Run·preparation·원격 catalog 호출·장비 제어를 만들지 않는다. installer/pattern 필터는 기존 `test preview`를 사용한다. 초기 PORT의 '전체 목록 조회 미지원' 설명을 이 고정 버전에서 대체한다.
- 전달: `plugin_delivery.REQUIRED`에 TC 모듈을 추가한다. 기본 폴더·ZIP의 import/preview rows·공유 view와 빌드 UI를 함께 시험해 파일만 있고 화면/데이터가 없는 배포도 검출한다. 회사 private 소스/SSH·COM과 실장비 검증은 별도 T-281 NOT_RUN이다.
- 상태/필드 계약은 [TC 목록 원문](../design/BOARD_CONNECTOR_CONTRACT.md#tc-목록과-상태-조회--rq-73d-79)을 사용한다. metadata가 잘못돼도 TC만 stale 오류이며 미러의 설정/콘솔/보드 상태는 유지한다. UNKNOWN Run의 미확정 TC를 대기로 보이지 않고 이미 확정한 PASS는 보존한다. DB·API 기존 제어·별도 의존성·Run snapshot 변경 없음.

### 고정 전달물 검증

당시 기본 전달 폴더는 로컬 `.deliveries/bsp-plugin-20261118`이었다. root plugin.py와 prebuilt 양 UI·전체 source·Windows ZIP을 포함한다. source manifest.source_head는 `665eeb164dbc756426f17323e2cd5d2c6846455f`, release는 `d3bc84f5a40d026e848f4231596cff65b8f5540c94337876305fc1bfb8a973a2`다.

- `PLUGIN_PACKAGE.json` SHA-256: `19854cca3b184d6a8d93376b27ab986125542c818854735b1508143d41251245`.
- `windows-board-connector.zip` SHA-256: `4da44c097830704c09bc3ddd5f7516240f4876f07cee17521078dfa06c7f3298`; CRC 정상, TC 모듈 포함.
- `python3 -I -S <폴더>/plugin.py verify <폴더>` VERIFIED. 새 전달본에서 직접 실행한 모의 화면의 TC5개와 PASS/FAIL/대기/미선택 표시를 확인했다. 실제 장비 결과가 아니다.
- 기존 기본 패키지는 같은 외부 `.deliveries/bsp-plugin-20261118-before-tc-list`에 보존했다. runtime/설정/기록은 변경하지 않았다. 이 저장소의 기존 UI·소스는 원본 재사용 기준으로 보존하며 회사 Git 이동·삭제는 실제 적용 때 별도 수행한다.

### 이미 실행 중인 설치본 갱신

새 패키지 복사와 프로세스에 새 코드가 적용된 것은 다르다. 일반 `start/connect`는 기존 owner/release를 재사용한다. source manifest·view hash와 health의 managed_release/Manager 실행 소스를 각각 확인한다.

1. Linux는 기존 home/runtime/port를 유지하고 승인된 안전 갱신 경로를 사용한다. `python3 <새패키지>/agent-monitor/apps/agent-monitor/manage.py restart --source <새패키지>/agent-monitor --home <기존 HOME>`는 새 release를 준비하고 기존 작업/예약/UNKNOWN 종료 게이트를 따른다. BLOCKED/PENDING이면 자동 reset/force-stop하지 않는다. 회사 자체 service manager는 같은 기존 ownership/gate 계약으로 갱신한다.
2. Windows는 기존 실행·예약·UNKNOWN을 확인하고 보드 커넥터 연결을 안전 종료한다. 기존 Manager도 정상 종료한 뒤 같은 home으로 새 폴더의 board-connector.bat를 실행한다. bootstrap 포함 ZIP은 start-board-connector.bat를 사용한다. 기존 COM/SSH 키·설정·실행 receipt는 보존한다.
3. `connector restart`는 Host/SSH만 재기동한다. 구버전 Linux API/Windows Manager·UI 소스 갱신을 대신하지 않는다. 이미 Manager가 죽었으면 로컬 실행기로 복구한다. API가 없어 상태 수신이 실패하면 과거 정보/stale로 표시하며 새 코드를 받았다고 완료 처리하지 않는다.
4. 같은 소스의 TC 목록·선택 보드 상태·새로 고침·단절/재연결과 설정 초안을 확인한다. 롤백은 코드/API/Manager/UI·ZIP을 이전 호환 소스로 함께 되돌리고 기존 외부 runtime/DB/공유 설정/실패 기록을 유지한다.

[이번 검증·독립 리뷰·전달물](../testing/runs/20261118-tc-list-delivery.md). 기존 2026-11-17 PASS는 원래 WIP의 이력이며 당시 main 통합 근거로 재사용하지 않는다.

## 2026-11-18 · 플러그인 Git 소유의 독립 구현과 설정 파일 공유

RQ-74/D-80. 이 절은 당시 `PluginSession` 기반 HTTP 모드와 ZIP을 기록한다. 사용자 지시로 공통 동작을 구현하고 Astra high 리뷰를 수행했다. 회사 접점은 slash 등록/인자 전달, 활성화 hook, render/notify, 승인된 home/공유 파일 경로 및 Windows 전달이다. 회사 저장소 적용·장비 인수는 별도다.

### 기준·변경과 재사용

원본 조사 기준은 `a0b53cd4813e95b6d39f7d0ad02c0e5a13f2f6fc`다. 신규 코드·시험 고정 전달 커밋은 `3af0f09f24a5e3a754ec7bd645aca8c4e9f3b6ac`다. 로컬 검증 커밋 `b4823915af77088fc4f0a11b6c5cf13efc3ba0df`와 전체 tree `7e517ea00dcb0d13f16896d052c2df7604401373`가 같음을 Git fetch/diff와 blob·mode 해시로 확인했다. 기존 PORT-007/009의 서비스·실행 엔진·미러를 재사용한다. 새 Python/npm 의존성·실행 DB 이전·별도 Worker 없음. 일반 JSON은 UI 문맥/초안/미확인 요청과 파일 동기화 기준만 저장하며 실행·설정 원본 DB를 복제하지 않는다.

| 파일/심볼 | 공통 구현·회사 접점 |
|---|---|
| `apps/agent-monitor/plugin.py` | 표준 라이브러리 진입점. 기존 manage.py start/status·저장 home/port·managed identity 재사용, 설치 진행 stderr·결과 JSON, 기존 release 의존성 환경 사용 |
| `apps/agent-monitor/plugin_delivery.py` | 전체 복사 폴더 + 같은 source manifest/release의 보드 커넥터 GUI 소스 ZIP + SHA-256. root `plugin.py`와 manifest 포함, 복사본 재-export 지원 |
| `apps/agent-monitor/delivery.py` | 기존 byte manifest·prebuilt UI export 재사용; packaging 입력 lock·BAT closure 포함 |
| `backend/gui_test/standalone/plugin_runtime.py` | `PluginSession`: 단일 in-process 감시·연결 전이 알림, 명시 Run 선택·상태 조회 분리, CAS 초안, 실행/action/Windows 적용 요청의 원래 key/body/token/snapshot을 I/O 전 영속 보관 |
| `backend/gui_test/standalone/plugin_settings_file.py` | `SettingsFileBridge`: 같은 외부 공유 JSON의 파일 hash+서버 revision·서비스 binding, clean remote 갱신·명시 push·충돌/응답 유실/체크포인트 복구 |
| `backend/gui_test/standalone/plugin_commands.py` | PORT 권고 명령의 parser/dispatch를 공통 제공, 회사 등록은 이 함수/CLI에 suffix만 전달 |
| `backend/gui_test/connector/bootstrap.py`, `connector/__main__.py`, `scripts/board_connector.py` | `--bootstrap-profile`: 최초 import, 같은 endpoint/identity의 후속 실행은 Manager 재사용. 변경 endpoint는 기존 offline/busy/UNKNOWN 경계 유지 |
| `backend/gui_test/connector/api.py`, `mirror.py`, `mirror_client.py`, `supervisor.py` | `restart` 명령: 기존 Manager 아래 Host·SSH 연결 재기동, 원래 key/receipt·중앙/현지 실행 게이트·새 Host와 콘솔 확인 |

### 설치·사용과 사용자 개입

당시 고정 코드의 재현용 명령이다. 공급자가 UI를 한 번 빌드하고 새 디렉터리에 export한다. 회사 수신자는 Node 빌드나 원본 checkout 없이 **폴더 전체**를 플러그인 Git의 승인된 vendor 경로에 복사한다. 전달된 코드·설치물만으로 시작·재-export를 시험하며 runtime/로그/SSH 키는 Git에 포함하지 않는다.

```sh
bash scripts/build-ui.sh all --skip-install
python3 apps/agent-monitor/plugin.py export --output /absolute/new-plugin-package
python3 /absolute/new-plugin-package/plugin.py verify /absolute/new-plugin-package
```

회사 설치/활성화 hook 예시(모든 경로는 실제 승인 경로로 연결):

```sh
python3 plugin.py --home /external/monitor-home --project PROJECT connect --watch
python3 plugin.py --home /external/monitor-home --project PROJECT connect export --server linux.example --account tester --output /external/new-board-connector.zip
python3 plugin.py --home /external/monitor-home --project PROJECT settings file sync --file /external/shared/settings.json
python3 plugin.py --home /external/monitor-home --project PROJECT settings file push --file /external/shared/settings.json
python3 plugin.py --home /external/monitor-home --project PROJECT test run
python3 plugin.py --home /external/monitor-home --project PROJECT connector restart
python3 plugin.py --home /external/monitor-home --project PROJECT connector receipt COMMAND_ID
```

`--without-ui`는 API/headless 전달·독립 모의 시험용 선택이다. 기본 전달은 prebuilt UI를 포함한다. 일상 hook이 `connect --watch`를 유지하거나 Python `PluginSession.start_watch()`에 render/notify callback을 연결한다. 사용자가 CONNECT를 반복 입력하지 않아도 늦은 접속·단절·재연결이 표시된다. shell 형태는 호스트 전달 규격이며 회사 실제 slash 등록 완료를 의미하지 않는다. `help/verify/export`는 서비스·장비를 시작하지 않고, `status`도 설치를 강제하지 않는다.

기본 동봉 `windows-board-connector.zip`은 Windows에서 풀고 `board-connector.bat`로 실행하며 연결 JSON은 기존 import 절차로 가져온다. `connect export`가 생성한 **bootstrap 포함 ZIP**에는 `start-board-connector.bat`가 추가되고 이 파일을 실행하면 최초 profile 적용과 동일 Manager 재사용을 처리한다. 두 ZIP의 진입점을 혼동하지 않는다. 동봉물은 기존 브라우저 GUI 소스+실행기+잠긴 requirements이며 과거 embedded CLI ZIP을 GUI로 이름만 바꾼 것이 아니다. Windows Python 3.11~3.13 x64(3.13 우선)와 공개 도구 준비는 기존 실행기를 사용한다. Python/드라이버/회사 TC 패키지까지 오프라인 내장했다고 주장하지 않는다. SSH 계정/키·host-key 신뢰, 실제 COM/보드·fastboot serial 매핑·TC Python은 현장 최초 정보이며 자동 추정하지 않는다. Windows 자동 시작 등록은 추가하지 않는다.

기본 경로·프로파일·패턴을 저장한 뒤 `test run`은 자동 준비/실행 요청을 사용한다. 미리보기가 존재하면 바뀐 대상으로 조용히 실행하지 않으며 새 preview를 명시한다. `test list/preview`는 고정 integration 준비 목록 범위이고 전체 스크립트 API를 추정하지 않는다. 선택 Run은 `test select` 또는 수락된 자기 start만 변경하며 다른 ID의 조회는 선택을 바꾸지 않는다. 정상 일상 흐름에는 매 TC 승인·반복 수동 연결·별도 실행 엔진이 없다. 실제 장비 실행 범위·분석/조치 검증·최종 사람 검토·UNKNOWN은 기존 정책대로 유지한다.

### 검증한 실제 전달물

당시 기본 UI 포함 전달 폴더는 로컬 `.deliveries/bsp-plugin-20261118`이었으며 전체 481개 파일의 `PLUGIN_PACKAGE.json`을 검증했다. 실제 export source commit은 `b6d9698c3d8af89e7437571c74d682f534d0928c`이고 위 제품 코드 고정 커밋 이후 문서 pin만 포함한다. 전달 폴더를 원본 checkout 없이 `python3 -I -S plugin.py verify <전달폴더>`로 검증하고 cold status가 STOPPED를 반환하며 설치/서비스를 시작하지 않음을 확인했다. ZIP CRC 검사와 두 prebuilt UI index도 확인했다.

- source release: `c70505ab4923766616540313570390a1a050deb4afe30269b8d29cd5dc6e82c8`
- 기본 동봉 ZIP SHA-256: `5b7caa97cac688949470a6d1ad92accef9fc202ca2e88a8689869fcd834a0e5e`
- package manifest SHA-256: `25828d488a1764cdc4834398291870ed816776bfbe337cf2de89435035343c4a`

산출물·전체 로그는 로컬 전용이며 Git에 넣지 않는다. 당시 전달 단위는 이 전체 폴더와 manifest였다. 회사의 source ownership 이동은 별도 절차로 검증한다. 재생성한 ZIP은 metadata/timestamp에 따라 byte hash가 달라질 수 있으므로 실제 전달 artifact의 manifest/hash를 확인한다.

### 설정 파일·데이터 소유와 동기화

| 데이터 | 저장 위치·원본·공유 방식 | Git 이동/갱신 시 보존 |
|---|---|---|
| 공통 integration/timeout | 기존 Linux runtime DB가 단일 원본. 플러그인·회사 대시보드는 같은 설정 API/CAS 사용 | 같은 home/runtime/port/DB binding, 명시 timeout과 accepted Run snapshot 유지 |
| 공유 JSON | 두 Git 저장소·release 밖의 운영 경로. 기본 `HOME/shared/settings.json`, 같은 파일 경로를 양쪽 client adapter에 지정 | revision 포함 교환 파일, 직접 DB 대체/무조건 watcher 업로드 금지 |
| 파일 checkpoint | 공유 JSON 옆 `.plugin-file-state/`의 서비스 binding·file hash·server revision·writer lock | runtime과 함께 백업, 코드 업그레이드/cleanup 대상 아님 |
| plugin UI 상태 | `HOME/plugin-state/` 또는 회사 host의 외부 상태 경로, 서비스/runtime/package/project별 선택·draft·미확인 intent | 새 설정 원본 아님; 미확인 intent는 기록된 원문으로만 복구 |
| 명령/flash 프로파일 | 기존 각각의 프로파일 API/저장소. 공유 JSON은 이름/revision만 참조 | JSON 한 개가 모든 설정 백업인 것처럼 안내하지 않음 |
| 보드 커넥터 설정 | 중앙 desired/PENDING와 Windows 실제 profile/projection/receipt 구분 | 로컬 자격·키·TC Python·COM 소유와 기존 설정 보존, 실제 APPLIED 근거 확인 |

파일 `sync`는 서버만 바뀌고 로컬이 clean일 때 갱신한다. 로컬만 바뀌면 `LOCAL_EDIT`, 양쪽이 바뀌면 `CONFLICT`로 남기며 파일/초안을 보존한다. `push`는 파일에 들어 있는 원래 expected_revision으로 validation/import하고 `revision_matches=false`를 저장 성공으로 취급하지 않는다. DB 응답이 유실되면 서버의 정확한 payload를 읽어 일치 확인 후에만 SYNCED, 다르면 UNCERTAIN/CONFLICT다. 적용 뒤 checkpoint 기록 실패도 다음 조회에서 같은 내용을 확인해 복구한다. 원격 I/O 중 외부 편집은 직전 byte 확인과 이전 파일 백업으로 보호한다. 공통 writer끼리는 같은 file lock을 사용하며 외부 편집기는 원자 저장을 권고한다. 경로의 symlink·다른 서비스 binding·중복 JSON 필드는 거부한다.

설정 파일에는 `integration/timeouts`만 들어간다. Windows desired/receipt, 명령/flash 프로파일 본문, SSH 자격은 별도 계약이며 공통 JSON에 넣지 않는다. 대시보드 Git에서 코드를 옮겨도 실제 설정 파일/DB를 plugin vendor 폴더로 옮기거나 복사해 두 번째 원본을 만들지 않는다.

### 보드 커넥터 재시작과 코드 소유권 이동

`connector restart`는 기존 미러 명령에 `restart`/빈 body로 요청한다. 중앙 Run/삭제·미확인 명령과 Windows의 실행/예약/UNKNOWN/입력 소유권을 다시 확인한다. 안전 종료→owner 종료/active receipt 해제→Host/SSH 재연결→같은 runner·새 launch ID·fresh console을 확인한 경우에만 APPLIED다. Manager 프로세스는 제어/receipt를 유지한다. 종료 이후 재연결이 불명하면 UNKNOWN이고 자동 반복·강제 종료·PASS 처리는 없다. Manager가 종료됐거나 SSH 통신 자체가 이미 끊겼으면 원격 요청을 받을 수 없으므로 Windows에서 기존 실행기로 복구해야 한다. `QUEUED/RUNNING`은 접수/진행이며 완료가 아니다. 회사/Windows 네이티브 인수는 T-286 NOT_RUN이다.

사용자 확정은 **회사 대시보드 Git의 보드 커넥터 중복 소스를 제거하고 플러그인 Git에 포함**하는 것이다. 화면이 함께 보이는 표현을 삭제하라는 요구가 아니다. 원본 대시보드의 통합 예시는 보존한다. 회사 적용 순서는 다음과 같다.

1. `COMPANY_MAP`에 dashboard Git의 보드 커넥터 모듈·launch scripts·패키징·import·API mount·UI assets·테스트 소비자와 plugin Git의 새 vendor 경로를 대응한다. 원본 폴더명만으로 회사 삭제 목록을 추정하지 않는다.
2. 원본에서 검증한 완전한 전달 폴더를 plugin Git에 넣고, dashboard의 남는 UI/API client와 서비스 entrypoint를 새 package/adapter로 연결한다. 기존 manager/runtime/DB/home/port를 그대로 재사용하며 두 Worker를 띄우지 않는다.
3. import closure·현재 실행·설정 왕복·로그/복구를 검증한 뒤 이동한 중복 소스만 dashboard Git에서 제거한다. dashboard의 다른 기능이 사용하는 공통 코어는 의존을 대체하기 전에 지우지 않는다. plugin 창 종료로 상주 서비스를 중지하지 않는다.
4. 회사 `APPLIED`에 원본/회사 각 commit·파일 대응·제거/보존·시험·미완료를 기록한다. 복원은 코드 entrypoint를 이전 경로로 되돌리고 동일한 외부 runtime/설정과 receipt를 유지한다. 실제 회사 Git 소스는 이 저장소에서 접근하지 못했으므로 삭제/이식 완료로 표시하지 않는다.

검증·초기 실패/수정·Astra high 실제 리뷰는 [이번 실행 기록](../testing/runs/20261118-plugin-portable.md)을 따른다. T-282~285는 로컬/모의/독립 복사 근거, T-286은 회사 Git 이동·Windows/SSH/COM/장비의 별도 인수다.

## 최초 설계 이력 · 아래 미구현 표기는 당시 상태

## 범위와 고정 기준

2026-11-17 사용자 요청에 따른 **설계·회사 포팅 안내**다. `/bsp-upgrade` 사용자 명령의 등록·파서·화면 adapter는 이번 변경에서 구현하지 않는다. 아래 명령은 구현 예정 권고안이며 현재 실행 가능한 명령으로 안내하지 않는다. 사용자 확정은 **보드 커넥터 연결 시 connect의 준비 완료 알림**, **플러그인·Agent Monitor·보드 커넥터의 상호 설정 갱신**, **별도 세션 리뷰와 문서 커밋·머지**다. 세부 명령 이름은 리뷰 반영 권고다.

- 원본: `graycoral/bsp_os_upgrade_dashboard`.
- 문서 작업 기준 및 재사용 API 조사 기준: `f0fd97c88548de4896aac350444336293a768e8f`.
- 신규 명령 adapter의 대상 코드 커밋: 없음(미구현). 기존 API 조사 기준을 신규 명령 구현·제품시험 완료로 해석하지 않는다. 문서 변경 커밋은 이 파일의 Git 이력으로 확인한다.
- 관련 요구: RQ-60/67/68/69/70, 기존 D-64/71/72/73/75. 비상 종료는 이번 설계의 일상 명령 범위에서 제외한다. 기존 시험 추적은 T-240~246, T-260~269이며 새 명령 인수 사례는 아래 CMD-A01~08이다. CMD-A는 이 문서의 설계 사례이며 전역 T 시험 PASS를 추가하지 않는다.
- 선행: [PORT-007](PORT-007.md)의 PluginClient·설치/identity, [PORT-009](PORT-009.md)의 Windows Manager·Host·미러·설정 적용. 두 PORT의 기능별 고정 커밋과 회사 부분 적용 이력을 대조하고 위 기준 전체를 무조건 덮어쓰지 않는다.
- 의존성: 기존 Python/HTTP 클라이언트와 설치 lock을 재사용한다. 새 라이브러리·서비스·Worker·DB 이전·설정 기본값 변경 없음.
- 별도 세션 검토와 문서 검사: [실행·리뷰 기록](../testing/runs/20261117-plugin-command-porting.md). 회사 플러그인 소스와 실제 설치/장비 인수는 미확인이다.

## 권고 명령과 기존 API 연결

공통 접두사는 `/bsp-upgrade`다. 회사 플러그인의 명령 등록 방식에 대응하되 기존 명령과 이름이 겹치면 회사 adapter에서 조정한다. API 스키마는 [공개 연동 안내](../agents/PLUGIN_CONTROL_API.md)와 연결 코드가 원문이며 여기서 복제하지 않는다.

| 사용자 명령(권고) | 동작·기존 접점 | 구현 시 주의 |
|---|---|---|
| `help` | 명령·예시·지원 capability 안내 | 로컬 도움말, 연결을 강제하지 않음 |
| `connect` | `connect`, `connector_inventory`, `connector_mirror` | 아래 연결 준비 판정·감시·알림 적용 |
| `status [--boards / --diagnose]` | health/inventory/mirror와 선택 Run의 `run` | 현재 공통 상태, stale·선택 Run·설정 실제 적용 상태 요약; 보드/진단 상세 옵션 |
| `settings [show / edit / export / import]` | `settings/save_settings`, `export_settings/import_settings`, `paths` | 기본 show, edit는 명시 저장; CAS/JSON 검증·초안 보존 |
| `settings connector` | `save_connector_settings`, 미러 `apply-settings`·receipt | 중앙 요청과 Windows 실제 적용을 구분 |
| `settings profiles [commands / flash]` | 프로파일 조회·저장·검증·`select_profile` | 최초 설치의 TC/flash 프로파일 준비·revision 선택 보완 |
| `test list` | 설정된 integration `tc_root`의 선택·준비 목록 | 일반 `catalog()`와 integration 경로가 같다고 가정하지 않음; 아래 목록 제약 참조 |
| `test preview` | `preview` → `preparation` 조회 | 비동기 준비 완료 후 고정 목록·순서·설정 revision·token 확인 |
| `test run` | `start(key, installer_path, patterns, prepared_token)` | 이미지 준비→전송→플래싱→부팅 확인→TC, 실제 실행 승인 범위와 서버 gate 유지 |
| `test runs` | `runs()`에서 integration 실행만 분류 | 이력·현재 선택·실행ID 표시; 일반/Mock 이력을 장비 Run으로 오인하지 않음 |
| `test select <실행ID>` | `runs/run` 확인 후 회사 선택 문맥 저장 | 명시 선택과 identity/controller 확인; 서버 실행/소유권 변경 없음 |
| `test status [실행ID] [--report]` | `run/events`와 기존 로그 참조 | 단계·TC 결과·보류 사유·확인 시각; report는 기존 근거 요약 |
| `test logs [실행ID] [--follow]` | `events/attempt_log/board_console/connector_errors` | TC/콘솔/오류 구분, follow는 읽기 폴링; 닫아도 Run 지속 |
| `test pause/resume/cancel [실행ID]` | `action` + expected version·stable key | 접수와 실제 상태를 구분, 안전한 단계 전이만 허용 |
| `test reconcile [실행ID]` | `action(..., 'reconcile')` 후 같은 Run 조회 | 상태 재확인 요청, 강제 UNKNOWN 해제나 새 장비 실행 아님 |
| `test analyze [실행ID] [--requeue]` | Run 연계 분석 조회·`analysis_status`; 명시 재요청은 `requeue_analysis` | 기본 조회, 중복 소비자/분석기 생성 금지; 재요청에 analysis ID·최신 version 필요 |
| `monitor` | `browser_access` | 기본 읽기 화면, 편집 진입은 필요한 settings/control scope·CSRF 재사용 |
| `connect export` | `export_connector_bootstrap` | Windows 최초 접속 JSON, 명시된 접근 가능 서버·SSH 계정·포트만 사용 |

`test list`의 integration 전체 스크립트 목록은 현재 `catalog()`만으로 보장되지 않는다. 최초 adapter는 BAT·패턴이 준비된 경우 `preview/preparation`의 **이번 실행 대상 목록**을 표시하고 그 범위를 제목에 알린다. 전체 스크립트 조회가 필요하면 선택 integration 경로와 고정 소스를 대조하는 읽기 계약의 지원 여부를 먼저 확인하고 지원하지 않는 설치에서는 미지원으로 표시한다. 다른 세션의 TC 상태 조회 WIP를 이 문서의 고정 기준에서 구현된 API로 전제하지 않는다. `test list --all`은 그 계약이 준비된 뒤 별도 구현·검증한다.

`test preview`를 매번 별도로 실행할 의무는 없다. token 없는 `start`도 서버의 같은 준비를 거친다. 미리보기가 있으면 해당 token을 유지하고, 만료·소스/설정 변경 시 새 대상을 조용히 실행하지 않는다. 저장된 installer·패턴을 생략값으로 사용할 수 있으나 누락값은 구체적으로 안내한다.

## CONNECT의 준비 완료와 상태 갱신

1. 서비스 runtime/package identity·Worker 준비를 확인한다. Linux 서비스만 떠 있으면 `서비스 준비 · 보드 커넥터 연결 대기`라고 표시한다.
2. 현재 `PluginClient.connect()`는 `ensure_service` 후 `capabilities.connection.ready`를 한 번 확인한다. 연결 대기·뒤늦은 접속·재접속 알림은 **회사 플러그인의 상태 감시 adapter 추가 작업**이며 현재 메서드만으로 구현 완료라고 하지 않는다.
3. 회사 플러그인이 활성 상태일 때 기존 조회 API를 제한된 주기(권고 3초, 오류 시 backoff)로 읽는다. 등록·콘솔·Manager projection의 최신성, 해당 runner/서비스 identity, capability 일치를 [미러 계약](../design/BOARD_CONNECTOR_MIRROR.md)과 [커넥터 계약](../design/BOARD_CONNECTOR_CONTRACT.md) 기준으로 확인한다. endpoint 응답만 왔다거나 과거 캐시가 있다는 이유로 준비로 표시하지 않는다.
4. 커넥터가 붙고 위 연결 조건을 만족하면 `보드 커넥터 연결됨 · 연결 준비 완료`를 표시하고 해당 전이에서 한 번 알린다. 보드 수/COM과 연결된 runner를 함께 표시한다. 보드 미선택은 별도 `보드 설정 필요`로 표시하며 연결 준비 알림을 숨기지 않는다.
5. 이 준비는 플러그인↔서비스↔커넥터 통신 준비다. 보드 부팅·이미지/BAT·TC·장비 예약/UNKNOWN·설정 실제 적용의 실행 조건은 별도 표시하고 `preview/start`에서 서버가 검증한다. 연결만으로 `장비 시험 준비 완료`나 PASS를 만들지 않는다.
6. 연결 단절·stale에는 즉시 대기/오래된 정보 표시로 낮추고 마지막 확인 시각·원인·조치를 보인다. 같은 정상 상태 폴링마다 알림을 반복하지 않으며 복구 전이에만 다시 알린다. 플러그인 재실행은 기존 Run/명령 ID로 재조회하고 수락된 작업을 다시 start하지 않는다.
7. 사용자 명령을 다시 입력하지 않아도 플러그인 상태 패널이 갱신된다. 플러그인이 비활성·종료 상태인 동안 OS 알림이나 Windows 자동 실행은 요구하지 않는다. 종료해도 상주 서비스/Run은 유지한다.

## SETTINGS의 상호 갱신과 적용 확인

- 플러그인·Agent Monitor·보드 커넥터의 공통 TC/이미지 경로·기본 패턴·프로파일·제한시간은 Linux 공통 설정 API를 사용한다. 어느 화면에서 바꿔도 다른 활성 화면은 재조회해 저장 revision과 값을 갱신한다. 플러그인을 유일한 덮어쓰기 기준으로 삼지 않는다.
- 편집 시작 revision을 보관하고 저장 시 CAS를 사용한다. 동시 저장의 409는 충돌과 최신 서버값/사용자 초안을 표시하고 다시 편집하게 한다. 폴링으로 미저장 초안을 덮거나 충돌한 요청을 새 revision으로 자동 재전송하지 않는다.
- Windows 보드/COM/PuTTY/TC Python/플래싱의 로컬 설정은 Windows가 소유한다. 플러그인·Agent Monitor에서 변경하면 중앙 desired 저장 `PENDING` → 미러 `apply-settings` → 실제 Windows/Host receipt `APPLIED`를 확인한다. `BLOCKED/FAILED/EXPIRED/UNKNOWN`은 그대로 사유와 조회 경로를 표시하고 자동 재실행하지 않는다. 명령 접수와 설정 적용 receipt는 각각 확인한다.
- Windows에서 바꾼 로컬 설정은 현재 projection/revision으로 플러그인·Agent Monitor에 표시한다. 로컬 실제 설정을 과거 중앙 desired로 자동 덮지 않으며 Windows 최신 revision과 충돌한 적용 요청은 거부한다. 공통 설정 문서와 실제 Windows projection의 소유권을 합쳐 새 설정 저장소를 만들지 않는다.
- SSH 자격·키·계정과 Windows 파일 선택은 Windows 로컬 최초 연결 경계를 따른다. Linux 경로와 Windows 실제 작업 경로를 구분하고 비공개 값은 공유 payload/로그에 넣지 않는다.
- 수락된 Run은 source/config/timeout/profiles snapshot을 유지한다. 상호 변경은 이후 준비/Run에 적용하며 진행 중·예약·UNKNOWN에 안전하지 않은 Windows 적용을 강제하지 않는다. 기존 명시 timeout/기존 기록과 다른 세션의 기본값 변경 WIP는 보존한다.

## 리뷰로 줄이거나 분리한 동작

- 전체 요약은 `status`, 보드 상세는 `status --boards`, 진단은 `status --diagnose`, Run 요약은 `test status --report`로 묶는다. 초기 제안 `boards/doctor/test report`가 회사 UI 별칭으로 필요해도 같은 내부 조회/결과 형식을 재사용하고 별도 처리기를 만들지 않는다. 진단은 연결을 시작하거나 설정을 변경하지 않으며 연결 준비가 실패해도 원인을 읽을 수 있다.
- `analyze`는 기본 조회다. 첫 실패의 영속 분석과 기존 단일 소비자를 재사용하고 사람이 조회할 때마다 AI 분석을 새로 실행하지 않는다. `--requeue`는 명시 재분석 의도이며 조치 검증·종료 확인·재실행 gate를 우회하지 않는다.
- `pause`는 진행 중 BAT/TC를 즉시 동결하는 명령이 아니다. 요청/안전 경계 대기/실제 PAUSED를 나눠 표시한다. `cancel`도 종료 확인 전 취소 완료로 표시하지 않는다. `resume`은 분석 latch·UNKNOWN·예약을 지우지 않는다.
- `test status --report`는 기존 근거 요약으로 충분하다. 별도 결과 schema, 플러그인 임의 PASS 쓰기, standalone flash/임의 shell 실행 명령은 초기 범위에 넣지 않는다.
- `test runs`, `test reconcile`, 최초 연결 `connect export`, 프로파일 설정은 누락 보완이다. 새 BSP 작업 전체 명령은 기존 회사 플러그인과 `BspPluginClient`를 재사용하며 이번 TC 명령 설계로 대체하지 않는다.
- 설치/start는 기존 설치 hook에서 처리한다. update/restart/reset/delete/force-stop은 별도 유지보수 범위이며 초기 일상 명령에 혼합하지 않는다. 특히 연결 실패나 창 닫기로 reset/강제 종료를 호출하지 않는다. 비상 종료의 다른 세션 미게시 구현·안내는 이번 고정 코드 기준의 기능으로 전제하지 않으며 별도 전달 단위에서 다룬다.

## 회사 변경 위치·이전·복원

| 원본 접점 | 재사용/회사 조정 | 확인할 근거 |
|---|---|---|
| `backend/gui_test/standalone/plugin_client.py` | HTTP·identity·멱등·CAS·Run 조회는 재사용, 회사 slash 등록/인자·선택/감시/알림 adapter 추가 | `connect`, `start`, `action`, `runs`, settings/profile/analysis/bootstrap 메서드 |
| `backend/gui_test/core/shared_settings.py`, `api/shared_control.py` | 공통 설정·Windows desired/receipt 계약 유지 | revision 충돌, 기존 Run snapshot·실제 Host 적용 |
| `backend/gui_test/core/integration.py`, `api/router.py` | 기존 준비·실행·제어만 호출, 실행 엔진 재작성 없음 | 고정 token, 버전·중복 키, pause/cancel/reconcile |
| `backend/gui_test/connector/supervisor.py`, `connector/mirror.py` | 기존 Windows 상태 게시·명령 claim·receipt 재사용 | 최신성·session/revision·pending/unknown; 전체 필드는 미러 계약 참조 |
| `packages/gui-test-ui/src/SharedControl.tsx`, `ConnectorMirror.tsx` | 회사 설정/상태 화면 접점 대응 | 초안·CAS·적용 receipt·서비스 인증/브라우저 CSRF |
| `backend/gui_test/tests/test_plugin_integration_http.py`, `test_plugin_integration_diagnostics.py`, `test_plugin_control_workflow.py`, `test_shared_control.py`; `tests/test_connector_mirror_http.py` | 기존 시험을 회사 adapter 회귀에 연결 | 아래 CMD-A 및 원본 T-240~246/260~269와 별도 회사 증거 |

회사 명령 등록 파일·알림 API·세션 저장 경로는 원본에 없으므로 추정하지 않는다. 회사 `COMPANY_MAP.md`에 각 대응 경로와 차이를, `APPLIED.md`에 명령별 구현·부분 적용·시험·원본/회사 커밋을 남긴다. 이 문서 추가에 따른 API/DB/설정 이전은 없다. 후속 adapter의 선택 문맥은 서비스/runtime/runner/프로젝트/Run을 함께 저장하고 다른 프로젝트나 서비스의 마지막 ID를 재사용하지 않는다. 실행ID 생략은 `test select`로 명시 선택한 동일 문맥의 Run에만 허용한다. 명시 선택이 없거나 실행 대상이 여러 개면 ID 또는 선택을 요구하며 임의의 최신 Run을 취소하지 않는다. 제어 직전 최신 version과 controller를 다시 확인한다. 제어권 충돌은 기존 `transfer-control` 절차를 따른다.

복원은 회사 명령 등록/adapter와 관련 안내의 해당 변경만 역변경한다. runtime·DB·설정·Run·실패/명령 receipt·기존 Windows Manager를 초기화하지 않는다. 단일 Worker·기존 BSP 운영 게이트·최종 사람 검토와 회사 추가 기능을 보존한다.

## 구현 후 인수할 사례

현재 아래 사례는 모두 **NOT_RUN**이다. 설계 읽기·문서 검사·리뷰가 제품 인수를 대체하지 않는다.

| 설계 사례 | 검증 내용 | 현재 결과 |
|---|---|---|
| CMD-A01 | Linux만 준비→커넥터 대기, 뒤늦은 Windows 연결→한 번 준비 알림, 보드 미선택 별도 표시 | NOT_RUN |
| CMD-A02 | stale/단절→준비 표시 해제, 재연결→한 번 알림, identity 불일치/구형 capability 거부 | NOT_RUN |
| CMD-A03 | 세 화면 각각 공통 설정 변경→다른 화면 갱신, 초안 유지, 동시 CAS 저장 409·값 손실 없음 | NOT_RUN |
| CMD-A04 | 양방향 Windows 로컬 설정 표시, PENDING/APPLIED 구분, busy/UNKNOWN/EXPIRED·revision 충돌·오래된 receipt | NOT_RUN |
| CMD-A05 | preview 비동기·token 만료/변경, integration 목록 scope, HTTP 응답 유실의 같은 key, 재접속에서 중복 실행 없음 | NOT_RUN |
| CMD-A06 | 여러 Run/프로젝트/서비스·제어권 선택, pause 안전 경계·cancel 종료 확인·UNKNOWN reconcile·분석 latch 보존 | NOT_RUN |
| CMD-A07 | 기본 분석 조회는 실행 없음, 명시 requeue의 ID/version·단일 소비자, 보고서와 실제 Run 결과 일치 | NOT_RUN |
| CMD-A08 | 회사 slash 등록·bootstrap 전달·로그 follow·브라우저 scope·설정 편집·플러그인 닫은 뒤 Run 지속, 실제 Windows/SSH/COM/BAT/TC | NOT_RUN |

회사 적용 담당자는 명령 adapter 구현 후 기존 T 시험과 CMD-A를 실행하고 실제 Linux/Windows·장비 인수는 승인된 범위에서 별도 기록한다. 이 문서는 구현/자동 장비 실행/모델 호출의 추가 승인이 아니다.

## HTTP 미리보기 선택과 개인 직결 플러그인 수신 확인

기준 `2fffb84`, 통합 소스·시험 `f0196e7437a8238fb67d2b31816d260f5a077634`. HTTP 참조 어댑터를 사용하는 회사 플러그인은 `backend/gui_test/standalone/plugin_runtime.py`의 `PluginSession.start()`를 적용한다. 패턴을 생략하면 같은 프로젝트 미리보기의 선택을 사용한다. 명시한 선택이 바뀌면 확인을 다시 요청하며, 응답 유실 재전송은 보관한 요청을 사용한다.

개인 직결 연결 보고의 실행 위치는 Linux의 `apps/agent-monitor/plugin.py`와 `backend/gui_test/{standalone/direct_connector_client,core/connector_diagnostics}.py`에서 제공한다. Windows는 `backend/gui_test/connector/{supervisor,gui}.py`와 `packages/gui-test-ui/src/connector_web/`에서 표시한다. 같은 SSH 세션에서 받은 경로만 표시하고 경로를 생략한 구버전은 미보고로 표시한다. 공유 설치는 PORT-021의 작업별 화면을 사용한다. DB 이전은 없다. 되돌릴 때는 이전 소스·UI를 함께 복원한다. [재현·재시험](../testing/runs/20261129-branch-integration.md)
