# 현재 상태

## 2026-12-01 · 보드 커넥터 UI 실시간 `logs/connector.log` 조회

RQ-63/77 · T-329 · REG-0159. 웹·Qt 보드 커넥터 UI에 `커넥터 로그` 탭을 추가해 Host 장애 중에도 Manager가 로컬 `logs/connector.log`를 직접 읽어 실시간 표시한다. Host 3초 상태 조회 연속 실패(`STATUS_UNAVAILABLE count=N`)와 `fresh=True` 회복(`STATUS_RECOVERED count=N`)을 파일과 일치시키며, `fstat` 기반 64 KiB/1,000줄 줄 경계 처리·마스킹·가시 탭 전용 비차단 폴링·COM 및 신호 동작 보존을 로컬 Python·Qt·Chromium 회귀로 검증했다. [재현 및 시험](../testing/runs/20261201-connector-log-viewer.md)

## 2026-12-01 · 보드 콘솔 직접 연결과 선택형 포트 공유

RQ-63/66 · T-328 · REG-0158. 새 프로필은 커넥터가 COM을 직접 열어 보드 콘솔을 표시한다. 같은 장치 경로의 제거·복귀 후 콘솔 재수신, 기존 공유 프로필 보존, 웹·Qt 방식 변경과 ADB 단독 실행을 로컬에서 검증했다. [재현 및 시험](../testing/runs/20261201-console-mode.md)

## 2026-12-01 · 외부 점유 COM 반환 후 보드 자동 갱신

RQ-63/66 · T-327 · REG-0157. 시작 시 다른 프로그램이 점유한 COM을 반환하면 보드가 자동으로 연결되고 콘솔이 수신을 시작한다. 로컬 Host·가상 시리얼·브라우저 검증 완료, 회사 Windows 실물 인수는 NOT_RUN이다. [재현 및 재시험](../testing/runs/20261201-serial-release.md)

## 2026-11-30 · Windows Host 조회 연결 초기화

RQ-63/77 · T-258/291 · REG-0156. 로컬 Host 조회에서 단발성 TCP 연결 초기화를 처리하고, 반복 실패 시 확인할 API 경로와 개인 플러그인 보고 대기 사유를 표시한다. [재현과 현지 확인 항목](../testing/runs/20261130-host-status-recovery.md#연결-초기화와-플러그인-보고-대기)

## 2026-11-30 · 플러그인 퓨징 정보의 출처

개인 직결 모드의 이미지 퓨징 화면에 플러그인 보고값을 표시한다. 대시보드와 플러그인의 런타임이 달라도 설치 BAT, 프로파일, 허용 폴더의 출처를 확인할 수 있다. [재현과 재시험](../testing/runs/20261130-plugin-flash-source.md)

## 웹 커넥터 Host 상태 복구

원본 웹 화면은 Host 준비 표시와 만료 경고 해제를 최신 보드 상태에 맞춘다. 자동 연결 준비 오류는 시작 기록·identity·잠금 중 어디서 막혔는지 표시한다. RQ-63/77 · T-258/291 · REG-0153/0155. 회사 Windows에서 상태가 반복 지연된 원인은 현지 로그 확인 대상이다. [브라우저 재현과 검증](../testing/runs/20261130-host-status-recovery.md)

## PORT-022 회사 전달본

현재 패키지에는 Windows Host 상태·시작 진단 수정 `212c13f`, 플러그인 퓨징 표시 `1f233c3`과 기존 SSH 강제 종료 복구가 들어 있다. 회사 설치와 실제 장비 인수는 NOT_RUN이다. [현재 전달본](../../deliveries/company-handoff-current/00_START_HERE.md) · [두 종료 경로의 검증](../testing/runs/20261130-ssh-stop-parity.md)

## 회사 플러그인의 퓨징·조회 보호

개인 모드의 퓨징 미리보기와 실행 입력을 대조하고 Windows 비상 종료에서 쓰기 중인 설치 프로세스를 보호한다. SSH 배너와 오류 DB 교체를 모의 재현했다. RQ-71/77/81/85 · T-325. [원본 실행 기록](../testing/runs/20261129-plugin-input-guards.md) · [PORT-022](../porting/PORT-022.md)

개인 퓨징은 런타임의 마지막 미리보기와 실행 입력을 확인하고, 접수 성공 후 다음 빌드의 단일 미리보기를 허용한다. HTTP에서 두 창의 선택이 겹치면 설치 파일과 TC 패턴을 모두 확인한다. [T-326 후속 회귀](../testing/runs/20261129-preview-followup.md)

## 환경 설정의 모듈 편집과 최신화

후보가 비어도 직접 입력으로 모듈을 추가할 수 있다. 최신화 결과에는 요청 경로, 후보 버전과 모듈별 변경 내용이 표시된다. RQ-75 · T-288 · REG-0144. [사용 안내](../design/PLUGIN_MODULE_CATALOG.md#화면과-저장) · [재현 및 재시험](../testing/runs/20261129-module-refresh.md)

## 여러 플러그인의 보드 사용과 작업별 Monitor

RQ-87 · T-324. 공유 모드에서는 등록한 작업이 Run을 소유하고 Windows에서 현재 Run의 Monitor를 연다. Linux 창은 자신의 작업 화면을 연다. 공용 환경에 Unix 소켓 또는 보호된 TCP, 운영자가 승인한 Monitor 설치와 실행 입력을 구성한다. 개인 설치의 기본 모드는 유지된다. [회사 적용](../porting/PORT-021.md) · [검증 및 현지 인수 범위](../testing/runs/20261129-multi-plugin-ownership.md)

## 플러그인 활성화와 대시보드 접속

RQ-86 · T-323. Linux의 단발 서비스 준비 명령과 Windows 직결 커넥터의 **Agent Monitor 열기**를 [PORT-020](../porting/PORT-020.md)에 연결했다. 회사 활성화 훅 적용과 실제 Windows SSH 인수는 현지 작업이다. [원본 스크립트 시험 기록](../testing/runs/20261129-monitor-activation.md)

## TC 루트 위임 실행과 보드 ADB 시험

Linux 플러그인이 TC 루트를 넘기면 Windows Host가 python3·dual_board·linux를 분류해 직접 실행한다. 목록 조회 실패와 Run 접수를 분리했다. Linux TC는 대상 보드의 ADB 연결과 셸 준비를 확인한 뒤 전송한다. 보드의 UART 모드 진입 절차는 현장 재확인 대상이다. RQ-78/81 · T-321 · REG-0139. TC 실패 증거와 보드별 dmesg 조회를 로컬 구현했다. 실제 Windows·보드 및 회사 플러그인 인수는 NOT_RUN이다. [시험 기록](../testing/runs/20261128-connector-path-run.md)

## 보드 커넥터 자동 시작과 플러그인 연동 확인

저장한 Linux 서버로 자동 연결하고 웹·Qt 첫 탭에서 플러그인의 마지막 수신 시각과 전달 설정을 확인한다. RQ-77/81 · T-291/302 · REG-0138. [로컬 검증·회사 인수 범위](../testing/runs/20261127-plugin-overview.md)

## Windows 재시작 차단 및 Linux 설정 조회 출처

RQ-71/T-271/REG-0136, RQ-81/T-302/REG-0137. Windows가 보존한 부분 실패를 새 시작 시 프로필 범위에서 재검증한다. Linux 공통 설정 조회는 실제 출처와 TC 경로의 미설정·동일 값·조회 실패를 표시한다. DB 이전 없음. 회사 Windows·Linux 실환경 인수는 NOT_RUN. [수정 전 실패와 재시험](../testing/runs/20261127-connector-restart-and-settings-source.md)

## Windows 권한 오류로 인한 강제 종료 대기

RQ-71 · T-271 · REG-0134. 권한이 거부된 과거 PID는 생성 시각 또는 소멸을 확인하고, 종료할 수 없는 대상은 PID와 거부 단계를 표시한다. Windows의 일시적인 종료 기록 파일 잠금은 재시도한다. [재현과 시험 결과](../testing/runs/20261127-connector-force-stop-permission.md)

REG-0135. 부모 종료 후 Windows 프로세스 목록이 일시적으로 실패하거나 자식 조회가 거부되는 경우를 재현했다. 명령 안에서 다시 확인하고, 기존 미확인 기록은 같은 프로필에서 복구한다. [시험과 재부팅 후 확인 절차](../testing/runs/20261127-connector-force-stop-permission.md#reg-0135--부모-종료-후-discoveryincomplete)

## 2026-11-27 · 강제 종료 재확인과 대시보드 없이 Linux TC 경로 읽기

Windows 강제 종료를 반복하면 프로필의 잔여 프로세스와 이전 종료 트리를 다시 확인한다. 직결 커넥터는 같은 Linux 계정에 저장된 TC 경로를 Agent Monitor 미실행 시에도 조회한다. RQ-71/81 · T-271/302 · REG-0132/0133. [수정 전 실패, 재시험 및 회사 확인 절차](../testing/runs/20261127-connector-recovery-and-offline-settings.md)

## 연결한 Linux 서버의 TC 경로 자동 표시

RQ-81 · T-302 · REG-0130. Windows 웹·Qt 커넥터는 현재 Linux 서버의 공통 설정을 자동으로 표시한다. 8771 연결과 설정 수신을 각각 확인한다. [재현·시험·회사 인수 범위](../testing/runs/20261127-connector-linux-settings.md)

수동 불러오기도 현재 Linux 서버의 설정을 조회한다. 대기 중인 직결 Manager와 기존 연결이 함께 있을 때 발생하던 재연결 안내를 수정했다. [REG-0131 시험 기록](../testing/runs/20261127-connector-linux-settings.md#수동-불러오기)

## Windows 프로세스 목록을 이용한 강제 종료

RQ-71 · T-271 · REG-0129. 실행 기록이 없어도 Windows CIM에서 이 프로필로 실행한 Python과 SSH를 찾아 종료한다. [회귀시험과 현지 검증 범위](../testing/runs/20261127-windows-process-discovery.md)

## Windows 커넥터 재시작과 기존 터널

RQ-71/77 · T-271/292 · REG-0128. 시작 전 같은 identity가 응답하면 이전 주 SSH의 기록에 따라 복구 안내를 표시한다. 강제 종료는 프로필의 프로세스 세대를 확인하고 Linux 포트 상태를 별도로 보고한다. [재현과 회사 확인 범위](../testing/runs/20261127-connector-orphan-stop.md)

## Windows 보드 커넥터 SSH 확인

RQ-77 · T-292. Manager는 최대 60초 동안 단발 SSH 요청으로 Linux 포트의 identity를 확인한다. 확인 대기 중에도 주 SSH를 유지한다. [로컬 검증과 회사 인수 조건](../testing/runs/20261127-ssh-identity-probe.md)

## Windows 커넥터 강제 종료 복구

구버전에서 GUI 시작이나 상태 조회가 실패해도 PowerShell에서 [복구 스크립트](../../deliveries/connector-recovery/stop-board-connector.py)로 현재 설치본의 실행 작업을 중단할 수 있다. [종료 결과와 재시도](../gui_test/FORCE_STOP.md) · [검증 기록](../testing/runs/20261124-connector-auto-cleanup.md)

## 회사 CLI 제한망 운영과 퓨징 인수

RQ-85 · T-320. 회사 검토 기준 `9f91123`에서 요청한 CLI 인자, 감시, 퓨징 명세, 프로젝트 조회, 선택 export 및 서명 검증을 구현했다. [PORT-018](../porting/PORT-018.md) · [로컬 시험 기록](../testing/runs/20261124-plugin-company-cli.md)

## 2026-11-24 · Test 현황의 Windows 실행기 연결 판정

RQ-53 · REG-0122. Test 현황의 모듈 TC 조회는 등록된 Windows 실행기의 연결 상태를 확인한다. T-319 로컬 HTTP 시험에서 연결 시 Ethernet TC 두 개가 표시 대상에 포함됐고, 미등록 또는 콘솔 수신 전에는 미연결 사유와 빈 목록을 반환했다. 회사 Windows/SSH 인수는 NOT_RUN이다. [실행 기록](../testing/runs/20261124-module-tc-readiness.md)

## 2026-11-24 · 회사 플러그인 직결 인수 계약

RQ-84 · T-311~318. 별도 설계 세션에서 회사 일곱 항목의 인수 조건을 검토한 뒤 새 구현 세션에 인계했다. 직결 Host의 접수·재생과 배타 점유, Linux CLI 출력·내보내기·퓨징 선택, 모듈 게시·감시 소유권, Mock 시험과 릴리스 해시 검증을 다룬다. [설계](../design/COMPANY_CONNECTOR_DELIVERY_CONTRACT.md) · [PORT-017과 사용법](../porting/PORT-017.md) · [실행 기록](../testing/runs/20261124-company-connector-contract.md)

## 2026-11-23 · 웹 보드 커넥터 퓨징 설정

RQ-83/T-309. 대시보드 보드 커넥터 탭에서 퓨징 설정을 기본으로 펼치고 Windows 웹 공통 설정에 BAT·프로파일·이미지 허용 폴더를 표시한다. 명시적 직결 퓨징의 누락값은 기존 공통 설정에서 보완한다. [로컬 검증·잔여 실패·회사 인수 범위](../testing/runs/20261123-fusing-settings.md)

## 2026-11-22 · 웹 보드 커넥터 찾아보기와 TC 경로

REG-0117/0118. 찾아보기 대기·실패 안내와 Monitor 연결 시 Windows TC 목록 자동 갱신을 수정했다. 실제 Windows 대화상자와 회사 SSH 인수는 NOT_RUN이다. [수정과 재시험](../testing/runs/20261129-picker-catalog.md).

## 2026-11-22 · Windows 커넥터 연결 프로필

RQ-82·T-306/307. `connect profile`로 Linux SSH 접속 정보를 저장하면 `connect export --output`가 기존 Windows bootstrap에 채운다. 현재 플러그인 커넥터 포트를 기본으로 쓰며 기존 명시 내보내기를 유지한다. 로컬 T-306 PASS 및 별도 Codex 코드 리뷰 APPROVED. 회사 시작 훅과 실제 Windows 첫 실행은 T-307 NOT_RUN이다. [사용·회사 접점](../porting/PORT-015.md), [시험·리뷰](../testing/runs/20261122-connector-ssh-profile.md).

## 2026-11-19 · 직결 보드 커넥터 · 자율 실행 묶음 · 양방향 연결 진단 · 직접 프록시

RQ-77~81·D-83·T-291~305·PORT-013. [직결 상세 설계](../design/DIRECT_CONNECTOR_ARCHITECTURE.md) Unit 1~6을 로컬 구현했다. Windows `Host`+`SSH -R`(`LogLevel=VERBOSE` 바인드 검증, `Host`·`SSH` 수명 분리, DPAPI `manager-bridge`), Linux `shared-settings.db`(`recovery.py` 호환), `executions.db` `ConnectorRunExecutor`·`fail-stop-analysis-v1` 래치·`RETRY`/`REPREPARE`·`UNKNOWN` 복구, 플러그인 `DirectConnectorClient`·`manage.py prepare-env`, `Agent Monitor` `DirectConnectorProxy`(`OFFLINE_CACHED`·스코프/CSRF 보안), Web/Qt/Preview/React UI를 구현했다. 로컬 검증 427 PASS/20 SKIP + D-82/D-79/오케스트레이션 212 PASS. macOS 샌드박스 내 `node`/`npm` 미설치로 React UI 빌드는 미실행이며 실장비 `T-305` `NOT_RUN`, 별도 독립 Hydrogen 리뷰 `NOT_REVIEWED`다. [구현 기록](../testing/runs/20261119-direct-connector-implementation.md).

## 2026-11-19 · `.omo` CLI 메타데이터 제외 처리

RQ-13/37·T-92/98/100·REG-0116. 회사 테스트 중 코드 구현(`code`) 단계에서 생성되는 `.omo` 폴더/파일 때문에 단계 해시·관찰 및 리뷰 검증이 실패하던 경로를 수정했다. `workspace_revision`·`_file_observations`·`inventory.VCS`·`resolve_source_revision`·`delivery.EXCLUDE` 및 `.gitignore`에서 `.omo`를 제외하고 프롬프트에 CLI 메타데이터 무시 지침을 추가했다. [검증 기록](../testing/runs/20261119-omo-ignore.md).

## 2026-11-18 · Jira 화면 정리·플러그인 모듈 선택·시작 자동 검사

RQ-75/76·D-82·T-288~290. Jira 설정/검토 탭을 제거하고 플러그인 영속 후보 게시 API·모듈 콤보박스·시작 내부 서버 검사/차단 사유/중복 방지를 구현했다. 기존 선택/job/Jira 기록과 실행 게이트를 보존한다. 새 DB schema·의존성 없음. [검증·미완료](../testing/runs/20261118-dashboard-workflow.md), [회사 callback·이식](../porting/PORT-012.md). 실제 회사 T-290·독립 Claude 리뷰는 NOT_RUN/NOT_REVIEWED다.

## 2026-11-18 · 보드 커넥터 탭 설명 정리

RQ-70 화면 후속. 탭 소개·PuTTY 동작·경로 출처·명령 처리·자동 COM 공유의 상시 설명과 공통 설정의 공유 구조 문구를 제거했다. 연결 조치·오래된 상태·오류·충돌 표시는 유지한다. DB·API 변경 없음. 검증·적용은 [이번 기록](../testing/runs/20261118-connector-copy.md)을 따른다.

## 2026-11-18 · 웹 커넥터 좌우 패널

RQ-63/73·D-81·T-287. 웹 화면의 보드 사이드바를 연결 단계 아래 가로 신호등 줄로 옮기고 좌측 TC/우측 로그의 조절 가능한 패널로 변경했다. 기본30:70·브라우저 로컬 비율 유지·독립 스크롤·조회용 검색/필터를 제공한다. 직접 관련 브라우저8개 확인(일괄7 PASS·로그 단독 재검증1 PASS), JS 구문·문서 검사 PASS다. 대량 목록 overflow·좁은 창 겹침 수정과 일괄 로그 타이밍 실패 이력은 [실행 기록](../testing/runs/20261118-connector-split.md)에 보존한다. 기존 미커밋 WIP·Qt/미러·DB/API·실행 정책을 보존한다. 실제 회사/Windows 인수 NOT_RUN, 독립 Claude 리뷰 NOT_REVIEWED. 코드 고정 커밋 `2609d394660f7cab9acee49baa8e3c844a4318b1`. 게시·재실행 상태는 [게시 기록](../testing/runs/20261118-connector-split-publication.md)을 따른다.

## 2026-11-18 · TC 목록 전달 누락 반영

RQ-73/D-79/T-280~281·T-284. 테스트 스크립트 목록·보드별 상태를 최신 플러그인 소유 전달에 포함한다. 폴더/ZIP의 실제 import·preview 데이터·view·빌드 UI를 함께 검증하며 metadata 오류는 TC 영역만 stale로 격리한다. 기본 timeout600과 별도 WIP를 보존한다. Python288 PASS·Chromium16+18 PASS·양UI build PASS, 별도 Astra high TC/접점 코드 리뷰 APPROVED다. [현재 시험·리뷰·전달 근거](../testing/runs/20261118-tc-list-delivery.md), [업데이트·PORT](../porting/PORT-011.md). 실제 회사/장비 T-281 NOT_RUN.

## 2026-11-18 · 플러그인 독립 전달·설정 공유

RQ-74/D-80. [PORT-011](../porting/PORT-011.md)에 plugin Git 소유·회사 dashboard Git 중복 소스 제거와 외부 공유 설정·같은 runtime 보존을 반영했다. PluginSession/명령 parser·CLI/전체 전달 폴더·동봉 GUI source·최초 bootstrap 재사용·안전한 Host/SSH restart를 구현했다. 영향 Python320 PASS/Windows20 SKIP·Chromium15+16 PASS·두 UI build PASS·별도 Astra high 코드/계약 리뷰 APPROVED다. 회사 Git 이동·실제 Windows/장비 T-286은 NOT_RUN이다. [실행·최종 판정](../testing/runs/20261118-plugin-portable.md).

## 2026-11-17 · 플러그인 사용자 명령 설계 전달

RQ-60/67/69/70의 회사 명령 접점을 [PORT-011](../porting/PORT-011.md)에 정리했다. 사용자 확정 CONNECT 연결 준비 알림·설정 상호 갱신과 별도 세션 리뷰를 반영한다. 문서 전용 변경이며 기존 API 외 slash 등록·감시/알림 adapter 미구현, CMD-A01~08/회사 인수 NOT_RUN이다. [검토·문서 검사](../testing/runs/20261117-plugin-command-porting.md).

## 2026-11-17 · 새 작업의 구현 도구 기본값 누락 보완

RQ-12/72·D-78·T-274 후속. 새 작업에서도 코드 구현 단계에 OpenCode가 표시된다는 회사 보고를 받았다. 로컬 재현에서 일반 API의 Settings.get 경로는 Claude/Sonnet이지만, 플러그인이 이전 형식의 dict를 Engine.create에 직접 전달하면 기본값 없이 고정되어 OpenCode가 선택됐다. 회사가 같은 경로를 사용하는지는 확인되지 않았다.

새 작업의 prepare_job_profile에서 구현 도구·모델 기본값을 적용한 뒤 환경 확인·capability·fingerprint를 고정한다. 명시 OpenCode/모델 선택과 기존 job/재전달 결과는 유지한다. [수정·시험](../testing/runs/20261117-new-job-tool-default.md), [회사 전달](../porting/PORT-010.md#새-작업-직접-생성-기본값-보완).

## 2026-11-17 · 서버 포트 명령줄 옵션

RQ-65/T-232. GUI 실행기에 `--server-port`/`--remote-dashboard-port`를 추가했다. 명시 값 저장·GUI 반영·기본값/저장값 유지·JSON 우선순위·실행 중 변경 차단·이전 Manager 안내를 검증한다. [시험·리뷰](../testing/runs/20261117-connector-server-port.md), [플러그인·Agent Monitor·Windows 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md#2026-11-17--커넥터-실행-시-서버-포트-지정).


## 2026-11-17 · 멀티플렉서 자동 적용

RQ-66/D-70 후속/T-273/REG-0104. 실제 보드 COM 선택 후 기존 프로파일도 안전한 시점에 proxy로 전환하고 TC의 기존 serial 호출을 자동 연결한다. 통신 방식·RX 입력과 공통 모듈 import 변경 요구를 제거했다. 설정·실행 기록은 보존하며 별도 Python/네이티브 프로세스는 자동 변환 대상이 아니다. Python 295 PASS/11 SKIP, 브라우저 31 PASS, 두 UI 빌드를 확인했다. [검증·리뷰·미실행 범위](../testing/runs/20261117-automatic-serial.md), [플러그인·Agent Monitor·Windows 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md), [PORT-009](../porting/PORT-009.md#2026-11-17--자동-멀티플렉서).
2026-11-17 RQ-61/63/65/67/71·T-270~272·REG-0102/0103. 보드 커넥터의 전체 소스 받기·루트 CMD·고급 CLI/과거 EXE 안내와 스크립트/새 CLI 출력명을 정리했다. 명시적 Linux/Windows 강제 종료·생성 세대 확인·부분 종료 pending/start barrier와 플러그인 상태/설정 기준 안내를 추가했다. 기존 설정·DB·API·제한시간 WIP와 동시 진행 중인 다른 변경은 보존한다. BAT 인용 수정 후 관련 회귀625 PASS/32 SKIP/기존 Mac 제약1 DESELECTED, 문서 검사와 Astra 최초·통합·BAT delta 독립 리뷰 APPROVED다. 앞선 광역의 Mac 기존 실패 기록은 보존한다. 코드·시험 기준은 `b6f1c30fb0ba8a3a13d1b16544fd8c0c0254a0f7`이며 Windows BAT/CMD 계약 T-279는 CI PASS이며 회사/네이티브 T-272·새 ZIP 인수는 NOT_RUN. [실행·제약](../testing/runs/20261117-connector-cleanup.md), [Astra 독립 리뷰](../testing/runs/20261117-connector-cleanup-review.md).


2026-11-16 RQ-68 / T-254 / REG-0101. 소스 갱신 후 기존 설치본 재사용을 안내하고 `run.sh restart`의 UI 빌드·설치·종료 확인·새 버전 시작 경로를 추가했다. [검증·제약](../testing/runs/20261116-monitor-restart.md), [회사 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md).


2026-11-16 RQ-13·RQ-37 / D-76. 제품 실행 도구를 Claude/OpenCode로 정리하고 모든 코드 리뷰를 Claude 별도 세션으로 변경했다. [구현·검증·제약](../testing/runs/20261116-claude-review.md), [플러그인 전달 요청](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md).

## 2026-11-16 · BSP 기록으로 남는 reset 차단 수정

RQ-68/T-254/REG-0100. TC 취소 이후에도 최종 검토가 없는 BSP 작업이 일반 stop을 막는 오류를 직전 게시 버전에서 재현했다. reset에서 모든 runtime DB writer 잠금으로 신규 실행 claim을 차단하고 종료 근거를 확인한 BSP 기록을 백업·정리한 뒤 일반 stop과 오프라인 초기화를 이어간다. 부분 commit/백업 기록 실패 재시도와 신규 claim 경합을 검증한다. [증거](../testing/runs/20261116-reset-bsp.md), [담당별 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 회사 인수는 NOT_RUN이다.


## 2026-11-16 · 실행 중 서비스의 reset 차단 수정

RQ-68/T-254/REG-0099. 이전 reset 시험은 일반 stop의 미완료 작업 보류를 수용했고 실행 중 PAUSED 세션의 초기화 완료를 검증하지 않았다. 기존 취소 API를 통한 백업→취소·예약 해제→서비스 종료→초기화로 보완했다. 같은 DB를 공유하는 live/legacy 경로의 중복 취소와 기본 생성되는 demo-dashboard.db도 처리한다. [수정 전 재현·현재 검증](../testing/runs/20261116-reset-live.md), [담당별 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 회사 실환경 인수는 NOT_RUN이다.


## 2026-11-16 · 설정 유지 일괄 초기화

RQ-68/T-254. 사용자 선택에 따라 Agent Monitor의 설정을 유지하고 세션·시험 기록·예약을 자동 백업 후 비우는 `bash run.sh reset`을 추가했다. DB별 transaction, 중단 재시도, 초기화 중 start/install/serve 차단을 적용했다. 실행 중 서비스는 기존 안전 종료 절차를 요청하며 미완료/종료 불명 작업은 보류한다. [검증](../testing/runs/20261116-runtime-reset.md), [플러그인·Agent Monitor 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 실제 회사 인수는 NOT_RUN이다.


## 2026-11-16 · 일시정지 예약 유지 이관

RQ-68/T-254/REG-0098. 하드웨어 PAUSED 세션 1개·예약 자원 2개가 최초 설치를 막는 경우를 재현했다. 소유권·종료 근거·플래싱 상태가 검증된 예약은 백업 후 그대로 이관하도록 수정했다. [검증](../testing/runs/20261116-paused-adoption.md), [회사 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md), [PORT-007](../porting/PORT-007.md). 실제 회사 runtime 이관은 NOT_RUN이다.


## 2026-11-16 · 한 명령 runtime 진단

RQ-68/T-254/REG-0097. 회사에서 긴 Python 진단문을 입력하던 절차를 `bash run.sh doctor`로 통합했다. 최초 이관 보류 시에도 예약 소유 세션 상태·자원 수·실행 방식·종료 미확인 건수를 자동 표시한다. [검증](../testing/runs/20261116-runtime-doctor.md), [담당별 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 회사 예약의 실제 해제·이관은 미검증이다.


## 2026-11-16 · Agent Monitor 설치 대기 표시

RQ-68/T-254/REG-0096. `run.sh`가 Python 패키지를 설치하는 동안 화면에 진행 안내가 없던 경로를 보완했다. stderr에 단계·로그 위치·10초 간격 경과 시간·실패/중단을 표시하고 stdout JSON을 보존한다. 회사 네트워크의 실제 대기 원인은 미확정이다. [실행 기록](../testing/runs/20261116-monitor-install-progress.md), [플러그인·Agent Monitor 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md).


## 2026-11-16 · Linux UI 빌드 진행 표시

RQ-44/T-126/REG-0095. `build-ui.sh`의 무출력 설치 대기를 확인할 수 있도록 시작·도구 버전·설치·빌드·실패 단계를 표시한다. 대상 선택과 설치 생략·오류 종료를 검증하고 두 UI를 격리 checkout에서 실제 빌드했다. 회사 Linux 네트워크 대기의 원인은 미확정이다. [실행 기록](../testing/runs/20261116-build-progress.md).


## 2026-11-16 · Claude 2.1.317 환경 점검

RQ-37/T-97/REG-0094. 공식 CLI의 숨김 `--max-turns`로 발생하는 UNSUPPORTED를 재현하고 무추론 값 누락 검사로 보완했다. 미확인 옵션·버전 진단과 환경설정 API 회귀를 추가했다. [실행 기록](../testing/runs/20261116-claude-probe.md), [사용 안내](../agents/ENVIRONMENT_AND_BRIDGES.md#claude-21317-환경-점검-오류), [플러그인·Agent Monitor 적용 요청](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 회사 Linux 재검증과 실제 모델 실행은 NOT_RUN이다.


## 2026-11-15 · 추가 문서 게시·브랜치 정리

[Test 현황 후속 설계](../design/TEST_TIMEOUT_SYNC_PLAN.md)를 게시한다. 기본120초·제품 Mock 제거·Preflight 버튼 제거·공통 설정 갱신은 설계 방향이며 제품 구현 완료가 아니다. 로컬의 미검증 부분 코드 7개는 이번 게시에서 제외한다. 현재 배포 제품은 아래 미러 구현 기준을 유지한다. [추가 확인 기록](../testing/runs/20261115-main-cleanup.md), [플러그인 전달 구분](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md).

## 2026-11-15 · 보드 커넥터 미러 RQ-70/D-75

Windows 수동 실행 커넥터의 상태·로그·설정과 실제 명령 결과를 Agent Monitor 탭에 연결했다. 기존 플러그인 공통 API·단일 Worker를 유지하며 TC 배타·동시 편집·결과 불명·비공개 설정 보존을 검증했다. 현재 Python 924 PASS, Chromium 27 PASS, 두 UI build PASS. 별도 Astra xhigh 독립 리뷰 APPROVED·199 PASS이며 문서 검사도 PASS다. [실행 기록](../testing/runs/20261115-connector-mirror.md)·[독립 리뷰](../testing/runs/20261115-connector-mirror-review.md)·[담당별 전달 요청](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 코드 기준 `c4d7664653a2ae884736e9b9824908f899b771b0`; 실제 회사 T-269 NOT_RUN. 기존 별도 세션의 게시된 간략 커넥터 화면을 보존한다.

2026-11-15 커넥터 UI 게시: `bb803c3846a554acc39a9272beb466814429b286`. 상태등 행의 설정·전원, 일반 안내 제거, 아이콘/목록 요약, 설정 복귀/초안/초점과 시험 중 상태등 효과를 포함한다. 동일 커밋 격리 Chromium15 PASS·문서 검사 PASS. 다른 제한시간/Mock WIP는 포함하지 않았다. [전달 요청](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md), [검증](../testing/runs/20261115-connector-navigation.md).

2026-11-14 최신 커넥터 게시: `916676d5f46df9050be2c149f0798b273466bd39`. PuTTY 입력 자동 취득/반환·REG-0092 재시도·로그 탭/메시지/연결 서버 표시를 포함한다. Python95/Chromium15 PASS, P2 수정 범위 Astra APPROVED(전체 최신 통합 독립 재실행 아님). 실제 Windows/회사 인수는 별도다. [전달 요청문](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md), [시험/리뷰 범위](../testing/runs/20261114-connector-putty.md).

## RQ-69 게시 기준 · 2026-11-14

코드·시험 고정 커밋은 `bfb7a21075d2bc7f44f414e087179720cdd3dd5c`다. 플러그인 담당자는 [전달 요청서](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md)의 플러그인 항목, Agent Monitor 담당자는 대시보드·Linux 서버 항목과 PORT-007을 적용한다. 관련 Python 1145 PASS/19 SKIP, Chromium 6 PASS 및 독립 리뷰 APPROVED에 더해 게시할 index 복사본에서 핵심 144 PASS와 문서 검사를 다시 확인했다. 작업 중인 별도 세션의 PuTTY/화면 수정은 포함하지 않고 로컬에 보존한다. 아래 미게시 표현은 당시 검증 이력이다. 실제 회사/장비 인수와 Mac native endpoint 제약은 기존 기록을 유지한다.

## 2026-11-14 RQ-69 · 전체 흐름 재검토

초기 SSH handoff·프로파일 생성·요청별 identity·단독 화면 scope·플래싱 분석 근거·콘솔 freshness 누락을 발견해 보완했다. 최종 관련 Python 1145 PASS/19 SKIP, 브라우저 6 PASS, 독립 Astra/xhigh 144 PASS·APPROVED다. macOS에서 실행 불가한 기존 native endpoint 시험 18 FAIL은 별도 기록하고 실제 Windows/Linux 재시험 대상으로 남긴다. 기존 '회사 확인만 남음' 표현은 공통 누락을 놓쳤으므로 [전체 리뷰](../testing/runs/20261114-plugin-flow-audit.md)와 [현재 구현/검증](../testing/runs/20261114-plugin-flow-implementation.md)을 우선한다. 현재 작업 트리이며 새 게시 커밋은 없다. 사용자 UI 수정·실행 데이터는 보존한다.

2026-11-14 커넥터 후속 게시 기준: `5ca4d8df925fbb329048322f4e7635b575265110`. preview 기동 오류와 간략 화면·전원 버튼·상태 tooltip을 반영했다. 현재 파일 web36 PASS/Chromium14 PASS, 문서 검사 PASS. [근거](../testing/runs/20261114-connector-compact-ui.md). 아래 미커밋 상태는 이전 기록이다.


## 2026-11-14 최신 · RQ-68/D-72

회사 접점을 제외한 잔여 기능을 구현했다. 기존 Worker의 분석 실행, BSP 모듈 재실행 조건 재수락, Linux/Windows 캐시 자동 정리, 공개 의존성 준비·runtime 검사/이관/롤백·release 정리, 공통 저장 공간 UI와 커넥터 로그/보드 설정 탭을 포함한다. 최종 로컬 Python **1009 PASS / 24 SKIP**, Chromium **13+6 PASS**, 두 UI 빌드 PASS. 별도 Astra/xhigh 코드 리뷰 APPROVED, 검토 범위 미해결 P1/P2 없음. [실행 근거](../testing/runs/20261114-remaining-implementation.md), [독립 리뷰 판정](../testing/runs/20261114-remaining-code-review.md), [사용·플러그인 안내](../agents/PLUGIN_CONTROL_API.md).

기본 분석은 진단 후 HOLD다. 회사 분석·검증 프로그램과 ACON 매핑, 실제 Windows/Linux 설치·SSH·장비 인수 T-256은 NOT_RUN이다. 구현·시험 고정 커밋은 `475e285cc35765b29470348b581194aa03c47677`다. 사용자의 후속 지시로 커밋·푸시를 진행한다. 새 EXE·배포 ZIP·사용자 runtime 정리는 수행하지 않았다. 아래는 이전 단계의 근거다.


## 2026-11-14 현재 작업 · RQ-67/D-71

플러그인 중심 공통 설정·600초 fallback·실패 latch/분석 outbox·검증 후 재실행·복사 가능한 전체 Agent Monitor 설치 관리·스크립트 중복/명명 정리를 구현했다. 요구사항 Astra/xhigh 리뷰 APPROVED. 코드 리뷰와 runtime 후속 리뷰 APPROVED, 최종 집중 회귀·브라우저·빌드 PASS이며 [최신 실행 기록](../testing/runs/20261114-plugin-centric-implementation.md)에 근거를 모은다. 실제 회사 분석/조치 adapter·ACON·Linux/Windows 장비 인수는 NOT_RUN이다. 미커밋 작업 트리이며 게시하지 않았다. 아래는 이전 확인 이력이다.


확인일: 2026-11-07. 확인 기준 커밋: `1cd6ce8` (이 문서 변경 전). 이 요약은 실행 증거를 대체하지 않는다.

| 영역 | 현재 상태와 근거 |
|---|---|
| 공통 BSP·조정 | 로컬 구현·모의 검증 단계. v1 기본, v2·조정은 새 job opt-in. [운영 안내](../agents/ORCHESTRATION_V2_OPERATIONS.md), [검증](../testing/runs/20261106-orchestration-v2.md) |
| GUI host·이식 | 로컬 검증 및 독립 리뷰 근거가 있다. 회사 인수 T-190은 NOT_RUN. [PORT-004](../porting/PORT-004.md), [병합 검증](../testing/runs/20261106-portability-merge.md) |
| BSP 플러그인 RQ-60 | 로컬 구현·모의 검증. T-208 Linux 설치·복원 및 T-209 회사 인수 NOT_RUN. [기록](../testing/runs/20261107-bsp-upgrade-integration.md) |
| TEST BOARD CONNECTOR RQ-61 | T-210~216 로컬 PASS, 회사 SSH·COM·장비 인수 T-217 NOT_RUN. [기록](../testing/runs/20261107-editable-windows-runner.md) |
| TEST BOARD CONNECTOR RQ-62 · 2026-11-12 후속 | 설정 경로/serial 자동 탐색·공통 입력 및 플러그인 안내; 집중 모의 62 PASS. 기존 회귀의 환경/시험 결함은 별도 기록. EXE ZIP·체크섬 제거·신규 EXE 생성 없음. 독립 리뷰 NOT_REVIEWED, 회사 T-221 NOT_RUN. [기록](../testing/runs/20261112-runner-setup.md) |
| 외부 인수 | 실제 Linux·모델·장비·사내 Jira 및 회사 환경 검증은 각 실행 증거가 필요하다. 운영 baseline은 [NONE](../testing/BASELINE.md). |

기능별 상태와 미완료는 해당 [PORT](../porting/README.md), [시험 결과](../testing/TEST_RESULTS.csv), [누적 진행 기록](WORK_STATUS.md)과 실행 기록을 확인한다. 과거 PASS를 현재 코드의 검증으로 재사용하지 않는다.

## 2026-11-12 보드 커넥터 GUI 후속

RQ-63/D-67: 독립 Qt GUI와 같은 Mac preview, 공통 registry/보드 자동 표시, RX 콘솔·중앙 오류 cursor를 소스 구현했다. 기존 timeout/영구 삭제 WIP와 연계하고 고정 snapshot/Run pin/배타를 보존한다. 로컬 모의·Qt·브라우저 검증을 마쳤으며 [실행 기록](../testing/runs/20261112-board-connector-gui.md)을 따른다. 회사 T-228 NOT_RUN, 새 EXE/전달 ZIP 없음. 후속 사용자 지시로 커밋·게시를 진행하며 고정 대상은 PORT-009를 따른다. [PORT-009](../porting/PORT-009.md).

최종 근거: 광역605 PASS/간헐적 Mac killpg 1 FAIL 후 관련 집중53 PASS, 브라우저13 PASS, 양 UI build PASS. 전체 단일 실행 PASS나 실제 Windows/회사 통과로 표현하지 않는다. Astra는 [잔여 4건 코드 수정](../testing/runs/20261112-board-connector-code-review.md) 범위만 APPROVED다.

게시 전 재검증: 동일 광역 Python **606 PASS**, Chrome **13 PASS**, 양 UI build 및 최신 Qt 로그 4탭 검사 PASS. 이전 실패는 이력으로 보존하며 네이티브 앱 클릭 자동화는 도구 접근 거절로 BLOCKED다.

## 2026-11-13 · 경로 읽기 전용 표시

커넥터 연결 탭에 서버 선택/실행 원본과 Windows 작업 폴더 표시를 추가했다. 요청 전·이전 실행·단절을 구분한다. 경로 표시 제품 커밋은 `9fa5a0f88a8b26d333be3906cf3d63fa767d570d`이며 CI 복구 변경을 보존해 통합했다. RQ-63/T-229, [검증 기록](../testing/runs/20261113-board-connector-paths.md). 실제 Windows·회사 인수 NOT_RUN.

## 2026-11-13 연결 토큰 제거

RQ-64/D-68: Runner·등록·플러그인 공유 토큰 설정과 확인을 제거했다. SSH·loopback·실행 소유권은 유지한다. T-230 최종 집중 259 PASS / Windows 전용 10 SKIP. 광역 Mac 프로세스 identity 시험 제약과 최초 실패는 [실행 기록](../testing/runs/20261113-tokenless-connections.md)에 남겼다. 회사 T-231 NOT_RUN, 독립 리뷰 NOT_REVIEWED. 제품·시험 변경을 `929158f672a5a155d00b89ca679cf775ea3744b3`로 게시했다. 자동 설치 구현은 방향 재정리 요청에 따라 계속 보류한다.

## 2026-11-13 보드 커넥터 설치·실행 단일화

RQ-65/D-69: 루트 `board-connector.cmd`로 최초 준비·조건부 설치·GUI 실행을 통일하고 중복 3개를 제거했다. 로컬 T-232 220 PASS / Windows 12 SKIP. Windows CMD·실제 최초 설치·오프라인 재사용 T-233 PASS. Windows 636 PASS/4 SKIP, Linux 1444 PASS/20 SKIP, 브라우저 60+18 PASS. 실제 회사 T-234 NOT_RUN. [실행 기록](../testing/runs/20261113-connector-launcher.md). 사용자 지시로 PR #20을 main `ad16eaac5c6837b85e73aea52864ce9b101170f1`에 병합·게시했다.

## 2026-11-13 · Python 3.13 호환

RQ-65/D-69/T-235/REG-0083: CMD와 준비 코드의 Python 3.13 지원·우선 선택, 다른 minor 환경 재사용 방지, 누락 소스 안내를 반영했다. 로컬 Python 3.11 회귀 64 PASS/Windows 5 SKIP, Windows CPython 3.13 wheel 해석·다운로드 PASS. 제품 `1447c207515f828dcf925075625b6f0f7c3a6d60`을 main에 병합했다. 실제 Windows 3.13.17 CI 644 PASS/4 SKIP·최초 설치/오프라인 재실행 PASS. Linux 1451 PASS/21 SKIP·브라우저 60+18 PASS. [실행 기록](../testing/runs/20261113-connector-python313.md). 회사 Z:·GUI·SSH·장비 T-234 NOT_RUN.

## 2026-11-13 · RQ-66 포트 멀티플렉서·GUI

물리 COM 단독 소유, TC 공통 Serial 어댑터 자동 제공, PuTTY Raw 조회/명시 수동 제어, 기존 FlashService·ConsoleObserver 내부 구독, 보드 선택과 변경분 GUI 렌더링을 구현했다. 기존 프로파일은 native 유지, 새 GUI 설정은 proxy 기본이다. DB·새 의존성 변경 없음. 사용자 구현·커밋·푸시 승인. [실행 기록](../testing/runs/20261113-connector-multiplexer.md)에 로컬/Windows CI와 회사 T-239 NOT_RUN을 구분한다. ADB USB 프록시와 실제 회사 적용은 이번 완료에 포함하지 않는다.

RQ-66 게시 후속: 제품 `dc2f855cf7e24638763bea7c2696673d4d407a02`을 PR #22로 main `e963c966b0c37f9e1d5ac8f6b8fdb1e0326f5980`에 병합했다. Windows Python 3.13 회귀 655 PASS/4 SKIP, 최초 설치·오프라인 재실행 PASS. Linux Python 1462 PASS/21 SKIP, 대시보드 브라우저 60 PASS와 standalone 브라우저 18 PASS. Windows 3.12 독립 빌드·오프라인 설치·실행은 PowerShell/pwsh 모두 PASS. 회사 UART·TC·SSH/PuTTY T-239는 NOT_RUN이다.

## 2026-11-14 · Agent Monitor 플러그인 중심 설계 협의

사용자는 운영 중심을 플러그인으로 옮기고 기능별 절차를 확인한 뒤 인터페이스를 하나씩 협의하도록 요청했다. 제품명 Agent Monitor, 설명 bsp-os-upgrade를 확정했다. [협의 문서](../design/PLUGIN_CENTRIC_INTERFACE_PLAN.md)에 확정 방향과 제안을 분리했으며 F01 서비스 준비·접속부터 사용자 확인 대기다. 코드·DB·설정 변경과 구현·게시 없음. 제품시험 NOT_RUN / 독립 리뷰 NOT_REVIEWED. [문서 작업 기록](../testing/runs/20261114-plugin-centric-design.md).

F01 후속: 사용자가 설치 후 최소 개입과 필요한 구성 요소·의존성의 일괄 자동 준비를 확정했다. [협의 문서](../design/PLUGIN_CENTRIC_INTERFACE_PLAN.md)에 반영하고 설치/준비/조회 인터페이스 제안을 추가했다. 플러그인 종료 시 작업 수명은 F01-Q2로 확인 대기다. 자동 설치의 구현·실제 실행은 아직 하지 않았다.

F01/F07 후속: 사용자가 플러그인 창 종료 후 TC 지속과 TC당 기본 600초를 확정했다. 제한시간은 플러그인·Agent Monitor·설정 파일에서 수정한다. [협의 문서](../design/PLUGIN_CENTRIC_INTERFACE_PLAN.md)에 현재 10초 fallback/DB 설정과의 차이, 보드 단절·무응답·종료 불명 구분을 기록했다. 같은 보드의 후속 TC 보류는 F07-Q1 제안으로 확인 대기다. 제품 코드는 변경하지 않았다.

F07-Q1 후속: 사용자는 TC 하나가 실패하면 나머지 TC를 수행하지 않고 플러그인에서 분석하도록 확정했다. 앞선 같은 보드 보류·사용자 상태 확인 후 재실행 제안을 대체한다. [협의 문서](../design/PLUGIN_CENTRIC_INTERFACE_PLAN.md)에 후속 배정 차단, 실패/콘솔 로그 전달, 플러그인 부재 시 분석 요청 보관 절차를 제안했다. 분석 후 재실행·재개 조건과 병렬 실행 영향은 미확정이다. 제품 코드·DB 변경 및 실제 분석 실행은 없다.

F03/F04/F06 후속: 사용자가 이미지 준비·전송·fastboot·BAT·재부팅 확인·TC의 전체 흐름과 플러그인 중심의 사람 개입 없는 진행을 확정했다. Agent Monitor·ACON·보드 커넥터 상호 연동 및 커넥터에서도 공통 설정 변경을 반영했다. [협의 문서](../design/PLUGIN_CENTRIC_INTERFACE_PLAN.md)에 단일 실행 배정, 설정 변경/적용 상태 공유, Linux/Windows 경로 구분을 제안했다. ACON 실제 접점·동시 수정/실행 중 적용·분석 후 재실행 조건은 상세 확인 대상이다. 문서만 변경했으며 제품 구현·실제 설치/장비 실행·게시 없음.

2026-11-14 전달 안내 후속: PORT-007/009에 플러그인 중심 변경 범위·기존 고정 코드와의 차이·새 코드 커밋 미정·시험 NOT_RUN을 반영했다. 플러그인 담당자의 진입 문서는 BSP_UPGRADE_PLUGIN_REQUEST이며 최신 읽기 순서와 설계 검토 요청문을 추가했다. 사용자 추가 지시로 전체 요구사항 완성 후 별도 세션에서 effort를 한 단계 높인 독립 리뷰와 지적 반영을 예정했다. 전체 리뷰는 아직 NOT_RUN / NOT_REVIEWED이며 제품 코드·DB·설정·게시 변경 없음.

코드 재사용 전달 후속: 사용자는 플러그인에서 코드를 그대로 복사해 사용할 수 있도록 요구했다. 기존 PluginClient의 core/httpx 의존성과 소스 내보내기/headless staging을 확인하고, 의존 소스·설치 진입점·시험 동봉 및 원본 저장소 없는 폴더에서의 독립 검증을 설계·PORT-007·플러그인 요청서에 완료 조건으로 추가했다. Agent Monitor의 플러그인 설치/관리 관계와 상주 서비스·보드 커넥터의 별도 수명을 구분했다. 새 전달 검증 NOT_RUN, 제품 코드·배포물 변경 없음.


## 2026-11-14 · 보드 커넥터 웹 기본 화면·CMD 진단

사용자 지시에 따라 기본 진입을 browser로 전환하고 Qt는 `--ui qt` 호환 옵션으로 보존했다. 같은 Windows Manager/Host/COM 코어를 재사용하며 전용 브라우저 세션·CSRF·설정 revision/잠금·수집 시각 stale·Windows 경로 선택·공통 설정/로그 UI를 연결했다. CMD BC 진단/로컬 로그/Python override/읽기 전용 진단과 source/wheel/bundle 자산 연결을 포함한다. 새 DB 이전·커밋·게시·배포 ZIP 없음.

최신 통합 관련 회귀 241 PASS/20 Windows SKIP, Chromium 12 PASS. 첫 연속 조작 누락(REG-0087)과 Astra 리뷰 지적 네 건(REG-0088)을 수정해 재시험했다. 같은 폴더의 보드/로그 탭 추가도 보존하고 다중 COM 오류/ARIA 두 P2 delta를 보완해 Astra xhigh APPROVED를 받았다. storage/BC-29의 실제 동작은 이 GUI 승인 범위가 아니다. Astra xhigh는 web 단위 34건을 독립 PASS하고 최종 로그를 확인해 웹 기본 전환/수정 범위를 APPROVED했다. 사용량 제한 실패·CHANGES_REQUESTED 이력은 보존했다. 회사 CMD 원인(REG-0086)과 Z:/UNC·실제 Windows 파일 선택·SSH/COM/USB 인수 T-250 및 별도 public-tools 실제 설치는 NOT_RUN이다. 새 커밋·게시 없음. [시험·manifest](../testing/runs/20261114-connector-web.md), [리뷰 상태](../testing/runs/20261114-connector-web-review.md), [사용·오류 해결](../gui_test/TEST_BOARD_CONNECTOR_GUI.md), [회사 적용](../porting/PORT-009.md)을 따른다.


## 2026-11-14 · 실제 Mac 미리보기 기동 후속

사용자 요청으로 기본 --preview CLI와 native Chrome에서 모의 보드2대 연결을 확인했다. 최초 포트0 거부(REG-0090)를 유효 preview 포트/fallback으로 수정하고 신규 web 시험36 PASS를 확인했다. 기존 Windows 설정/COM/SSH는 사용하지 않았으며 실행 중인 미리보기는 임시 프로파일이다. 새 커밋·푸시 없음. [실행 기록](../testing/runs/20261114-connector-preview.md), [가이드](../gui_test/TEST_BOARD_CONNECTOR_GUI.md).


## 2026-11-14 · 보드 커넥터 간략 화면

사용자 피드백으로 보드 리스트 명칭/한 줄 목록·상태등·접힌 연결 안내·작은 접이식 로그를 반영하고 TC 로그와 UART/PuTTY의 의미를 구분했다. 기존 실행·수동 제어·DB/API는 유지한다. Chromium14 PASS, web36 PASS, 실행 중 Mac 모의 미리보기 갱신 확인. 회사 장비 인수는 NOT_RUN이며 이번 후속은 미커밋이다. [T-258 실행 기록](../testing/runs/20261114-connector-compact-ui.md).


## 2026-11-14 · 상태 설명·단일 전원·로그 상시 표시

사용자 피드백으로 Windows/SSH/서버/왕복의 작은 hover/focus 설명, 단일 연결 전원 버튼, 목록/상세 패널 높이 정렬을 반영했다. 로그 접기는 제거하고 항상 표시한다. 기존 상세 안내/경로만 접는다. 종료 안전 검사·stale 차단과 로그/편집 보존을 유지한다. [T-259 결과](../testing/runs/20261114-connector-status-help.md). 이번 후속은 미커밋이며 회사 인수와 구분한다.

2026-11-14 배치·제목 후속: 사용자 지시로 로그 → 소스/실행 경로 → 연결 상세 순서를 적용하고 중복 한글 제목·일반 소개 문장을 제거했다. 실행/DB/API 변경 없이 `5775661` 위 로컬 수정이다. [T-259 재검증](../testing/runs/20261114-connector-status-help.md#배치제목-후속).


## 2026-11-14 · PuTTY 입력 통합·로그 탭/메시지 정리

사용자 지시로 PuTTY 열기에서 입력 제어권을 취득하고 창 종료/실행 실패 시 해당 grant만 반환한다. 웹/Qt의 별도 수동 제어 버튼을 제거하고 TC/예약/UNKNOWN·stale 게이트를 유지한다. 메시지는 연결 단계 옆에서 줄바꿈하고 연결 서버를 보드 리스트에 표시한다. 로그 제목을 제거해 탭과 폴더 열기를 같은 행에 배치했다. RQ-63/66·D-74·[T-265/266 실행 기록](../testing/runs/20261114-connector-putty.md). 실제 Windows/장비 인수와 게시 상태는 해당 기록을 따른다.

D-74 리뷰 후속: REG-0092 반환 통신 오류를 같은 grant 재시도·반환 중 표시로 보완했다. 최종 Python95/Chromium15 PASS, Astra/xhigh는 이 P2 수정 범위에 한해 APPROVED(전체 최신 통합 독립 재실행 아님). [검증/미검토 범위](../testing/runs/20261114-connector-putty.md).

2026-11-15 로컬 배치 시안: PuTTY 열기를 선택 보드 이름 옆 작은 터미널 아이콘으로, 대수 요약을 보드 리스트 제목 오른쪽으로 옮겼다. 입력 제어/DB/API 변경 없이 공간을 줄이는 후속이다. 이번 시안은 미커밋이며 기존 게시 기준과 구분한다. [T-266 시험 기록](../testing/runs/20261115-connector-header.md).

2026-11-15 화면 이동 시안: 상단 보드 현황/환경설정 탭 줄을 제거하고 기본 보드 현황에서 전원 왼쪽 환경설정 버튼으로 이동한다. 기존 설정 폼과 초안을 유지하며 보드 현황 복귀/초점 이동을 제공한다. 다른 동시 작업은 보존하며 이번 후속은 미커밋이다. [T-266 기록](../testing/runs/20261115-connector-navigation.md).

2026-11-15 로컬 시안 후속: 환경설정을 톱니바퀴 아이콘으로 바꾸고 RUNNING 보드 상태등에 느린 점멸을 적용했다. 상태 변경 시 정지·OS 동작 줄이기 설정을 준수한다. 미커밋이며 실행/API/DB 변경은 없다. [T-266 검증](../testing/runs/20261115-connector-navigation.md).

2026-11-15 상단 정렬 후속: 설정·연결 전원 버튼을 상태등 행에 맞추고 일반 창 종료 안내와 중복 footer/toolbar를 제거했다. stale/소스 미준비 안내와 실제 연결/시험 수명은 유지한다. 사용자가 이번 커넥터 UI 변경의 커밋·푸시를 지시했으며 다른 기능 WIP는 제외한다. [최종 T-266 기록](../testing/runs/20261115-connector-navigation.md).

## 2026-11-17 · Sonnet 기본·전체 사용량/시간

RQ-12/72·D-78. 새 작업의 모델 기본을 Claude Sonnet으로 바꾸고 OpenCode 명시 선택·기존 고정 job을 보존한다. 전체/모듈/단계 요약과 ROUND별 토큰·비용·시간, TC 시도 시간을 작게 표시한다. [검증·미실행 범위](../testing/runs/20261117-sonnet-telemetry.md), [회사 전달](../porting/PORT-010.md). 실제 과금·Linux/회사 모델 인수는 T-276 NOT_RUN이다.

Windows 인용 수정은 REG-0111로 추적한다. 전체 CI의 기존 Linux7건·Windows10건 실패와 standalone 데모 실패는 남아 있으며 전체 green/배포 인수 판정은 아니다. 상세 비교는 위 실행 기록을 따른다.

## 2026-11-29 · 보존 브랜치의 플러그인 변경 통합

RQ-60/74/81 · T-302/310. 보존 브랜치의 개인 직결 플러그인 상태·실행 경로 표시와 HTTP 미리보기 선택을 현행 공유 모드 및 퓨징 입력 확인과 통합했다. 제품·시험 커밋 `f0196e7`. [재현과 회귀시험](../testing/runs/20261129-branch-integration.md).
