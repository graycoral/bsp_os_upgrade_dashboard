# 작업 진행 기록

## 2026-12-01 · 보드 콘솔 직접 연결과 선택형 포트 공유

RQ-63/66 · T-328 · REG-0158. 새 프로필은 커넥터가 COM을 직접 열어 보드 콘솔을 표시한다. 같은 장치 경로의 제거·복귀 후 콘솔 재수신, 기존 공유 프로필 보존, 웹·Qt 방식 변경과 ADB 단독 실행을 로컬에서 검증했다. [재현 및 시험](../testing/runs/20261201-console-mode.md)

## 2026-12-01 · 외부 점유 COM 반환 후 보드 자동 갱신

RQ-63/66 · T-327 · REG-0157. 시작 시 COM 열기 실패가 고정되는 결함을 재현했다. 보드별 최초 열기를 재시도하도록 수정하고 Host 조회, 별도 프로세스 점유·해제, 종료 중 재시도 취소와 브라우저 표시를 검증했다. [재현 및 재시험](../testing/runs/20261201-serial-release.md)

## 2026-11-30 · Windows Host 조회 연결 초기화

RQ-63/77 · T-258/291 · REG-0156. 로컬 Host 조회에서 단발성 TCP 연결 초기화를 처리하고, 반복 실패 시 확인할 API 경로와 개인 플러그인 보고 대기 사유를 표시한다. [재현과 현지 확인 항목](../testing/runs/20261130-host-status-recovery.md#연결-초기화와-플러그인-보고-대기)

## 2026-11-30 · 웹 커넥터 Host 상태 복구

RQ-63/77 · T-258/291 · REG-0153/0155. Host 신호등과 만료 경고 복구를 브라우저에서 확인했다. 자동 연결 준비가 실패하면 마지막 미충족 단계와 실제 확인된 포트를 표시한다. [재현 및 시험](../testing/runs/20261130-host-status-recovery.md)

## 2026-11-30 · Windows SSH 터널 소유권 복구

RQ-71 · T-271 · REG-0152. 일반 명령과 단독 스크립트의 종료 전 프로세스 조회, SSH 세대 확인과 잠금·PID 진단을 정비했다. [재현과 검증](../testing/runs/20261130-ssh-stop-parity.md)

## 2026-11-30 · PORT-022 복사형 전달과 이전 버전 정리

T-325/326 보완을 포함한 양쪽 설치 소스·독립 복구 도구·시험 근거를 최신 전달 폴더에 모았다. 이전 전달본 10개의 파일 목록을 고정 Git 이력과 대조한 뒤 현재 트리에서 정리하고 과거 검증 링크를 해당 커밋에 연결했다. [복사 위치 및 복구](../../deliveries/company-handoff-current/00_START_HERE.md) · [패키지 시험 기록](../testing/runs/20261130-port022-release.md)

## 2026-11-29 · 개인 퓨징 미리보기와 HTTP 다중 창 재검토 후속

독립 재검토에서 보고된 REG-0149~0151을 `ef7560e`에서 수정했다. 개인 직결은 런타임 단위로 확인하고, HTTP는 충돌한 선택의 명시 확인과 접수를 같은 세션 기록으로 보호한다. Windows 커넥터 가이드의 오류 조회도 cursor와 epoch를 함께 보관하도록 통일했다. [T-326 실행 기록과 현지 미검증 범위](../testing/runs/20261129-preview-followup.md)

## 2026-11-29 · 회사 플러그인 실패 케이스 검토 후속

기존 작업은 로컬 보존 브랜치에 기록하고 최신 main을 기준으로 네 결함을 수정했다. REG-0145~0148 · T-325. [재현 조건·원본 회귀·현지 미실행 범위](../testing/runs/20261129-plugin-input-guards.md)


## 2026-11-29 · 환경 설정의 모듈 편집과 후보 최신화

RQ-75 · T-288 · REG-0144. 빈 후보에서 직접 추가하고 삭제·저장하는 경로와 후보 조회의 변경 내역을 검증했다. [재현 및 재시험](../testing/runs/20261129-module-refresh.md)

## 2026-11-29 · 다중 플러그인과 Run 소유권

RQ-87 · T-324. Windows Host 권한, 작업별 플러그인 컨텍스트, Monitor 목적지 확인과 조회, 기존 Run의 인계 절차를 연결했다. 설계·구현 독립 리뷰와 스크립트 시험은 [검증 기록](../testing/runs/20261129-multi-plugin-ownership.md), 회사 프로비저닝과 복구는 [PORT-021](../porting/PORT-021.md)에 기록한다.

## 2026-11-29 · 플러그인 자동 기동과 Windows 대시보드 접속 전달

RQ-86 · T-323 · REG-0142. 직전 공식본 `190e350`을 기준으로 새 복사본 `bf1f7d2`의 릴리스와 변경 경로를 검증했다. [회사 전달 안내](https://github.com/graycoral/bsp_os_upgrade_dashboard/blob/a75fff27dbeae987f83c8563775249d775fccfd8/deliveries/company-handoff-bf1f7d2/00_START_HERE.md) · [통합 시험 기록](../testing/runs/20261129-port020-release.md).

## 2026-11-29 · Windows 찾아보기와 TC 폴더 변경

RQ-63/81 · T-308/302 · REG-0117/0118. 파일 선택 대기·실패·취소와 공통 경로 저장 이후 Host 목록 갱신을 수정했다. [시험 기록](../testing/runs/20261129-picker-catalog.md) · [회사 적용](../porting/PORT-009.md).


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

## 2026-11-27 · 기존 SSH 소유권과 포트 해제 확인

RQ-71/77 · T-271/292 · REG-0128. 시작 전 같은 identity가 응답하면 이전 주 SSH의 기록에 따라 복구 안내를 표시한다. 강제 종료는 프로필의 프로세스 세대를 확인하고 Linux 포트 상태를 별도로 보고한다. [재현과 회사 확인 범위](../testing/runs/20261127-connector-orphan-stop.md)

## 2026-11-27 · 서버 측 SSH identity 확인

RQ-77 · T-292 · REG-0127. 성공 로그가 생략된 실제 OpenSSH에서 기존 재연결을 재현했다. Linux identity, 제한 계정의 peer 보고, Host 일시 중단을 시험했다. 후속 요청으로 단발 SSH 확인 제한을 60초로 늘리고, 인증 17줄·보드 1개 및 16초 지연을 각각 수정 전 코드와 대조했다. [시험·독립 검토 결과](../testing/runs/20261127-ssh-identity-probe.md)

## 2026-11-24 · 구형 SSH 기록 자동 정리

RQ-71/77 · T-271/292 · REG-0126. 구형 실행 기록에서 SSH 식별자가 누락됐을 때 확인된 설치본의 프로세스를 정리하고 Windows에서 남은 후보를 검사한다. SSH 재연결 중에도 최신 Host 상태가 안전하면 웹 화면에서 정상 종료할 수 있다. [재현 및 검증](../testing/runs/20261124-connector-auto-cleanup.md)

## 2026-11-24 · 회사 CLI 제한망 운영과 퓨징 인수

RQ-85 · REG-0123 · T-320. 수정 전 CLI 오류를 재현하고 패키지 subprocess, Windows Host API, 임시 서명키로 회귀를 검증했다. [인수 절차](../porting/PORT-018.md) · [실행 기록](../testing/runs/20261124-plugin-company-cli.md)

## 2026-11-24 · 등록된 실행기의 모듈 TC 목록 복구

RQ-53 · T-319 · REG-0122. 등록된 커넥터가 연결됨으로 응답해도 모듈 조회 API가 Ethernet TC 두 개를 누락하는 오류를 재현했다. 모듈 조회에 실행기 상태 API와 같은 연결 판정을 적용했다. 신규 3개 사례를 포함한 관련 pytest 147건이 통과했다. [수정 전 실패와 재시험](../testing/runs/20261124-module-tc-readiness.md)

## 2026-11-24 · 회사 플러그인 직결 인수 계약

RQ-84 · T-311~318. 별도 설계 세션에서 회사 일곱 항목의 인수 조건을 검토한 뒤 새 구현 세션에 인계했다. 직결 Host의 접수·재생과 배타 점유, Linux CLI 출력·내보내기·퓨징 선택, 모듈 게시·감시 소유권, Mock 시험과 릴리스 해시 검증을 다룬다. [설계](../design/COMPANY_CONNECTOR_DELIVERY_CONTRACT.md) · [PORT-017과 사용법](../porting/PORT-017.md) · [실행 기록](../testing/runs/20261124-company-connector-contract.md)

## 2026-11-23 · 회사 플러그인의 직결 연동 절차

RQ-77~83 관련 [회사 플러그인 적용 절차](../agents/BOARD_CONNECTOR_PLUGIN_WORKFLOW.md)를 작성하고 기존 연동 요청서·공개 API·PORT-011과 패키지 README에서 연결했다. 원본 기준은 `36b7430`이다. 회사 준비 토큰·점유·응답 유실 복구·실장비 결과 반영의 연결 조건을 명시했다. 문서 검사와 패키징 회귀 9건이 통과했다. 임시 전체 UI 패키지에서 `verify --pristine`, 문서 바이트·manifest·README 및 동봉 상대 링크 23개를 확인했다. 로컬 로그는 `.local-reports/plugin-workflow-docs-GcdpBM/`에 있다. 회사 플러그인과 Windows 장비 인수는 NOT_RUN이다.

## 2026-11-23 · 웹 보드 커넥터 퓨징 설정

RQ-83/T-309. 대시보드 보드 커넥터 탭에서 퓨징 설정을 기본으로 펼치고 Windows 웹 공통 설정에 BAT·프로파일·이미지 허용 폴더를 표시한다. 명시적 직결 퓨징의 누락값은 기존 공통 설정에서 보완한다. [로컬 검증·잔여 실패·회사 인수 범위](../testing/runs/20261123-fusing-settings.md)

## 2026-11-22 · 웹 보드 커넥터 찾아보기 재현 및 TC 경로 확인

RQ-63/81·T-308·REG-0117/0118. Playwright에서 미리보기 세 파일 선택 버튼의 무응답과 모의 Windows 파일 선택 지연 중 안내 누락을 시험했다. 고립된 Monitor/Host로 Windows에서 공통 경로 저장 후 Linux 플러그인 조회, 직결 목록의 이전 경로 유지와 재전송 뒤 변경, Monitor 미연결 시 제한시간만 저장되는 동작을 확인했다. 제품 코드와 DB 스키마 변경 없이 재현 시험과 확인 결과를 기록했다. [실행 기록](../testing/runs/20261122-connector-file-picker.md).

## 2026-11-22 · Windows 커넥터 연결 프로필

RQ-82·T-306/307. 사용자 승인에 따라 요구사항을 기록하고 새 Codex 세션에서 연결 프로필 저장·내보내기를 구현했다. 기존 DB 스키마와 Windows bootstrap을 재사용했다. 별도 Codex 세션에서 저장 프로필 격리, 포트 우선순위 및 기존 명시 호출 호환성을 검토하고 승인했다. [이식 안내](../porting/PORT-015.md), [로컬 시험·리뷰 및 회사 인수 범위](../testing/runs/20261122-connector-ssh-profile.md).

## 2026-11-22 · 복사형 전달 패키지 검증

PORT-011/013/014, T-284, 원본 감사 A01~A05. 두 사전 빌드 UI·Windows 커넥터를 동일 release로 내보냈다. 폴더 재복사 시 Git 출처를 보존하며 현재 설치와 실행 코드의 버전을 상태 조회로 대조한다. 직결 설정 파일 이동은 명시적인 export/import 및 revision 검증을 사용한다. 두 로컬 실행 환경의 격리·같은 포트 restart·롤백과 회사 미실행 항목을 [전달 결과](../porting/review/COPY_READY_RESULT.md)와 [검증 기록](../testing/runs/20261122-copy-ready-package.md)에 남겼다.

## 2026-11-19 · 직결 보드 커넥터 · 자율 실행 · 양방향 진단 구현 (로컬 모의 검증 완료, 독립 리뷰 대기)

RQ-77~81·D-83·T-291~305. [직결 상세 설계](../design/DIRECT_CONNECTOR_ARCHITECTURE.md) Unit 1~6(`shared-settings.db` 및 `bootstrap-v2`/Linux 진단 프로브, Windows `SSH -R` 수명 분리·`LogLevel=VERBOSE` stderr 파서·DPAPI 제어 브리지·`host-active.json`/`ssh-tunnel.json`, `executions.db` 자율 실행 묶음·`fail-stop-analysis-v1` 래치·10s lease 제거·`UNKNOWN` 복구, 플러그인 `DirectConnectorClient` 직접 연결/청크 동기화/오프라인 양방향 동기화, Agent Monitor `DirectConnectorProxy` 및 양방향 진단/제어 Web·Qt·Preview·`ConnectorMirror` UI)을 로컬 1차 구현하고 `DCA-01`~`DCA-14`(`T-291`~`T-304`) 모의/회귀 시험 통과를 확인했다. `T-305`(`DCA-15` 실장비·실제 Windows `OpenSSH`/`DPAPI` 인수)와 `node`/`npm` 미설치 환경에서의 `apps/web`/`packages/gui-test-ui` Vite 빌드, 그리고 별도 Hydrogen 세션의 독립 코드 리뷰(`NOT_REVIEWED`)는 남아 있다. [실행 기록](../testing/runs/20261119-direct-connector-implementation.md), [PORT-013](../porting/PORT-013.md).

## 2026-11-19 · 직결 보드 커넥터 · 자율 실행 · 양방향 연결 진단 상세 설계 (`DESIGN_ONLY`)

설계 전용(`IMPLEMENTATION_NOT_STARTED` / `NOT_REVIEWED`). 플러그인 ↔ Windows 보드 커넥터 직결(`SSH -R` 8771 단독 `CONNECTED`), 보드 커넥터 자율 실행 묶음·첫 실패 중단(`fail-stop-analysis-v1`) 래치, 양방향 연결 확인·실패 원인 상호 진단, `Agent Monitor` 직접 조회 프록시+안전 제어, `shared-settings.db` 분리, `Host↔Manager` 로컬 제어 브리지를 [직결 상세 설계](../design/DIRECT_CONNECTOR_ARCHITECTURE.md)에 정리하고 문서 지도·구현 계획·현행 계약 상호참조를 갱신했다. 제품 코드·시험 구현과 독립 리뷰는 후속 세션에서 진행한다. [설계 검증 기록](../testing/runs/20261119-direct-connector-design.md).

## 2026-11-19 · `.omo` CLI 메타데이터 제외 처리

RQ-13/37·T-92/98/100·REG-0116. 회사 테스트에서 코드 구현 단계 후 `.omo` 폴더/파일 때문에 검증·리뷰가 실패한다는 보고를 확인했다. 대시보드 백엔드(`native.py`, `inventory.py`, `settings.py`, `delivery.py`)와 `.gitignore`에서 `.omo`를 제외하고 회귀 시험을 추가했다. [실행 기록](../testing/runs/20261119-omo-ignore.md).

## 2026-11-18 · Jira 화면 정리·플러그인 모듈 선택·시작 자동 검사

사용자 지시 RQ-75/76·D-82. Jira 연결 패널과 검토 탭을 제거하고 모듈 후보를 플러그인 API로 수신해 콤보박스로 선택한다. 후보 수신·설정 저장·기존 job을 분리하고 기존 작업/판단·Jira 이력과 다른 세션 WIP를 보존한다. Preflight 별도 클릭은 제거하고 기존 서버 start 검증·원자 예약·차단 사유·중복 방지를 유지한다. 회사의 과거 비활성 원인은 당시 상태 자료가 없어 미확정이다. 코드·영향·검증·실패/재시험·운영 적용은 [실행 기록](../testing/runs/20261118-dashboard-workflow.md), 회사 접점/복원은 [PORT-012](../porting/PORT-012.md)을 따른다.

## 2026-11-18 · 보드 커넥터 탭 설명 정리

사용자가 보드 커넥터 탭의 불필요한 설명 제거를 요청했다. RQ-70 후속으로 `ConnectorMirror.tsx`의 일반 설명을 제거하고 TC 경로·연결 조치만 간결하게 표시했다. `SharedControl.tsx`는 공유 구조 소개를 제거하고 장비 적용 상태를 유지한다. 공통 컴포넌트의 같은 문구가 표시되는 다른 화면에도 적용된다. 기존 TC 목록·제한시간 WIP는 보존한다. DB·API·의존성 변경과 실제 장비 실행은 없다. [명령·검증·제약](../testing/runs/20261118-connector-copy.md).

## 2026-11-18 · TC 목록을 전달 패키지에 반영·main 머지

이전 패키지로 preview를 열어 TC 목록이 보이지 않았고, 작업 폴더의 RQ-73 미커밋 기능만으로는 전달에 포함되지 않은 사실을 확인했다. 사용자 명시 지시로 최신 main `7b96ad590af1759bab2fe699d138bf082ec441c0` 위에 TC 전용 변경을 선별했다. core discovery의 discover_contents 추출만 사용하고 DEFAULT_TC_TIMEOUT_SECONDS120·timeout/Mock UI WIP와 섞지 않는다. 실제 SharedSettings metadata 오류 격리·UNKNOWN 표시·기본 폴더/ZIP 모듈·원본 없는 preview/view 검증을 보강한다. PluginClient.test-status와 test list GET을 연결하며 실행/준비 생성은 없다. [통합·독립 Astra high 리뷰·실행 기록](../testing/runs/20261118-tc-list-delivery.md), [PORT-011](../porting/PORT-011.md). 기존 기록/설정/DB·사용자 root WIP와 과거 FAIL을 보존한다.

## 2026-11-18 · 보드 커넥터 플러그인 Git 소유와 설정 파일 공유

사용자가 기존 통합 설계를 보완하고 Astra high 리뷰·원본 독립 구현/시험·플러그인 Git 복사 재사용을 지시했다. 회사 대시보드 Git에서 보드 커넥터 중복 소스를 제거하고 plugin Git에 포함하며 UI 표시 제거 지시로 해석하지 않는다. 추가 요청은 공통 설정 파일 공유·플러그인의 보드 커넥터 재시작 요청·사용자 표시 명칭 통일이다. 격리 worktree에서 RQ-74/D-80/T-282~286을 구현하고 기존 루트의 timeout/TC status WIP는 포함하지 않는다. 공통 DB/Run snapshot·단일 Worker/Manager·현지 자격 경계를 보존한다. [PORT-011](../porting/PORT-011.md), [실행·리뷰·미완료](../testing/runs/20261118-plugin-portable.md).

## 2026-11-17 · 플러그인 사용자 명령 설계·포팅 리뷰

사용자 요청: CONNECT에서 보드 커넥터 연결 준비 알림, 플러그인·Agent Monitor·커넥터 설정 상호 갱신, 다른 세션에서 불필요/누락 동작 리뷰 후 문서 커밋·머지. [PORT-011](../porting/PORT-011.md)에 고정 조사 기준·명령/API 대응·감시 adapter gap·CAS/실제 적용·명령별 인수 사례·회사 변경/복원을 작성하고 PORT-007/009·공개 안내·전달 요청서에 연결했다. 코드·DB·설정·서비스/장비 실행은 변경하지 않는다. 독립 리뷰·문서 검사는 [이번 기록](../testing/runs/20261117-plugin-command-porting.md)을 따른다. 다른 세션 작업 트리와 미게시 커밋은 포함하지 않았다.

## 2026-11-17 · 새 작업의 구현 도구 기본값 누락 보완

RQ-12/72·D-78·T-274 후속. 새 작업에서도 코드 구현 단계에 OpenCode가 표시된다는 회사 보고를 받았다. 로컬 재현에서 일반 API의 Settings.get 경로는 Claude/Sonnet이지만, 플러그인이 이전 형식의 dict를 Engine.create에 직접 전달하면 기본값 없이 고정되어 OpenCode가 선택됐다. 회사가 같은 경로를 사용하는지는 확인되지 않았다.

새 작업의 prepare_job_profile에서 구현 도구·모델 기본값을 적용한 뒤 환경 확인·capability·fingerprint를 고정한다. 명시 OpenCode/모델 선택과 기존 job/재전달 결과는 유지한다. [수정·시험](../testing/runs/20261117-new-job-tool-default.md), [회사 전달](../porting/PORT-010.md#새-작업-직접-생성-기본값-보완).

## 2026-11-17 · 서버 포트 명령줄 옵션

RQ-65/T-232. GUI 실행기에 `--server-port`/`--remote-dashboard-port`를 추가했다. 명시 값 저장·GUI 반영·기본값/저장값 유지·JSON 우선순위·실행 중 변경 차단·이전 Manager 안내를 검증한다. [시험·리뷰](../testing/runs/20261117-connector-server-port.md), [플러그인·Agent Monitor·Windows 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md#2026-11-17--커넥터-실행-시-서버-포트-지정).


## 2026-11-17 · 멀티플렉서 자동 적용

RQ-66/D-70 후속/T-273/REG-0104. 실제 보드 COM 선택 후 기존 프로파일도 안전한 시점에 proxy로 전환하고 TC의 기존 serial 호출을 자동 연결한다. 통신 방식·RX 입력과 공통 모듈 import 변경 요구를 제거했다. 설정·실행 기록은 보존하며 별도 Python/네이티브 프로세스는 자동 변환 대상이 아니다. Python 295 PASS/11 SKIP, 브라우저 31 PASS, 두 UI 빌드를 확인했다. [검증·리뷰·미실행 범위](../testing/runs/20261117-automatic-serial.md), [플러그인·Agent Monitor·Windows 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md), [PORT-009](../porting/PORT-009.md#2026-11-17--자동-멀티플렉서).


## 2026-11-16 · 환경 점검의 이전 설치본과 restart

회사 환경 점검에서 Codex 로그인 안내가 계속 나온다는 보고를 받았다. 현재 소스에는 해당 안내가 없고, 실행 중인 서비스에서 start가 prepare 전에 반환하는 경로를 확인했다. 회사의 실제 설치·프로세스 버전은 직접 확인하지 않았다. 명시적 restart와 일반 start의 재사용 안내를 추가했다. 새 UI/설치 준비 후 종료 확인·release 활성화를 진행하며 설정·기록과 기존 종료 판정을 유지한다. [검증](../testing/runs/20261116-monitor-restart.md), [플러그인·Agent Monitor 전달](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md).


## 2026-11-16 · 실행 스크립트 권한

사용자 요청으로 셸·Windows 스크립트, Python 실행 진입점과 검증 스크립트 48개의 권한을 755로 통일했다. 기존 755 파일 2개를 포함하며 46개 파일의 실행 비트를 변경했다. 각 파일의 변경 전후 SHA-256 일치, 실제 권한 755와 Git 100755, 셸 4개 구문 검사를 확인했다. 스크립트 실행·설치는 수행하지 않았다. 검증 목록은 로컬 `.local-reports/20261116-script-permissions/verification.json`에 보관한다.

## 2026-11-16 · 실행 도구 정리와 Claude 별도 세션 리뷰

RQ-13·RQ-37 / D-76. Codex 제품 연결을 제거하고 Claude 별도 세션 리뷰, 이전 설정 정규화와 폐기 도구 호출 거부를 구현했다. 수정 코드·시험 기준은 `9f30b2b0294e413fc8364d790d5c8b1f59adcff1`다. 관련 문서·플러그인 요청서·PORT-007을 함께 갱신했다. [시험과 제약](../testing/runs/20261116-claude-review.md)에 macOS의 기존 Linux receipt 실패·브라우저 대기 재현·미실행 범위를 기록했다. 회사 모델·장비 인수는 NOT_RUN이다.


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


## 2026-11-15 · 추가 반영 확인과 main 정리

사용자의 추가 반영 확인·커밋/푸시·반영 브랜치 삭제 요청에 따라 미게시 설계 문서와 main의 구현 상태를 대조했다. 승인된 후속 설계와 문서 지도를 게시하고, CHANGES_REQUESTED 상태의 제한시간/화면 부분 코드 7개는 변경 없이 보존한다. 제품 소스·시험·실행 중 Agent Monitor는 이번 변경 대상이 아니다. main과 tree가 동일한 로컬 백업 5개 및 후속 PuTTY 수정으로 대체된 백업 1개를 검증·복구 bundle 보관 후 삭제했다. [확인·검증 근거](../testing/runs/20261115-main-cleanup.md).

## 2026-11-15 · 보드 커넥터 미러 RQ-70/D-75

Windows 수동 실행 커넥터의 상태·로그·설정과 실제 명령 결과를 Agent Monitor 탭에 연결했다. 기존 플러그인 공통 API·단일 Worker를 유지하며 TC 배타·동시 편집·결과 불명·비공개 설정 보존을 검증했다. 현재 Python 924 PASS, Chromium 27 PASS, 두 UI build PASS. 별도 Astra xhigh 독립 리뷰 APPROVED·199 PASS이며 문서 검사도 PASS다. [실행 기록](../testing/runs/20261115-connector-mirror.md)·[독립 리뷰](../testing/runs/20261115-connector-mirror-review.md)·[담당별 전달 요청](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md). 코드 기준 `c4d7664653a2ae884736e9b9824908f899b771b0`; 실제 회사 T-269 NOT_RUN. 기존 별도 세션의 게시된 간략 커넥터 화면을 보존한다.

## 2026-11-15 · Test 현황 Mock 제거·공통 제한시간 구조 검토

사용자는 기본 제한시간120초, 시간 제목 옆 전체 시간 편집, 플러그인↔대시보드 양방향 동일값과 Astra 구조 검토를 요청하고 이후 제품 Test 현황 Mock 제거를 지시했다. [설계 계획](../design/TEST_TIMEOUT_SYNC_PLAN.md)에 현재 원본/API·파일/DB 영향·충돌·구현 단계·완료 조건과 두 차례 Astra 읽기 전용 검토를 모았다. 공통 API/서버 단일 원본과 Mock 제거·Preflight 버튼 제거 방향은 설계 APPROVED다. 시작 내부 검증·예약·기존 데이터/실행 snapshot은 유지한다. 앞서 시작한 제품 수정은 미검증 부분 WIP·CHANGES_REQUESTED이며 구조 검토 요청 후 추가 구현은 중지했다. 제품/회사 시험 NOT_RUN, 커밋·게시 없음. 다른 세션의 커넥터 UI·문서 WIP를 보존한다.

후속 사용자 커밋·푸시 지시에 따라 설계 계획·문서 지도·이 진행 기록의 문서3개만 게시 대상으로 분리한다. 미검증 제품 중간 수정7개 파일은 로컬에 보존하며 게시 대상에서 제외한다. 문서 검사와 Git diff 검사를 이번 게시 범위에서 다시 확인하고 실제 게시 결과는 원격 ref와 커밋 대상 파일로 확인한다. 앞선 '커밋·게시 없음'은 설계 작성 당시 이력이며 제품 구현/회사 인수 상태는 변경하지 않는다.

## RQ-69 게시 기준 · 2026-11-14

코드·시험 고정 커밋은 `bfb7a21075d2bc7f44f414e087179720cdd3dd5c`다. 플러그인 담당자는 [전달 요청서](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md)의 플러그인 항목, Agent Monitor 담당자는 대시보드·Linux 서버 항목과 PORT-007을 적용한다. 관련 Python 1145 PASS/19 SKIP, Chromium 6 PASS 및 독립 리뷰 APPROVED에 더해 게시할 index 복사본에서 핵심 144 PASS와 문서 검사를 다시 확인했다. 작업 중인 별도 세션의 PuTTY/화면 수정은 포함하지 않고 로컬에 보존한다. 아래 미게시 표현은 당시 검증 이력이다. 실제 회사/장비 인수와 Mac native endpoint 제약은 기존 기록을 유지한다.

## 2026-11-14 전달 문서 담당별 구분 보완

사용자가 완료 보고에서 플러그인·대시보드별 변경과 문서 위치를 항상 명시하도록 재확인했다. BSP_UPGRADE_PLUGIN_REQUEST의 최신 요청문을 플러그인/Agent Monitor/커넥터로 구분하고 PORT-007에 담당별 코드·적용 확인 표를 추가했다. 원본 수정과 미적용 회사 저장소, 미게시 상태를 명시했다. 이번 후속은 문서만 변경하며 제품 시험 결과는 앞선 실행 기록을 유지한다.

## 2026-11-14 RQ-69 · 전체 흐름 재검토

초기 SSH handoff·프로파일 생성·요청별 identity·단독 화면 scope·플래싱 분석 근거·콘솔 freshness 누락을 발견해 보완했다. 최종 관련 Python 1145 PASS/19 SKIP, 브라우저 6 PASS, 독립 Astra/xhigh 144 PASS·APPROVED다. macOS에서 실행 불가한 기존 native endpoint 시험 18 FAIL은 별도 기록하고 실제 Windows/Linux 재시험 대상으로 남긴다. 기존 '회사 확인만 남음' 표현은 공통 누락을 놓쳤으므로 [전체 리뷰](../testing/runs/20261114-plugin-flow-audit.md)와 [현재 구현/검증](../testing/runs/20261114-plugin-flow-implementation.md)을 우선한다. 현재 작업 트리이며 새 게시 커밋은 없다. 사용자 UI 수정·실행 데이터는 보존한다.

## 2026-11-14 · RQ-67 플러그인 중심 구현·스크립트 정리 완료

요구사항 Astra/xhigh 리뷰 후 공통 설정/CAS/JSON·600초 fallback·실패 latch/영속 분석·신뢰 검증 뒤 재실행·Qt/React 연동·복사형 전체 Agent Monitor 설치·단일 서비스 수명·프로젝트 스크립트 정리를 구현했다. 기존 .runtime을 run.sh/설정 마법사의 같은 관리자로 연결하며 미완료 데이터 최초 이관은 명시적으로 보류한다. 기존 Run 정책·명시 timeout·BSP 운영 게이트와 실패 이력은 유지한다.

독립 코드 리뷰 및 Linux runtime 후속 검토 APPROVED. 집중 core238 PASS, script/shared/Qt/copy338 PASS15 SKIP, 두 UI 빌드와 브라우저5 PASS, 최종 runtime/setup153 PASS11 SKIP. 집합은 겹치므로 합산하지 않는다. 최초 실패·재시험·source/test manifest·회사 미검증과 별도 웹 커넥터 WIP 제외 범위는 [구현 기록](../testing/runs/20261114-plugin-centric-implementation.md)에 있다. RQ/D/T·REG·PORT-007/009·플러그인 요청서·공개 안내를 함께 갱신했다. 커밋/푸시·새 EXE·실제 회사 장비/모델 실행 없음.


## 2026-11-12 CI 회귀 복구

REG-0080. 최신 connector 변경 위에 POSIX 잠금·시작 fixture·패키징·Qt 시험 의존성을 수정한다. 집중 155 PASS/11 SKIP 및 connector/package 53 PASS, 두 UI 빌드·wheel 생성 PASS, 독립 정적 리뷰 APPROVED. 원격 게시/Windows CI/회사 인수는 별도다. [실행 기록](../testing/runs/20261112-ci-refresh.md).

현재 요약은 [현재 상태](CURRENT_STATUS.md)를 확인한다. 이 문서는 누적 이력과 실행 근거를 보존한다.

## 2026-11-07 · 작업별 문서 읽기와 회사 이식 절차 정리

공통 정책을 유지하며 작업별 읽기 경로와 현재 상태 요약을 정리하고, 회사 기능별 비교·적용 추적 절차를 보완했다. 문서 검증 근거는 [실행 기록](../testing/runs/20261107-scoped-document-reading.md)을 참조한다. 실제 회사 적용은 수행하지 않았다.

## 2026-11-07 · DEV-PORT-SKILL-01 · 로컬 문서/스킬 검증 완료

portable-feature 공통 스킬과 Claude 진입 안내를 작성했다. 두 스킬 validator, 문서 검사, 링크·YAML·wrapper·BOM/conflict 확인 및 staged/unstaged diff 검사는 PASS다. 제품 시험, native skill discovery, 모델 실행, 회사 인수와 독립 리뷰는 NOT_RUN이다. `workflow_diagram` 이동은 수행하지 않았다. 명령과 실행 근거는 [검증 기록](../testing/runs/20261107-portable-feature-skill.md)을 따른다.

## 2026-11-06 · 양쪽 Test 설정 간결화 · 로컬 검증 완료

RQ-55/D-59 후속 사용자 지시에 따라 전역 환경 설정과 Test 현황 내부 설정을 동일한 단일 `Test 설정` 접기와 항목 콤보박스로 정리했다. 기본 연결·실행 값을 먼저 제공하고 세부 입력은 필요할 때 표시하며 미저장 상태 공유·명시적 저장·전역 작업 화면 비표시를 유지한다. `037b98f` 기반 별도 `bsp_compact_settings` 작업 트리의 생산 코드 `5bef331`에 최신 main `f9189ba`를 통합해 다른 설정 실행/진단 작업과 사용자 변경을 보존했다. 지정 Astra High 상세 설계, Sol High 구현, Sol Medium 시험 작성과 새 독립 Sol High 리뷰 APPROVED, 별도 Luna의 두 빌드 PASS·브라우저121 PASS(설정/소스/조회28·단독18·보기 모드1·합성74)를 확인했다. REG-0073 비동기 오류 표시, 초기 시험 경합/모의 endpoint 누락/환경 실패와 재시험, 소스·시험17개 manifest 및 실제 서비스 반영은 [이번 실행 기록](../testing/runs/20261106-compact-test-settings.md)에 보존한다. API·DB·실제 외부 실행 변경은 없다.

원격 첫 CI의 REG-0074는 이식 패키지에서 기존 RQ-58의 `catalog_settings.py`가 누락된 결함이다. Terra Low의 단일 수집 목록 수정·별도 Sol High APPROVED·Luna package/layout19 PASS/2 SKIP를 확인하고 수정 head CI를 재실행한다. 최종 source/test manifest는 패키지 파일을 포함한18개이며 첫1123 PASS/15 SKIP/1 FAIL 로그는 지우지 않는다. 실행 중인 UI·API·데이터는 이 후속 수정으로 바뀌지 않는다.

## 2026-11-06 · RQ-59 실행·진단 명령 · 로컬 검증 완료

D-63/REG-0072. 포트 명시 저장과 run/doctor 및 래퍼를 구현하고 `792d862645a7113f86f2932b112c5222b7c4a64f`로 고정했다. T-195~197은 소스 296 PASS/7 SKIP 및 독립 리뷰 APPROVED, T-198 새 ZIP 실제 압축 해제 smoke 10 PASS, T-199 회사 인수는 NOT_RUN이다. [명령 계약](../design/SETUP_COMMANDS.md), [실행 기록](../testing/runs/20261106-setup-commands.md), [PORT-006](../porting/PORT-006.md).

## 2026-11-06 · RQ-58 TC 목록 제한시간 · 로컬 검증 완료

D-62/REG-0071. 검증 후 코드·시험을 `7cad856f65798e3891e200d60e1301057161e3b8`로 고정했다. 목록 전용 기본 100초 설정과 API·worker 적용, UI 로딩·설정, 소스 마법사 진단을 구현했다. Astra 요구분석·상세 설계, Sol High 구현과 Sol Medium 시험 작성 후 독립 Sol High 리뷰에서 발견한 화면 이탈 중 source PUT 손실을 수정했다. 별도 Luna Python 회귀는 최초 175 PASS/8 FAIL/8 SKIP 후 수정하여 183 PASS/8 SKIP; 최종 두 UI 빌드 PASS, 브라우저 24 PASS, 네 번째 비동기 회귀 포함 독립 리뷰 APPROVED다. 실제 회사 SSH·공유 폴더·장비 T-194는 NOT_RUN, 운영 baseline NONE. 상세는 [실행 기록](../testing/runs/20261106-catalog-timeout.md), 전달 조건은 [PORT-005](../porting/PORT-005.md)에 보존한다.

## 2026-11-06 · 환경 설정의 Test 설정만 표시 · 로컬 검증 완료

RQ-55/D-59 사용자 정정과 REG-0070. 전역 환경 설정에는 Test의 설정 입력만 표시하고 TC 목록·선택/순서/개별 반복과 실행·결과 화면은 Test 현황에만 남긴다. 기존 단일 편집 상태와 양방향 설정 동기화는 유지한다. 지정 Terra Low 수정·Sol Medium 시험 작성, 새 Sol High 정적 리뷰 APPROVED, 별도 Luna 실행의 두 빌드·설정/소스16·단독18 PASS를 확인했다. 합성 회귀는65 PASS/1 TIMEOUT 뒤 실패 사례 단독1 PASS이며 최초 실패와 실서비스/게시 상태는 [설정 전용 표시 기록](../testing/runs/20261106-settings-only.md)을 따른다. 이전에 전역 TC 목록을 허용한 해석을 사용자 확정 요구로 취급하지 않는다.

## 2026-11-06 · 전체·탭별 설정·TC 소스 등록 · 로컬 검증 완료

RQ-55/56·D-59/60. 환경 설정과 관련 탭에서 단일 BSP 폼·TestPage 초안을 공유하고 그룹별·전체 접기/펼치기를 제공한다. 서버 폴더/Git URL 확인·실제 브랜치 선택·버전 적용과 불변 소스 전달을 구현했으며 기존 저장 범위·Preflight·고정 Run·legacy·자동 퓨징 경로를 보존한다. 별도 동시 작업을 덮어쓰지 않도록 `cd124ae` 기반 `bsp_settings_source_isolated` 작업 트리에 이번 기능만 분리했다.

지정 Astra 요구/구조/상세, Sol High 구현, Sol Medium 시험 작성과 새 독립 Sol High 분리본 검토 APPROVED를 완료했다. 별도 Luna의 분리본 실행은 소스47 PASS, 영향 백엔드355 PASS/2 SKIP, 브라우저105 PASS(설정/소스15·조정6·단독18·합성66), 두 UI 빌드 PASS다. PR #15의 `403997d` CI는 Linux1006 PASS/15 SKIP·통합46/단독18 브라우저 PASS, Windows390 PASS/3 SKIP·설치 smoke 및 두 셸 standalone SUCCESS다. 검증된 분리본으로8766 API를 재시작하고 원래 runtime의 작업·이력·설정 보존, 기존 schema1→2 이전과 무결성을 확인했다. REG-0061~64의 최초 실패와 수정·재시험, 게시 근거는 [이번 기록](../testing/runs/20261106-settings-sync.md)을 따른다. 실제 Git 인증·SSH·장비·모델·Jira 인수는 NOT_RUN이며 운영 baseline NONE이다.

## 2026-11-06 · O1~O4·모듈 보고 v2·복구 · 로컬 구현·모의 검증 완료

최초 PR #14 CI `42071298278`은 Windows package343 PASS/3 SKIP·설치 demo5 PASS, Linux1 FAIL/949 PASS/15 SKIP이다. Linux의 기존 frozen-path 시험에서 create replay 전 도구 probe를 반복한 REG-0060을 발견했다. 읽기 전용 cache 선조회·transaction 밖 probe·최종 원자 재확인 수정과 신규9개 시험 후 별도 Luna의 `tests-create-final-20261106-001`은317개 중314 PASS/3 플랫폼 SKIP/0 FAIL·ERROR, exit0, 23.09초다. 추가 독립 Sol High의 cache-first 검토는 manifest 기준 APPROVED이며 reviewer의 새9개 실행도9 PASS다. 수정 커밋 `1899e034120447559fd8d87129b220936f797895`의 CI `42072357947`은 전체 SUCCESS다. Linux959 PASS/15 SKIP, Windows343 PASS/3 SKIP, dashboard 브라우저31 PASS·단독18 PASS·모의 demo7 PASS와 양쪽 build/package/install smoke를 확인했다. T-71~84와 T-100은 이 로컬·모의 범위의 최신 PASS로 기록하며 O5/실환경 인수는 NOT_RUN, 운영 baseline NONE을 유지한다. 아래305 PASS는 최초 CI 발견 전 로컬 소스의 이력이다.

RQ-30~34/D-58. 사용자가 남은 구현·복구 검증을 승인하여 별도 `feature/orchestrator-v2` 작업 트리(시작 `2c6bf29`)에서 진행한다. 여섯 JSON schema/fixture, capability 고정, v2 보고·판단 후보·범위 보류, 영속 조정 큐·제안, API/UI, BSP schema1→2 추가 이전과 DB/참조 파일 백업·별도 복원을 구현한다. v1 기본·조정 OFF·새 job에만 적용·단일 worker·기본 수동 시험·최종 사람 검토를 보존한다.

요구/구조 Astra XHigh, 상세 Astra High, 백엔드2명·UI Sol High, 시험 작성 Sol Medium, 새 독립 리뷰 Sol High, 별도 실행 보고 Luna Low로 분리했다. 초기6건과 RR1~4 총10건 수정 후 최종 코드 검토는 manifest 기준 APPROVED다. RR4 별도56개 PASS 뒤 전체291개 실행의286 PASS/2 FAIL/3 SKIP을 보존했다. fixture2건 보완·신규17개 세부 인수 조건 시험 추가 후 별도 Luna의 `tests-acceptance-final-20261106-001`은 신규4개 파일 전체308개 중 **305 PASS/3 플랫폼 SKIP/0 FAIL·ERROR, exit0, 21.96초**다. RR4 이전 신규232 PASS/3 SKIP, Windows 적합 기존416 PASS/6 SKIP, 합성 브라우저6 PASS와 UI build exit0은 해당 이전 소스의 증거다. 최초99개·확장160개 실패와 브라우저4 PASS/2 TIMEOUT→6 PASS를 보존한다. 기존 POSIX 의존7개 파일의 최초 Windows 비교는 깨끗한 기준과 차이0이었다. 이후 Linux CI 전체 성공과 최신 결과는 위 후속 기록을 따른다. 실제 schema1 DB의 읽기 전용 백업/별도 복원은 해시·무결성 검사 통과했으나 실제 산출물0개로 전체 운영 복구 증거는 아니다. [이번 실행 기록](../testing/runs/20261106-orchestration-v2.md), [설정·복구 절차](../agents/ORCHESTRATION_V2_OPERATIONS.md)를 따른다. 실모델·Linux CLI·장비·Jira 인수/실서비스 변경 없음, 운영 baseline NONE 유지.

## 2026-11-06 · Windows Runner 실행별 포트 인자 · 로컬 검증 완료

RQ-48/51 및 D-49 사용자 후속 승인. `scripts/setup_runtime.py`에 `--port`/`--runner-port`(기본8771), Windows 브라우저·Linux 역방향 Runner/API·SSH 포트 인자를 추가하고 연결 점검·SSH 양방향 매핑·실행/준비 검사·URL 안내에 반영했다. Linux 이미지 설정의 읽기 전용 조회와 저장 URL도 지정한 포트를 사용한다. CLI 값은 이번 실행에만 적용되며 Linux URL의 저장 변경은 메뉴1의 확인 절차를 따른다. loopback·토큰 격리·runtime·DB·자식 종료 정책은 유지한다. 별도 Sol Medium 시험 작성·Sol High 독립 리뷰 APPROVED, Luna Low 회귀122 PASS/4 SKIP·새 ZIP smoke7 PASS와 실제 EXE 인자 확인을 마쳤다. 소스1d9a6a2 기준 배포본을 재빌드했으며 [이번 기록](../testing/runs/20261106-runner-ports.md)에 근거를 보존한다. 회사 실패의 정확한 오류와 실제 SSH/장비 인수는 미확인이다.

## 2026-11-05~06 · GUI Test 구조 분리 · 로컬 검증 완료

RQ-54/D-57. 사용자 승인에 따라 단독 앱 `apps/gui-test/`, Python `backend/gui_test/`, 공유 React `packages/gui-test-ui/src/`로 나눈다. 소스 `backend.gui_test.*`와 설치 `gui_test.*`/기존 CLI를 구분하고 세 경로 ZIP·wheel staging으로 Dashboard/Git 없는 빌드를 유지한다. 기존 RQ-52 Git 정보/RQ-53 모듈 TC 선택/D-54 화면 정리와 미커밋 변경을 보존한다. API·DB·runtime·설정·운영 정책 변경과 실제 외부 실행은 없다.

요구 분석·구조 설계 Astra XHigh, 상세 설계 Astra High, 구현 Sol High, 별도 시험 작성 Sol Medium을 거쳤다. 사용자 지정 새 독립 Astra High 최종 리뷰는 APPROVED이고 109개 source manifest를 기록했다. 별도 새 Luna Low가 현재 트리에서 Python **384 PASS/6 SKIP**, 두 production 빌드 PASS, 합성 브라우저 **66 PASS**, 단독 GUI **18 PASS**, 통합/단독 live-view **각 1 PASS**를 확인했다. RQ-20/39/52/53 병행 변경도 이 현재 회귀에 포함한다. REG-0048 독립 builder의 Git 의존 시험 선택과 REG-0049 README 인코딩 손상을 수정했으며 최초 실패·재시험은 보존했다.

T-164~168은 로컬 PASS다. Node22.12.0/CPython3.12.10과 실제 Git 없는 자식 PATH에서 세 경로 반입본의 기본 Windows builder가 **134 PASS/4 deselected**, full wheelhouse31개·설치된 Mock demo5개 통과로 완료됐다. 격리 wheel 설치·`gui-test.exe` start/status/restart/stop 및 source health/JS/CSS를 확인했다. 새 Runner ZIP의 실제 pytest는 **7 PASS**이며 파일 직접 호출이0개 시험을 수집한 앞선 보고는 통과 근거에서 제외했다. 최종 독립 ZIP은16,659,175 bytes·SHA256 `438dde4f85dd970303a6f56a9417b78278c2dc238a68130c79b77273a3fa7872`다. REG-0048/49의 builder·패키지 README 검증도 완료했다.

독립 문서 재검사는839링크/54요구사항/168시험·오류0 PASS이며 최초 링크/추적 표 오류도 보존했다. 짧은 임시 경로와 해당 프로세스 실행 정책으로 재시도한 최초 5 FAIL/12 ERROR·패키지 MAX_PATH 실패도 기록한다. 상세 명령·manifest·산출물·남은 제약은 [이번 실행 기록](../testing/runs/20261105-gui-test-layout.md)을 따른다. 사용 중인 서비스 배포·재시작과 실제 보드·모델·Jira·SSH는 수행하지 않았다. 운영 baseline NONE 유지; branch push·PR/CI·main 병합은 조정자의 후속 작업이며 실제 결과를 별도 기록한다.

## 2026-11-04 · 탭 소개 정리와 Test 현황 결과 조작

2026-11-06 후속: 기존 기능 변경과 REG-0043~47 수정을 새 구조의 현재 트리에 보존했다. 별도 새 Luna가 focused Python384/6 SKIP·두 빌드·합성66·단독18·통합/단독 live 각1 PASS를 확인했다. 과거 검증 사본의 차단·최초 FAIL은 [기능 기록](../testing/runs/20261104-test-results-cleanup.md)에 유지하며 [현재 트리 실행 기록](../testing/runs/20261105-gui-test-layout.md)으로 이어진다. 새 구조의 독립 패키지 인수는 별도다.

사용자 구현 승인에 따라 RQ-20/39/D-54를 반영한다. 주 탭 소개 문구를 제거하고, 전체 트리 ＋/−를 이름 헤더의 체크박스 옆으로 옮긴다. 실행 조작은 진행률·집계 아래에 두며 작은 세션 정보와 결과·로그를 상시 표시한다. 후속 요청은 중복 결과 버튼/제목 제거·진행률과 상태 개수 통합·모드 선택의 환경 설정 이동·미준비 안내 접기·TC Git 정보(RQ-52/D-55)·모듈별 TC 자동 목록(RQ-53/D-56)이다. Git 카탈로그와 선택 문맥 검증을 확장하며 DB 스키마·기존 운영 게이트는 유지한다. 요구 분석/구조 설계 Astra XHigh, 상세 설계 Astra High, 구현 Sol High, 시험 작성 Sol Medium, 분리된 새 Sol High 리뷰와 Luna Low 실행 보고로 분담한다. 최종 구현·시험·검토 상태는 [화면 정리 기록](../testing/runs/20261104-test-results-cleanup.md)을 따른다. 기존 포터블 Runner 작업과 이력은 보존한다.

## 2026-11-04 · Windows Runner 포터블 EXE · 로컬 검증 완료

RQ-51/D-53. Runner의 Python·의존성을 포함한 `dist/windows-runner/BSP-Windows-Runner.zip`을 실제 빌드했다. 회사 PC에서 Runner용 pip 설치 없이 EXE로 설정·Runner·SSH 실행을 관리하고 기존 사용자 설정/DPAPI/runtime을 재사용한다. TC는 기존 외부 Windows Python을 사용한다. frozen helper의 Job Object gate와 토큰/DLL 환경 분리를 유지했다.

지정 역할별 분석/설계/구현/시험 작성과 별도 Sol High 리뷰 APPROVED, 별도 Luna 실행 Windows 회귀258 PASS/4 SKIP·실제 ZIP smoke7 PASS. 실제 EXE의 CP949 출력 결함 REG-0042를 수정하고 재빌드·재시험했다. 초기 임시 폴더/실행 정책/Windows 경로 길이와 전체 Linux fixture 실패는 [실행 기록](../testing/runs/20261104-portable-runner.md)에 보존한다. [사용 안내](../gui_test/WINDOWS_RUNNER_PORTABLE.md). 실제 회사 SSH/공유 폴더/보드 T-160은 NOT_RUN이며 운영 baseline NONE을 유지한다.

## 2026-11-04 · UI 감사와 main 통합 · 검증 PASS

`ui/web-guidelines-audit`의 `412a39a`에 `origin/main`의 `2572aee`를 병합했다. 감사의 접근성·입력 보호와 main의 컴팩트 요약·모션·상태 기반 단일 트리 토글을 함께 보존한다. 독립 Sol High 리뷰와 두 빌드, workflow51, standalone18, package pytest6이 PASS했다. CI는 main push 뒤 자동 실행 예정이고 실제 BSP·장비·Jira 인수는 NOT_RUN이다. [통합 실행 기록](../testing/runs/20261104-web-guidelines-main-merge.md)과 [증거 manifest](../testing/runs/20261104-web-guidelines-main-merge-evidence/source-manifest.json)를 참조한다.

main과 감사 브랜치가 독립적으로 같은 식별자를 사용했다. main의 T-150~152/REG-0039~0040은 유지하고 감사 항목을 T-153~155/REG-0041로 재할당했다. 기존 실행 증거의 내용·해시는 보존한다.

## 2026-11-04 · UI 규칙 점검

사용자 지시로 Web Interface Guidelines를 적용해 접근성·성능·UX 위반을 우선순위대로 수정한다. 기존 미커밋 변경을 보존하기 위해 `97a509d` 기반 별도 작업 트리를 사용한다. 상세 설계/구현/시험 작성/독립 리뷰/실행 보고는 사용자 지정 모델로 분리했다. 설계와 실제 검증 결과는 [UI 점검 실행 기록](../testing/runs/20261104-web-guidelines-audit.md)을 따른다. 서버 데이터 계약·운영 게이트 변경 및 실제 장비 실행은 없다.

## 2026-11-04 · TC 트리 단일 ＋/− 토글

RQ-39/D-52/T-152. 사용자 정정에 따라 Test cases의 두 아이콘을 상태 기반 버튼 하나로 변경했다. 모두 펼쳐지면 −, 하나라도 접히면 ＋이며 폴더가 없으면 비활성화한다. 선택·실행 순서와 기존 28px 크기를 유지한다. Terra Low 구현, Sol Medium 시험 작성, 독립 Sol High APPROVED, Luna Low 단독 GUI **18 PASS·두 빌드 PASS**. 최초 시험 선택자 오류 REG-0040의 17 PASS/1 FAIL과 재시험을 [실행 기록](../testing/runs/20261104-tree-toggle.md)에 보존했다. 8766에 최신 정적 자산을 반영하고 HTTP200·파일 해시·작업 목록 보존을 확인했다. API/DB/worker 변경이나 실제 장비 실행은 없다. 커밋·main 머지·푸시는 사용자 승인 범위다.

## 2026-11-04 · 메인 화면 가독성·TC 트리 아이콘

RQ-19/20/24/11 및 RQ-39, D-52/T-150. 메인 진행률을 컴팩트 요약 띠로 정리하고 장식 문구·정적 아바타를 제거했다. 핵심 설명/상태 대비와 긴 소스·경로 줄바꿈, 작은 화면 배치를 개선했다. Test cases의 전체 펼치기/접기는 작은 ＋/− 아이콘으로 바꾸며 접근성 이름과 기존 동작을 유지했다. API/DB/worker/계산·게이트 변경 없음.

사용자 지정 모델 분담으로 분석·설계·구현·시험을 수행하고 별도 Sol High 리뷰 APPROVED. 최초 격리40+GUI18 PASS 후 최신 main의 모션 개선을 통합했다. 최종 코드 `a58b26f764609f44dac49949197e755788e4e396`에서 Luna Low **회귀44+단독GUI18 PASS·두 빌드 PASS**, 독립 통합 재검토 APPROVED. 초기 누락·공유 스타일 REG-0039와 Windows npx harness 실행 실패/재시험을 [실행 기록](../testing/runs/20261104-hallmark-overview.md)에 보존했다. 실제 BSP/회사/장비 인수는 미수행이다. 기존 8766 서비스에 검증된 정적 자산을 반영하고 HTTP200·JS/CSS SHA256·작업 목록 보존을 확인했다. API 프로세스 재시작은 자동 승인 검토에서 차단되어 수행하지 않았다. main 머지·푸시는 사용자 승인 범위다.

## 2026-11-04 · 서브 단계 축소·그룹 접기·화이트

기능·시험 커밋 `e475eb8ac267e29cdeb7501c5c39eddac10d982e`으로 고정했으며 PORT-001의 최신 전달 기준이다.

RQ-50/D-51 사용자 후속: 단계96px/글씨9~10px, IP180px로 축소하고 선행/일반 그룹 독립 접기·하위 펼침 복원을 추가했다. 참고 Archify 화이트 테마 정정에 맞춰 밝은 배경/흰 카드로 변경했다. 전체37 PASS, 두 UI 빌드 PASS, 독립 Sol High APPROVED. [실행·시각 증거](../testing/runs/20261104-workflow-diagram-light-groups.md). localhost:8766 최신 자산 제공 확인. 서버/데이터/운영 정책 변경 및 실제 ACON/장비 실행 없음.

## 2026-11-04 · 컴팩트 다이어그램·배율·영역 집중

기능·시험 커밋 `8702037dff276c3dd930e851cf7649ccb6ec46db`으로 고정했다. PORT-001의 최신 전달 기준이며 아래 미커밋 표현은 이전 검증 시점의 이력이다.

RQ-50/D-51 후속 사용자 요구: 카드/간격 축소, 25~160% 확대/축소·전체 맞춤, 모듈/그룹/서비스 선택 영역 중앙 이동과 주변 약화, 전체 보기/Esc 복귀. `web/viewport.ts`에 화면 상태를 분리했다. REG-0037 수동 배율 덮기, REG-0038 창 크기 변경·탭 왕복 카메라 복원 경계를 수정하고 회귀를 추가했다. 독립 Sol High 최종 APPROVED, 주 작업자 전체 36 PASS 및 두 UI 빌드 PASS. [실패·재시험·소스·화면 증거](../testing/runs/20261104-workflow-diagram-zoom.md). localhost:8766 최신 자산 제공 확인. API/DB/worker 변경 및 실제 ACON/장비 실행 없음. 사용자가 완료 후 커밋·푸시를 승인했다.

## 2026-11-04 · 다이어그램 오른쪽 펼침과 이동 화살표

RQ-50/D-51 후속 사용자 요청을 반영했다. IP별 5단계를 오른쪽 가로로 펼치고 지정한 Archify HTML의 남색 점 격자·역할별 테두리를 참고해 UI를 바꿨다. 신선한 RUNNING 단계의 진입선에 이동 화살촉/신호를 제공한다. 상태/adapter/host/API/DB/worker 변경 없음. 독립 Sol High 리뷰 APPROVED, 두 빌드 PASS, 주 작업자 전체 재시험 33 PASS. 별도 시험 세션의 환경 실패 20 PASS/7 FAIL/6 NOT_RUN도 보존했다. [실행·증거](../testing/runs/20261104-workflow-diagram-rightward.md). localhost:8766에서 최신 자산 제공을 확인했다. 실제 ACON/회사 인수는 별도이며 후속 UI 커밋은 아직 고정하지 않았다.

## 2026-11-03 · Windows 빌드 실행 정책

RQ-44/T-126/REG-0036. build.cmd에서 자식 PowerShell 프로세스에만 Bypass를 전달하여 build.ps1 로드 시 UnauthorizedAccess를 해결한다. Windows CI 진단에서 PowerShell 7 모듈 경로가 Windows PowerShell의 기본 경로보다 앞서고 Security 모듈 TypeData 중복 오류가 발생함을 확인해, 배치 `setlocal` 안에서 자식 `PSModulePath`를 비워 기본 모듈 탐색을 사용하도록 수정했다. 영구 정책과 부모 환경은 변경하지 않는다. 로컬 신규4/기존49 PASS·4 SKIP, 실제 CMD 두 UI 빌드 PASS. PR #12 통합 CI는 Linux465 PASS/11 SKIP·브라우저25+18 PASS, Windows235 PASS/3 SKIP·설치 스모크 PASS였고 `0ad952fd036e49601c37fc0d3cae95a5c8cc075d`로 main에 병합했다. 실패 시도와 최종 범위는 [원인·수정·독립 검증 기록](../testing/runs/20261103-build-execution-policy.md)에 남긴다. 회사 그룹 정책·공유 드라이브·장비 인수는 별도다.

## 2026-11-03 · Test 현황 실제 연결 보기

RQ-49/D-50. 실행기 설치 전 실제 연결 보기·미설정/미연결 상태·빈 목록·새 실행 차단을 추가했다. Mock 기록 보존, DB schema 변경 없음. 새 Astra 최종 APPROVED. 별도 GPT-6-sol GUI181 PASS·두 UI 빌드 PASS·Chrome1 PASS, 주 작업자가 REG-0032를 발견해 화면 전환 시험을 강화하고 재시험했다. REG-0031 오프라인 중단 차단도 수정했다. [실행 기록](../testing/runs/20261103-live-test-view.md)에 초기 실패·제약과 GitHub Actions Linux/Windows 성공을 보존한다. PR #11을 `01e497167aff7e5f0ae64567a6ce63915b4f6902`로 main에 병합했다. 실제 회사 장비는 실행하지 않았다.

## 2026-11-03 · Windows 직접 실행 진입점

RQ-48/T-139/REG-0030. 사용자 회사 PC에서 Get-Content·CMD dir Z:·직접 py -3 마법사 실행 성공을 확인했다. 이전 드라이브 단절 단정은 철회하며 실제 CMD 오류 원인은 미확정이다. setup.cmd/setup.ps1은 절대 Python 파일을 직접 호출하고 build.cmd의 공유 경로 추정/재연결도 제거한다. [독립 검토·시험 기록](../testing/runs/20261103-direct-windows-launch.md)에 근거를 남긴다. 회사 공유 폴더의 새 CMD/빌드 인수는 사용자 확인 전 미완료다.

## 2026-11-03 · 실제 연결 설정 마법사

RQ-48/D-49. Linux `scripts/setup.sh`, Windows `scripts/setup.cmd`/`setup.ps1`의 단계별 입력·저장/변경·재실행·설치/빌드·실행기/SSH 점검·선택적 이미지/manifest 메뉴를 구현했다. 토큰은 DPAPI/소유자 전용 파일로 분리하며 기존 JSON 추가 필드·DB·Mock 이력을 보존한다. 새 Astra 리뷰 APPROVED, 별도 GPT-6-sol 모의 시험과 CI는 [실행 기록](../testing/runs/20261103-setup-wizard.md)에 기록한다. 실제 SSH/보드/퓨징을 대신 실행하지 않았으며 T-141은 NOT_RUN이다. 초기 프로세스 정리/설정 일관성/호환성 지적은 REG-0029에 남긴다. 최종 CI head96e3a02에서 Linux459/통합UI24/단독UI18·Windows221 및 PS5.1/7 독립 배포 모두 PASS. PR #10 main8831df0 머지 완료; 설정/시험 증거는 같은 실행 기록에 보존한다.


## 2026-11-03 · 자동 이미지 퓨징·TC

RQ-47/D-48. 사용자가 구현·요구사항 갱신을 승인했다. Windows 콘솔 reboot lkshell/fast → manifest로 고정한 이미지 배치 → 부팅 준비 → 필수 TC를 동일 BSP Attempt에 연결한다. 기본 수동/Mock/최종 검토 유지. API/worker/UI 및 JSON 데이터 확장, 실제 장비 실행 없음. 별도 Astra APPROVED, GPT-6-sol 관련 Python163 PASS(Windows POSIX2 제외)·T-135 화면1 PASS·두 UI 빌드 PASS이며 최종 CI head145ee98의 Linux413/통합UI24/단독UI18 및 Windows175·PowerShell5.1/7 독립 빌드/설치가 모두 PASS다. PR #9를 main c72c2da로 머지했다. [실행 기록](../testing/runs/20261103-automatic-flash-test.md)에 실패와 재시험을 보존한다. 실제 배치/baud/프롬프트/serial이 미확인이므로 설정은 기본 비활성, T-136 NOT_RUN이다.

## 2026-11-03 · 회사판 코드 이식 절차

DEV-PORT-01 / 문서 전용. [이식 절차·요청문](../porting/README.md), 기능 안내서와 회사 구조·적용 이력 양식을 추가하고 AGENTS/CLAUDE·문서 지도·변경 규칙·구현 계획에 연결했다. 원본 코드·시험 재사용, 회사 추가 기능 보존, 고정 커밋·선행 기능 확인, 부분 적용 이력과 회사 검증 분리를 명시했다.

제품 코드·DB·기존 제품 시험 결과는 변경하지 않는다. 실제 PORT 기능 묶음은 아직 발행하지 않았고 회사 코드 조사·이식·장비 인수·Claude/OpenCode 호출은 수행하지 않았다. 별도 `docs/company-porting-workflow` worktree에서 작성하며 기존 자동 퓨징 작업은 포함하지 않는다. 검사 결과·게시 기준은 [문서 검증 기록](../testing/runs/20261103-porting-workflow.md)을 따른다. 다음 전달 기능부터 PORT 안내서를 작성하고, 회사에서는 COMPANY_MAP/APPLIED를 초기화한다.

후속 병합: 최신 main의 자동 퓨징 기록과 이식 절차 기록이 같은 위치에 추가되어 충돌했으며 두 기록을 모두 보존했다. [병합 검증](../testing/runs/20261103-porting-merge.md)을 수행하고 사용자 지시에 따라 main에 게시한다.

## 2026-11-03 · 결과 우선 화면과 실행 분리

RQ-39/T-112/T-117. 결과 위·접이식 실행 카드 아래, 설정 아이콘 왼쪽 Run 선택, 세션 정보/결과 상세/로그 접기를 구현한다. API/DB/명령/실행 상태 로직 변경 없음. 새 Astra 최종 APPROVED. 별도 GPT-6-sol 두 UI 빌드 및 새 runtime 브라우저18 PASS. REG-0023 키보드 guard 위치와 REG-0024 숨겨진 관찰 모드를 수정했으며 초기16 PASS/2 FAIL과 재시험을 [실행 기록](../testing/runs/20261103-result-layout.md)에 보존한다. Linux CI에서 Dashboard 공통 label 방향으로 인한 REG-0025 정렬 실패(22 PASS/1 FAIL)를 고친 뒤, 최종 head037be8a의 Linux366/통합UI23/단독UI18 및 Windows149·PowerShell5.1/7 빌드/설치가 모두 PASS였다. PR #8을 main4858d8f로 머지했다.

## 2026-11-03 · 확정 TC 명령과 비용 요약

RQ-46/T-127/T-129 및 RQ-42/T-114. Single `python3 tc1.py -p COM7`, Dual `python3 tc_2.py -n n295_sadk -n2 n296_sadk`를 신규 Windows 프로파일 기본값에 반영한다. 선택 보드의 node 필드와 엄격한 노드명 쌍 치환을 추가하고 python/python3 모두 고정 Python 경로로 치환한다. 저장 프로파일/Mock/기존 COM 계약 유지, DB 스키마 변경 없음. Run/TC 토큰·비용 상세는 기본 접힘이며 진행률 아래 완료 횟수·비용을 요약한다. 미집계·부분 집계·0을 구분한다. 새 Astra/별도 GPT-6-sol 결과는 [실행 기록](../testing/runs/20261103-confirmed-commands-costs.md)에 남긴다. 실제 회사 TC/COM/노드 연결 인수는 미수행이다. 로컬 GUI Python149/단독UI17/두 UI 빌드 PASS. Astra P1인 Manager python3 거부 REG-0022를 수정하고 재시험했다. 로컬 통합 UI fcntl BLOCKED는 보존하고 Linux CI 전체366/통합UI22/단독UI17 PASS, Windows149 및 PowerShell5.1/7 빌드·설치 PASS를 확인했다. Astra 최종 APPROVED. PR #7의 ecc5fd5를 main 0f71a1f로 머지했다.

## 2026-11-03 · 같은 행 전체 선택과 드래그 순서 변경

RQ-39/T-111/T-125. 전체 선택과 이름의 같은 행 배치를 명시적으로 검증하고 TC 위아래 이동 버튼·미사용 로직/스타일을 제거한다. 드래그 순서 변경·Preflight 무효화·기존 Run 불변과 반복 설정은 유지한다. 데이터/API/외부 실행 변경 없음. 새 Astra APPROVED, 별도 GPT-6-sol 두 UI 빌드·단독 브라우저16 PASS. 코드 해시 일치를 주 작업자가 확인했다. [실행 기록](../testing/runs/20261103-drag-only.md). T-111 전체 인수 INVALIDATED는 유지하며 이번 드래그 회귀 PASS와 구분한다.

## 2026-11-03 · TC 필터와 이름 옆 전체 선택

사용자 후속 요청 RQ-39/D-47/T-125. 검색칸 옆에 작은 전체/Single/Dual 유형 필터를 배치하고 전체 선택은 이름 제목 옆으로 이동한다. 전체 선택·부분 선택·필터 밖 선택·실행 순서와 이름 정렬의 독립 동작을 유지한다. 데이터/API/실행기 변경 없음. 새 Astra 검토 세션과 별도 GPT-6-sol 시험 세션의 결과는 [실행 기록](../testing/runs/20261103-compact-catalog.md)에 남긴다. 최종 Astra APPROVED, 두 UI 빌드와 단독 브라우저16 PASS. 최소240px·기본300px·모바일375px 배치 검증 PASS. 최소 너비 헤더 겹침 REG-0021을 수정하고 재검증했다.

## 2026-11-03 · 빌드·전체 선택·Windows 공유 TC 실행기

사용자 요청 RQ-39/44/46, D-47. `scripts`의 Windows/Bash 화면 빌드 진입점, 필터 범위 TC 전체 선택, Linux Dashboard→SSH 터널→Windows Python 실행 경로를 구현했다. Windows 공유 파일을 로컬 snapshot으로 고정하고 실제 COM 인자를 전달한다. Mock/실행기 DB를 분리하며 실제 Job 자동 반영은 이미지/매핑 증거가 없어 계속 비활성이다. 코드/모의 시험 범위이며 실제 Linux/회사 TC/COM 실행은 사용자 수행이다.

사용자 지정에 따라 새 Astra 세션이 구현을 검토하고, 다른 GPT-6-sol 세션이 시험만 수행하며 주 작업자가 실패를 수정·재시험 요청한다. 초기/실패/재시험과 코드 기준은 [이번 실행 기록](../testing/runs/20261103-windows-runner.md)에 보존한다. 최종: Astra 코드 리뷰 APPROVED, 별도 GPT-6-sol 로컬 Python133/브라우저16 및 빌드 PASS. 같은 코드 0ad590d의 CI Linux350/통합UI21/단독UI16, Windows133 및 PS5.1/7 오프라인 패키지 PASS를 확인하여 PR #6을 a80371c로 main에 머지했다. 독립 Claude 검토와 실환경 인수 T-130은 미실행이다. [설정·실행 안내](../gui_test/WINDOWS_RUNNER.md).

## 2026-11-03 · 최신 main과 PR #4 충돌 해결

사용자 지시로 clean main을 `2e2d24b`에서 `50ecbea`로 업데이트하고 Windows 빌드·공통 명령 PR #4에 병합했다. 14개 충돌에서 최신 TC 작업 화면/반복/Retry/사용량·실행 대상과 명령 snapshot을 함께 보존했다. 겹친 PR 요구사항/시험은 RQ-44~45/T-119~124로 재배정하고 과거 실행 문서는 보존한다. 새 명령+반복 통합 시험 및 설정 탭 브라우저 회귀를 추가했다. DB 이전·운영 데이터 변경·실제 외부 실행 없음. [검증 증거·환경 실패·원인/수정](../testing/runs/20261103-merge.md)을 따른다. Windows 전체 Python 결과와 Linux CI를 구분하며 과거 PASS를 새 코드 전체 PASS로 승격하지 않는다.

최종: 코드 `d551492`의 CI 전체 PASS를 확인하고 PR #4를 `104e729`로 main에 머지했다. Linux Python331 / Dashboard 브라우저18 / 단독 브라우저13 PASS, Windows GUI114 및 PowerShell5.1/7 독립 빌드·오프라인 설치 PASS. [최종 CI 실행 기록](../testing/runs/20261103-merge-ci.md), T-119~124 PASS, REG-0015 VERIFIED. 로컬 main도 동기화했으며 실제 BSP/장비/회사 환경 인수와 Claude 독립 검토는 미실행이다.

기준일: 2026-10-11

| 항목 | 상태 | 근거/다음 작업 |
|---|---|---|
| 기존 운영 정책 수집 | COMPLETE | 종합 계획 v0.8 기준, 사용자 후속 문서 요청 반영 |
| 구현 인수인계 문서 | WRITTEN | AGENTS/CLAUDE 및 분리 문서. 문서 검사는 testing/DOC_VALIDATION.md 참고 |
| Claude 검토 | NOT_REVIEWED | 실제 Claude 검토 결과 없음 |
| P0~P7 제품 구현 | NOT_STARTED | 애플리케이션 코드/DB/테스트 러너 없음 |
| 제품 테스트 | NOT_RUN | TEST_RESULTS.csv 초기 상태 |
| Linux·에이전트 실제 연동 | NOT_VERIFIED | OpenCode/Codex 설치는 사용자 진술; 실제 호출 미확인 |
| 보드 시험 | NOT_RUN | 초기 수동 방식 확정, 실제 보드/시험 기준 미설정 |
| Jira 실제 연동 | NOT_VERIFIED | 직접 설정/MCP 선택 정책만 확정 |
| 정상 제품 기준 버전 | NONE | 검증된 코드 기준 아직 없음 |

다음 구현 작업: P0 환경·설계 확인 후 P1 도메인/저장 계층. 이 기록의 “문서 작성” 완료는 구현 착수나 실제 운영 실행 승인이 아니다.

## 후속 기록 형식

날짜 / 수행자·도구 / 기준 커밋 / 단계 / 변경 요약 / RQ·T ID / 실행 ID / 미해결·차단 / 다음 작업. 과거 기록은 삭제하지 않고 새 항목을 추가한다. “완료”에는 확인 가능한 근거를 붙인다.

## 2026-10-12 · 1차 구현 및 후속 변경

위 2026-10-11 표는 구현 전 이력이다. 최신 상태는 아래와 같다.

| 항목 | 상태 | 구현/검증 범위 |
|---|---|---|
| P1 도메인·영속 기록 | IMPLEMENTED_LOCAL | 명령 중복 방지, 계획/선행 게이트, attempt 이력, SQLite WAL |
| P2 worker·잠금·복구 | PARTIAL | 독립 worker, 공유 수정/빌드 잠금, 불명 실행 재시도 차단. 실제 프로세스 재접속 미구현 |
| P3 화면·설정 | IMPLEMENTED_LOCAL | 진행률, 접이식 모듈 표, 설정 UI/JSON, 질문/명령, 실패 재시도 |
| P4 도구 연결 | PARTIAL | JSON 브리지와 도구 선택·교차 리뷰 정책. 실제 CLI wrapper/인증/세션 live 검증 미실행 |
| P5 수동 시험 | IMPLEMENTED_LOCAL | 사례별 PASS/FAIL만 필수. 기타 입력 선택, 현재 작업 기준 자동 연결. 실제 장비 시험 미실행 |
| 데모 선행 수동 완료 | IMPLEMENTED_LOCAL | 계획 확인 후 선행 모듈별 모의 완료. 실제 모드와 나머지 그룹 거부. T-64~67 |
| P6 판단/Jira | PARTIAL | 내부 판단·의존 대기, 직접/MCP 어댑터, 생성 유실 중복 방지 모의 시험. 사내 연동/자동 상태 polling 미검증 |
| P7 회귀·운영 | PARTIAL | Python 78개 PASS, 브라우저 3개 PASS, UI 빌드 PASS. CI/운영 서비스/실제 인수 미완료 |
| README 사용법 | UPDATED | 설치·실행, Windows SSH, 설정 관리, 결과 등록, 데모 완료, 문제 해결 |
| Claude 검토 | NOT_REVIEWED | 독립 Claude 검토는 수행하지 않음 |
| 실제 Linux·SSH·보드·사내 Jira | NOT_RUN | 환경별 브리지와 실제 시험 필요 |

이번 정책 변경은 RQ-14/15/28과 D-36/37에 연결한다. 기존 테이블 schema_version=1을 유지하며 JSON 결과 필드 추가로 이전 결과를 보존한다. 로컬 코드 내용 식별자와 시험별 PASS, 실패 후 재시험 이력은 [20261012 구현 검증](../testing/runs/20261012-implementation.md)에 기록했다.

남은 범위: 모듈별 세부 DAG, Claude 모듈 제안 diff/승인, 시험 사례 편집, 다중 이미지 묶음, 소스 snapshot OS 격리, 최소 영향 무효화, 실제 프로세스 복구, 다중 사용자 권한. 위 PARTIAL 항목을 전체 완료로 승격하지 않는다.

## 2026-10-12 · 키 없는 진입과 외부 에이전트 보고 계약

- 사용자 요청에 따라 로컬/SSH 접속 키 입력과 로그인 세션을 제거했다. 이전 access-token 파일은 사용하지 않으며 새로 만들지 않는다. 현재 8765 화면에 적용했고 기존 작업 DB는 보존했다. RQ-25/29, D-38, T-68~70.
- 단일 운영자 loopback 연결·Host/Origin/Fetch-Site 검사 및 UI 변경 요청 헤더는 유지한다. 화면을 연 것만으로 업그레이드를 생성하지 않는다. DB 스키마 변경은 없다.
- [외부 에이전트 상태·결과 보고 계약](../design/AGENT_STATUS_CONTRACT.md)을 새로 작성했다. bridge/worker/engine과 대조한 요청·결과 필드, 보고 시점, 오류 분류, 빌드 산출물·별도 리뷰·조정/질문 형식, 설정 절차, 인수 체크리스트를 담았다.
- 기존 에이전트 운영/역할 지침의 입력·출력 필드 목록은 삭제하고 새 계약 링크로 대체했다. 실행 운영 정책·역할 업무·논리 데이터 모델은 각 문서에 유지하며 전송 계약과 구분한다.
- 현재는 단계가 끝나면 JSON 결과를 받는다. 중간 퍼센트·heartbeat·agent push API, 에이전트 판단의 자동 Jira 등록과 변경별 분석 분류 자동 반영은 미구현이다. 이번 문서화로 기능 구현 완료를 주장하지 않는다.
- 검증: Python **87 PASS**, UI **3 PASS**, TypeScript/Vite 빌드 PASS. 문서 JSON 예시 6개 형식 PASS. [실행 기록과 파일별 코드 기준](../testing/runs/20261012-local-entry-agent-contract.md)에 최초 시험 실패와 재시험을 보존했다. T-61~70의 최신 결과를 갱신하고 T-01~60의 전체 인수는 NOT_RUN 유지.
- 실제 Linux·외부 CLI wrapper·SSH·장비·사내 Jira와 독립 Claude 검토는 미실행이다. 다음 외부 연동 작업은 새 계약을 외부 에이전트 프로젝트에 전달해 wrapper를 맞추고 환경별 인수를 수행하는 것이다.

## 2026-10-12 · 오케스트레이터 역할과 전체 문서 동기화

수행: Codex / D-39, ADR-06 / RQ-30~34 / T-71~85 / 범위: 문서만 변경.

| 항목 | 상태 | 내용 |
|---|---|---|
| 오케스트레이터 명세 | DESIGNED | 작업별 Claude 1개, 권한/금지, 이벤트 호출, 입력/제안, 버전/중복/재시작/한도, 새 판단 처리 |
| 모듈 보고 계약 | UPDATED_DESIGN | 현재 v1 유지, 목표 v2의 역할별 필수 보고·판단 후보·호환/실패 규칙 추가 |
| 영향 문서 | UPDATED | 루트 README/AGENTS/CLAUDE, 종합 계획 v0.12, 구조/요구사항/상태/데이터/API/UI/역할/운영, 결정·검토 규칙 |
| 구현 계획 | NOT_STARTED | O1 계약 → O2 영속 상태 → O3 조정 실행 → O4 화면/판단 → O5 실제 wrapper 인수 |
| 제품·DB·설정 | UNCHANGED | 기존 코드/시험 파일 manifest와 동일. 실행 코드·runtime·환경 설정 변경 없음 |
| 신규 제품 시험 | NOT_RUN | 15개 추가, 총 85개. 기존 70개 결과와 과거 FAIL 기록 보존 |
| 문서 검증 | PASS | 링크/추적 ID/CSV·JSON 예시·계약 구분·기존 코드/결과 보존 확인. 아래 실행 기록 참조 |
| Claude/외부 연동 검토 | NOT_REVIEWED / NOT_RUN | 독립 Claude 검토, 실제 Linux/CLI/Jira/장비 신규 인수 미실행 |

새 [오케스트레이터 명세](../design/ORCHESTRATOR_SPEC.md)와 [모듈 보고 계약](../design/AGENT_STATUS_CONTRACT.md)이 외부 에이전트 프로젝트 인계 자료다. 모듈 → worker/DB → 오케스트레이터/화면의 보고 경로를 통일했다. blocking 판단 후보의 접수/보류 원자성, 조정 응답 저장에 의한 자기 무효화 방지, 실패 시 없는 자료를 만들지 않는 규칙도 검토해 반영했다.

문서 검사와 변경 파일별 해시는 [오케스트레이터 문서 검증](../testing/runs/20261012-orchestrator-docs.md)에 기록한다. 이 기록은 신규 기능 구현이나 신규 제품 시험 PASS를 의미하지 않는다. 과거 실행 기록은 수정하지 않는다.

## 2026-10-12 · M0 Claude 수동 오케스트레이터 제공

수행: Codex / D-40, ADR-07 / RQ-35 / T-86~91. 실제 agent 정의, 표준 라이브러리 검사·내보내기 CLI, 가상 입력/결과/근거, 사용 안내를 추가했다. 신규 패키지 66 + 기존 백엔드 87 = 153 PASS, UI 빌드 PASS, 격리 브라우저 3 PASS. [실행 증거](../testing/runs/20261012-claude-agent-package.md)에 파일 해시·개별 결과를 기록했다.

| 항목 | 상태 | 의미 |
|---|---|---|
| M0 수동 호출 패키지 | IMPLEMENTED / LOCAL_TESTED | 준비된 파일→제안→수동 검사. 실제 작업 실행 없음 |
| T-86~90 | PASS | 패키지 구조/입출력/오류/보류 미리보기/독립 배포 검증 |
| T-91 Claude 인수 | NOT_RUN | 사용자가 직접 모델을 호출할 예정. 모델 품질·실제 도구 제한 미확인 |
| O1~O5 / T-71~85 | NOT_STARTED / NOT_RUN | 자동 대시보드 연결·모듈 v2는 이번 패키지와 별개 |
| DB/API/worker/UI | UNCHANGED | 기존 기능 회귀 시험 재실행 |
| GitHub 반영·Claude 독립 검토 | NOT_PERFORMED | 로컬 결과이며 새 PR/머지나 모델 검토 없음 |

사용법은 [Claude 안내](../agents/CLAUDE_ORCHESTRATOR_GUIDE.md)에 모았다. 기존 runtime이나 외부 BSP 프로젝트를 초기화/덮어쓰지 않았다.

## 2026-10-12 · 소스 기준 입력 선택·브리지 기본값

D-41 / ADR-08 / RQ-36 / T-92~95. 소스 기준 빈칸은 새 작업 시 clean new_base Git HEAD를 읽어 고정한다. 기본 브리지 경로, 빈 항목 채우기, 사용자 명령/기존 작업 보존, 누락/권한 점검과 [사용 안내](../agents/ENVIRONMENT_AND_BRIDGES.md)를 추가했다. DB 스키마 변경 없음.

Python 173 PASS, 화면 빌드 PASS, 브라우저 4 PASS. [실행 기록](../testing/runs/20261012-settings-defaults.md)에 증거와 미실행 범위를 기록했다. 현재 8765 화면에도 기본값/자동 기준을 반영하고 기존 job snapshot 보존을 확인했다. 실제 agent/BSP 빌드/원격 연결/Claude 검토는 미실행이며 기본 경로가 설치 성공을 뜻하지 않는다. GitHub 반영 없음.


## 2026-10-12 · N1 작업 폴더 기반 내장 CLI 연결

D-42 / ADR-09 / RQ-37 / T-96~102. 내장 연결을 기본으로 추가하고 기존 JSON 브리지를 고급 호환 모드로 보존했다. 작업 폴더/계정 PATH의 도구 탐지·버전/옵션/로컬 로그인 설정 점검, 기존 역할 Markdown 읽기·job 고정, 도구별 비대화형 호출/구조화 출력 정규화, 등록 빌드/검증/통합 명령·이미지 검증을 구현했다. 별도 bridges 폴더나 사용자 wrapper 제작은 필요하지 않다.

- 코드/설정: backend/settings.py, adapters/native.py·process.py·bridge.py, worker/main.py, domain/engine.py, api/main.py, apps/web/src/main.tsx, config/examples/settings.json.
- DB: 테이블/schema_version=1 유지. 새 설정·job/result JSON 필드 확장, 기존 job snapshot/사용자 브리지 보존. 실행불명은 UNKNOWN·lease 유지, 종료된 연결 실패만 사용자 재시도.
- 화면: 내장 연결 기본, 지침/명령 입력, 접이식 경로/모델/역할 매핑, 도구 점검 상태. 코드 수정/리뷰 세션 분리와 기존 게이트·수동 시험 유지.
- 검증: Python 217 PASS, TypeScript/Vite 빌드 PASS, 브라우저 5 PASS. 최초 화면/프로세스 경계 실패와 수정은 REG-0006~0008 및 [실행 기록](../testing/runs/20261012-native-cli.md)에 보존한다.
- 로컬 8765: 새 API/worker와 UI 적용. 기존 작업 1개의 전체 JSON snapshot 해시 보존, 설정은 데모 유지. 외부 작업 시작 없음.
- 미실행: 실제 Linux/Claude/OpenCode/Codex 모델 호출·BSP 빌드/보드·사내 Jira 인수, Claude 독립 검토. O1~O5 자동 orchestrate·모듈 보고 v2·실제 프로세스 재접속·OS snapshot 격리는 후속 범위다. GitHub 반영 없음(현재 폴더에 .git 없음).

상세 사용법은 [환경 안내](../agents/ENVIRONMENT_AND_BRIDGES.md), 외부 agent 필드 기준은 [보고 계약](../design/AGENT_STATUS_CONTRACT.md) 12절을 따른다. 모의 CLI 프로세스 시험을 실제 모델/하드웨어 인수로 표현하지 않는다.

## 2026-10-25 · GUI Test 모듈

D-43 / ADR-10 / RQ-38 / T-103~108. `feature/gui-test`에서 공통 Python Core/Mock Adapter/SQLite/API/React UI, Windows 단독 관리자, 기존 Dashboard 최소 연결, 자동 결과 이력/재검증/아웃박스, 설치·패키징·CI를 구현했다. 기존 DB와 수동시험·업그레이드 게이트를 보존한다. 회사 TC/RBM/실장비 연결은 미정이므로 운영 실행은 차단돼 있다.

증거 및 실제 수행 결과: [GUI Test 검증](../testing/runs/20261025-gui-test.md). T-108 실제 회사 인수, 자동 로그 정리/현장 DAG 확인, 독립 Claude 검토는 별도 범위다. Mock 결과를 운영 검증 완료로 승격하지 않는다.

## 2026-10-25 · GUI Test 설정 접기·TC 목록·순서 편집

수행: Codex / 기준 커밋 `f7e082fe9d46420e4f36c884cd5831ec77fdb835` / P3 UI / D-44·ADR-11 / RQ-39 / T-109~111.

- 상태: IN_PROGRESS. 사용자 후속 요청 3개와 문서 동기화 요구를 요구사항·결정·화면 설계·시험 목록에 반영했다.
- 변경: 공통 `gui_test/web/TestPage.tsx`, `test.css`; 설정 접기/상태 기억, 소스·Suite 접기, 폴더별 TC 목록 정돈. 드래그 순서 편집을 이어서 구현·검증한다.
- 데이터: 브라우저 접힘 설정만 추가. DB/API/worker 변경 없음. 기존 실행 데이터와 외부 BSP·Jira·장비는 변경하지 않는다.
- 중간 검증: 최초 설정 접기 버전의 두 빌드와 Windows 단독 기존 브라우저 4개 PASS. TC 목록/드래그 추가 후의 최종 검증을 대신하지 않는다. 새 T-109~111은 검증 전 NOT_RUN이다.
- 다음: 드래그 구현, 최종 빌드·격리 Mock 브라우저·화면 확인, 실행 증거와 최신 결과 갱신. 실제 통합/장비 시험과 Claude 검토는 범위 밖이다.

## 2026-10-26 · GUI Test 사용성 변경 검증 완료

위 IN_PROGRESS 항목의 후속 결과: **IMPLEMENTED_LOCAL / WINDOWS_MOCK_TESTED**. RQ-39 / D-44·ADR-11 / T-109~111. 설정 4개 접기·입력 보존·접힘 상태 기억, TC 폴더 부분 선택/펼침/유형 배지/빈 검색, 행 드래그 및 번호 선택을 구현했다. 순서 변경 시 기존 Preflight를 해제하고 완료 Run의 고정 순서를 보존한다.

- 검증: Dashboard·단독 TypeScript/Vite 빌드 PASS. Windows 단독 브라우저 5 PASS, 추가 화면 검사 T-109~111 PASS. 드래그 삽입 표시/취소/같은 위치, 키보드 조작, 새로고침, 375/680px 화면 확인. [실행 기록과 manifest](../testing/runs/20261026-gui-ux.md)에 도구 실패/수정 및 범위를 보존했다.
- 문서: 요구사항·결정·UI 설계·구현 계획·시험 목록·최신 결과·사용 안내를 동기화했다. 작업 중 추가된 `50579ff`의 `docs/gui_test/` 요구사항 원문은 유지하고 해당 지도에 후속 RQ-39 링크를 추가했다.
- 데이터/운영: DB/API/worker 변경 없음. 화면은 기존 8767 서버에 반영됐으며 새로고침으로 적용된다. 시험은 별도 runtime/18767 포트에서 수행했다. 실제 Linux 통합·모델/보드/사내망·독립 Claude 검토는 미실행이고 운영 baseline은 NONE 유지.
- 다음: 변경 내용을 커밋·푸시하고 현재 화면의 사용자 확인을 받는다. 실제 환경 인수는 기존 미완료 범위로 유지한다.

## 2026-11-01 · 로컬 main 업데이트

사용자 승인 계획에 따라 main `2e2d24b`의 코드·문서를 반영했다. 기존 코드/DB/산출물은 `.local-update/20261101T052210Z/`에 복원 가능하게 보관하고 새 DB를 사용한다. 기본 포트 8766·무로그인을 유지한다. Python 284 PASS, 두 UI 빌드 PASS, 백업 복원 PASS. 스크린샷 4개 미동기화, charset-normalizer 설치 미완료, 서버·브라우저는 권한 제한으로 BLOCKED. 소스 갱신과 실행 인수 완료를 구분한다. [실행 기록·제약·복원](../testing/runs/20261101-local-update.md).

2026-11-01 후속: 사용자 재실행 요청 후 bash run.sh로 8766 서버 시작. Chrome에서 무로그인 대시보드와 API 연결됨 확인. 기본 서버/브라우저 접속 차단 해소, 전체 E2E는 미실행. 상세는 20261101-local-update 실행 기록 후속 항목 참고.

## 2026-11-01 · TC 작업 화면 후속 구현

RQ-39 / D-45 / T-109~114. 트리 검색·정렬, 목록 안 드래그(번호 제거), 설정 접기, 검색 패널 숨김·너비 저장, 실패 TC 단독 재실행, 모델별 토큰/비용의 작은 progress·TC 표시를 구현했다. Attempt JSON optional usage 필드 추가; DB 테이블 이전 없음. 사용량은 실제 어댑터 보고만 사용하며 현재 Mock는 모델 호출 없음이다.

GUI Python 69 PASS, 두 UI 빌드 PASS, Chrome 직접 검색/정렬/드래그/접기/패널 너비·숨김 복원/단일 실패 재실행 확인. 격리 전체 자동 E2E는 socket 권한으로 BLOCKED. 실모델 계량·실장비 인수는 NOT_RUN. [실행 증거·실패 이력·남은 범위](../testing/runs/20261101-tc-workspace.md). 서버 8766 재시작/최신 화면 확인. GitHub 게시 없음.

## 2026-11-01 · 설정 통합·반복·탐색기형 목록·실행 대상

RQ-39~41/D-46/T-115~118. 소스·Suite까지 설정 탭 통합, 복귀 버튼/톱니바퀴 toggle/Esc, TC별/전체 반복과 고정 plan/회차별 집계, 32px 행, 열 제목 정렬, 실행 당시 보드 이름/local 표시를 구현했다. DB는 optional JSON만 확장, 이전 Run 호환 유지. [이번 검증](../testing/runs/20261101-repeat-settings.md): GUI Python82 PASS/두 빌드 PASS/Chrome 직접 6회 Mock 반복 및 설정복귀·정렬 확인. 실제 모델·보드/BCM 미연동, 격리 자동 전체 E2E는 기존 환경 제약 유지. 서버8766 최신 버전으로 재시작.

## 2026-11-02 · 요구사항 통합 및 Git 게시

사용자 지시로 RQ-39~43을 최종 기능별로 정리하고, UI·GUI 실행 계약·구조·API·데이터·상태·사용법·시험 계획/문서 지도를 동기화했다. 중간 시안/과거 시험 이력은 보존했다. 현재 코드 전체 Python299 PASS와 두 빌드를 검증했다. GitHub의 기준 main은 로컬 원본과 같은 2e2d24b이며 변경 파일만 별도 브랜치/PR로 반영한다. [게시 검증·포함 범위·실제 미연동](../testing/runs/20261102-publication.md)을 참고한다. 실제 인수와 독립 Claude 검토는 완료하지 않았다.

## 2026-10-28 · Windows GUI Test 전용 빌드

RQ-44/T-119~121. `gui_test/web`의 npm/TypeScript/Vite 설정을 독립시키고 Windows build.ps1/build.cmd 및 standalone ZIP 모드를 추가한다. 기존 Dashboard 빌드와 legacy 통합 patch 모드는 보존한다. DB/API/Run 동작 변경 없음. 실행 증거와 미검증 범위는 [빌드 검증 기록](../testing/runs/20261028-gui-test-build.md)을 따른다.

검증 완료: Python 전체 회귀 289 PASS, 독립 폴더 시험 58 PASS(전체 회귀에서 다루는 Git/Dashboard 2개 제외), Windows PowerShell 5.1/7 독립 빌드·오프라인 설치·CLI smoke·Mock E2E PASS. 위 실행 기록의 커밋과 CI 증거를 기준으로 하며 실장비/회사 환경 인수는 포함하지 않는다.

## 2026-10-28 · TC 실행 명령 템플릿

RQ-45/T-122~124. 공통 Single/Dual argv 프로파일, TC 이름/파일/경로 및 COM 변수, 로컬 저장·미리보기·버전 검사와 Run snapshot을 추가한다. Mock은 명령 치환 결과만 기록하며 실제 명령 실행은 계속 차단한다. 기존 documents/runs JSON을 사용하고 DB schema_version=1을 유지한다. [검증 기록](../testing/runs/20261028-gui-command-templates.md)을 따른다.

명령 템플릿 검증: 전체 Python315 PASS(신규26 포함), 단독/통합 웹 빌드 PASS, 브라우저17 PASS(단독6+통합11), 문서 검사 PASS. 위 검증 기록에 커밋/범위를 명시했다. 실제 명령 실행은 활성화하지 않았다.

## 2026-11-03 · 다이어그램 탭 문서 작성

수행: Codex / 상태: **DESIGN_ONLY / 구현 지시 대기** / RQ-50 / D-51 / T-144~149. 사용자 요청은 문서 우선 작성이며 제품 코드 구현은 승인되지 않았다.

- 작성: [다이어그램 상세 설계](../design/WORKFLOW_DIAGRAM.md), [PORT-001 이식 안내 초안](../porting/PORT-001.md). 가로 상위 흐름·IP 단계 접기/펼치기·현재 단계/진행률·상태 점·진행 선 효과와 전용 폴더/최소 접점을 정리했다.
- 동기화: 요구사항·결정·UI/구조·구현/시험 계획·시험 목록/결과·문서 지도·porting 목록. T-144~149는 전부 NOT_RUN이다.
- 데이터/운영: 코드·DB·설정·실행 중 서비스 변경 없음. 외부 ACON/BSP/장비/Jira 호출 없음. 기존 미추적 다이어그램 산출물은 보존했다.
- 미확정: ACON 상태 제공/만료 기준, 6개 서버 단계를 5개 표시 단계로 대응하는 세부 구현, 회사 UI/데이터 구조. PORT의 코드 커밋·실행 명령·시험 증거는 구현 후 고정한다.
- 문서 검사와 범위: [작성 기록](../testing/runs/20261103-workflow-diagram-docs.md). 제품 검증·회사 인수·Claude 독립 검토는 수행하지 않았고 운영 baseline을 변경하지 않았다.
- 다음: 사용자 구현 지시 후 adapter/fixture부터 구현·검증하고 코드 기준을 고정하여 이식 안내서를 완성한다.

## 2026-11-03 · 다이어그램 문서 후속 리뷰

수행: Codex / RQ-50·D-51 / **DESIGN_ONLY 유지**. 사용자 요청으로 동작·효율성·연동 관점에서 문서와 현재 코드를 대조하고 문서를 보완했다. 별도 컨텍스트 리뷰·실제 검사 결과는 [새 리뷰 기록](../testing/runs/20261103-workflow-diagram-review.md)에 남긴다.

- 보완: 연결 점/실행 표시 분리, 화살표별 게이트/활동 의미, 현재 단계·유효성·취소 중·자동 Test 판정, snapshot 조회 관찰/선택 세대·역순 응답, 순수 adapter와 앱 의존 방향, 100개 규모·비활성 탭 비용·격리 호스트 시험.
- 동기화: 상세 설계·PORT-001·요구사항/결정·UI/구조·구현/시험 계획·T-144~149 목록/CSV·문서 지도. 시험 상태는 전부 NOT_RUN이다.
- 현재 제약: ACON 계약/회사 구조 미확정, 기존 N/A 집계/완료와 목표 정책의 차이. 호스트 online/updated_at만으로 새 표시 요구를 충족하지 못하므로 향후 최소 연결 변경에 관찰 정보와 refresh 보호도 포함한다.
- 제품 코드·DB·설정·서비스·외부 연동 변경 없음. 이전 작성 기록/제품 시험 이력과 기존 미추적 시안 산출물은 보존했다. 구현 착수는 별도 사용자 지시 대기다.
- 별도 세션 재검토: 문서 설계 범위 APPROVED. 영구 pending 복구·명령 충돌 복구를 포함한 모든 snapshot 유입 보호·실제 이력 크기 측정 권고를 추가 반영했다. 문서 정합성 대체 검사와 diff 공백 검사는 PASS, Python 표준 검사기는 참조 실행 파일 누락으로 BLOCKED다. 제품 시험/구현 승인을 의미하지 않는다.

## 2026-11-03 · 다이어그램 탭 구현

RQ-50 / D-51 / T-144~149. 후속 사용자 구현 승인으로 `workflow_diagram/`의 순수 adapter·화면 타입·독립 화면/CSS·조회 보호·시험을 작성하고 `apps/web/src/main.tsx`와 `tsconfig.json`을 연결했다. 이전 문서 전용 기록은 이력으로 보존한다.

- 표시: 상위 네 노드 가로 흐름, IP별 접기/펼치기와 5단계, code/build 보존, 서버 진행률·유효 결과·연결 점/실행 상태 분리, 활동 경로별 모션, 숨김/모션 줄이기·일시정지 지원.
- 연동: 기존 polling 재사용, 5초 읽기 제한시간·이벤트 실패 분리·세대/순서/version 보호·명령 충돌 복구 공통 수용 경계. 새 작업/대상 전환 시 펼침 초기화, 일반 탭 왕복은 유지한다.
- 데이터/운영: DB·worker·설정·BSP 실행 정책 변경 없음. 실제 ACON 근거 미제공은 확인 불가다. 기존 미추적 시안과 작업 도중 별도로 바뀐 `scripts/build.cmd` 및 `.runtime-gui/`는 건드리지 않았다.
- 검증 완료(로컬 모의): 별도 Sol High 코드 리뷰 APPROVED, Luna Low 실행 전체 32 PASS(단위·브라우저·실제 앱 route mock), 두 UI 빌드와 전용 폴더 격리 production 빌드 PASS. 100개 표시 39.6ms/모두 펼침 134.3ms, 탭 왕복 추가 조회 0·비활성 실제 렌더 증가 0. 초기 Vite/esbuild sandbox 차단과 재시험·시각 확인 근거는 [실행 기록](../testing/runs/20261103-workflow-diagram-implementation.md)에 구분한다.
- 문서/이식: 실제 파일·의존성·명령·검토 근거를 [PORT-001](../porting/PORT-001.md)에 반영했다. 미커밋 코드를 고정 커밋으로 표시하지 않으며 회사/ACON T-149와 운영 baseline NONE은 유지한다.

후속 커밋·게시 승인: 사용자의 커밋/푸시 지시로 구현·시험·문서를 `199b04b5c080e41ec9794326828fbc4874cef633`에 고정하고 PORT-001에 전달 기준을 기록했다. 코드/시험 내용은 검증 시점과 같으며 후속 변경은 기준 기록 문서뿐이다. 별도 scripts/build.cmd·실행 데이터·기존 시안은 포함하지 않는다. 회사/ACON 인수와 운영 baseline은 그대로다.


## 2026-11-04 · 전체 탭 애니메이션

사용자 요청 / RQ-19·20·39·50 / T-151. Emil 기준 변경표를 먼저 제시한 뒤 버튼 120ms, 모달 200ms 진입, transform 진행률 180ms, 즉시 탐색·카메라, 단일 화살촉 1200ms와 키보드/reduced-motion을 구현했다. DB/API·실행 정책 변경 없음. 공유 폴더 43개 회귀 PASS. 게시용 독립 worktree 41개 회귀와 두 빌드 PASS. 검증 범위·초기 실패와 제약은 [실행 기록](../testing/runs/20261104-ui-motion.md)에 기록했다. 별도 레이아웃 작업을 보존하고 모션 변경만 게시한다.

## 2026-11-04 · main 동기화와 이식 안내

작업 브랜치를 원격 main `ab4580c36f1aad2ab627a1f12beb440da7004845`에 동기화했다. 이전 미커밋 소스와 문서는 stash `11a8d299b8f70cca7b850d242e007b361b4e0839`에 보존하고 이미 통합된 main 코드와 시험 기록을 기준으로 사용한다. [PORT-001](../porting/PORT-001.md)과 [PORT-002](../porting/PORT-002.md)는 현재 전달 코드와 역사적 증거를 구분한다. 로컬 Chrome 회귀 51 PASS, 두 빌드 PASS, 독립 코드·문서 리뷰 APPROVED. 범위와 증거는 [실행 기록](../testing/runs/20261104-ui-finish.md)에 남긴다. 실제 외부 연동·회사/실장비 인수는 NOT_RUN이다.

## 2026-11-06 · TC 목록 읽기 제한시간

RQ-58/D-62/REG-0071. **IMPLEMENTED / VERIFICATION_PENDING / NOT_REVIEWED**. 목록 전용 기본100초·1~600초 설정 helper와 runtime 공유, normal/live 설정 API, WindowsRemote 요청별 timeout 및 소스 마법사 진행 표시·로컬 설정·임시 CLI 인자를 구현했다. 웹 소스 설정과 목록 로딩 표시는 별도 UI 담당자가 구현한다. 연결 설정·DB schema·소스 version·TC 실행·lease를 유지한다.

새 회귀 시험 작성·독립 실행·독립 리뷰는 각각 별도 담당자에게 배정했다. 실제 결과를 확인하기 전에는 PASS/APPROVED로 기록하지 않는다. [실행 기록](../testing/runs/20261106-catalog-timeout.md)과 [PORT-005](../porting/PORT-005.md)에 검증·고정 커밋 후속 기록을 남긴다. 원본 기준 `0a378cda23262cafaa8f962c3c7eae5765a18755`, 이번 변경은 미커밋이다. 사용자 수정 예제·`.vscode/`와 승인된 Runner ZIP/EXE를 건드리지 않았다. 기존 EXE 메뉴4의5초 동작은 남으며 새 Linux 호출자/웹과 기존 Runner 서버 호환 범위만 갱신한다. 실제 회사/SSH/TC/장비/Jira 인수와 운영 baseline은 변경하지 않는다.

## 2026-11-06 · GUI 호스트 이식·중복 정리

RQ-57/D-61/DEVPORT02. 사용자 승인 범위에서 공통 Python/호스트 조립 경계, public UI·host adapter·공통 CSS/token, 명시적 source-only package target/manifest·독립 문서를 로컬 구현·검증했다. [PORT-004](../porting/PORT-004.md)의 대상 코드 커밋은 `16882f497bce09b767ba71f0df1f7b92cfb53e95`이다. 최초 구현에 포함된 변경을 검증한 당시 작업 트리 기준 T-183~189 로컬 PASS·독립 리뷰 APPROVED를 [기존 실행 기록](../testing/runs/20261106-portability.md)에 보존한다. [병합 코드 검증](../testing/runs/20261106-portability-merge.md)은 별도 독립 리뷰 APPROVED와 로컬 재시험·Linux CI 대기 범위를 기록한다. 기존 RQ-55/56·사용자 설정·approved Runner ZIP·실패 이력은 보존한다. 실제 회사 UI·API/SSH/TC/보드·Jira 인수와 T-190은 NOT_RUN이다.

## 2026-11-07 · RQ-60 / D-64 BSP 플러그인 연동

최초 요청은 문서만 대상이었고 후속 지시로 문서 수정·검토 완료와 컨텍스트 압축 후 구현이 승인되었다. [설계](../design/BSP_UPGRADE_PLUGIN_INTEGRATION.md), [요청서](../agents/BSP_UPGRADE_PLUGIN_REQUEST.md), [PORT-007](../porting/PORT-007.md)의 독립 Astra ExtraHigh 재검토는 APPROVED이며 승인된 설계 인계를 완료하고 새 컨텍스트의 Sol High 구현을 시작한다. 직접 컨텍스트 압축 도구가 없어 실제 압축은 수행하지 않았고 문서 인계로 진행한다. API와 프로토콜은 DRAFT이며 구현 완료가 아니다. [작업 기록](../testing/runs/20261107-bsp-upgrade-integration-docs.md)에 검토·문서 검사 근거를 남겼다. T-200~209는 NOT_RUN, baseline은 NONE이며 실제 보드·모델·운영 실행은 승인되지 않았다.

후속 구현 상태: RQ-60 로컬 구현과 독립 Sol High 코드 리뷰 APPROVED, Luna Low 모의 검증 및 전체 Dashboard 빌드를 완료했다. 구현 커밋 `1a18ea6fab8b1caead3935ce70cb1e30153d631b`과 검증 스냅샷은 38개 파일 대조에서 차이가 없었다. 고정 커밋 기반 최종 패키지 빌드와 Windows Runner smoke 10 PASS를 완료했다. T-200~207 로컬 범위 PASS, T-208은 Linux 설치·복원 미실행으로 NOT_RUN, T-209 회사 인수 NOT_RUN이다. [구현 검증 기록](../testing/runs/20261107-bsp-upgrade-integration.md)에 최초 실패·재시험과 제한을 기록한다. 운영 baseline은 없으며 실제 회사 장비·모델·운영 실행은 승인되지 않았다.

## 2026-11-07 · RQ-61 / D-65 편집 가능한 Windows Runner

[계획](../design/EDITABLE_WINDOWS_RUNNER_PLAN.md), [PORT-008](../porting/PORT-008.md), [검증 기록](../testing/runs/20261107-editable-windows-runner.md). 원본 기준 `0178d045db16526560a155f05693c1f2dc0bbb47`, 최종 코드 `b42cacd1c110fd3ed0bd4898de51a3ccc3274b99`. 독립 리뷰 APPROVED, 집중 회귀 207 PASS / 7 SKIP, backend 494 PASS / 28 warnings, 수정 후 빌드 시험 34 PASS, 오프라인 빌드와 실제 ZIP smoke PASS다. T-210~216 로컬 PASS, 실제 회사 SSH·COM·장비 인수 T-217 NOT_RUN, 운영 baseline NONE이다.

## 2026-11-07 · 문서 지도 이력 보존

기존 문서 지도 내용을 원문과 링크로 보존한다. 상태는 기록 시점 기준이다.

2026-11-06 RQ-55/D-59 Test 설정 간결화: [공통 화면 명세](../design/UI_SPEC.md), [실행·독립 리뷰 기록](../testing/runs/20261106-compact-test-settings.md). 전역 환경 설정과 Test 현황 내부 설정을 같은 단일 카드·항목 콤보·기본값으로 제공하며 상세 입력은 필요할 때 펼친다. TC 목록·실행·결과는 Test 현황에만 유지한다.

2026-11-06 RQ-57/D-61/DEVPORT02: [GUI host·UI 이식 계약](../design/UI_PORTABILITY.md), [고정 코드 기준 PORT-004](../porting/PORT-004.md), [기존 작업 트리 기록](../testing/runs/20261106-portability.md), [병합 코드 검증](../testing/runs/20261106-portability-merge.md). --base 누적 patch는 폐기하고 명시적 source-only host target을 사용한다. 병합 코드 독립 리뷰 APPROVED, 로컬 시험과 Linux CI 대기 범위는 실행 기록에 구분하며 회사 인수 T-190은 NOT_RUN이다.

2026-11-06 TC 소스 설정 RQ-56/D-60: [소스 준비·실행 계약](../design/GUI_TEST_CONTRACT.md), [소스 편집 화면](../design/UI_SPEC.md), [실행·독립 리뷰 기록](../testing/runs/20261106-settings-sync.md). 서버 폴더 또는 GitHub/Gerrit clone URL을 확인하고 실제 ref를 선택·적용한다. Runner 연결과 소스 준비를 구분하고 legacy/Mock/실제 연결 및 과거 Run의 고정 기준을 보존한다.

2026-11-06 전체 설정·탭별 편집 공유 RQ-55/D-59: [화면 명세](../design/UI_SPEC.md), [요구사항](../requirements/REQUIREMENTS.md), [설정 동기화 실행·독립 리뷰 기록](../testing/runs/20261106-settings-sync.md). BSP 폼과 GUI 편집기를 유지하여 미저장 입력을 공유하고 그룹/전체 접기를 제공한다. 보기 모드는 환경 설정과 Test 현황 내부 설정에서 같은 선택을 편집하며 명시적 적용/재로드를 유지한다.

2026-11-06 O1~O4·모듈 v2·복구: [현재 구현/도입·백업 절차](../agents/ORCHESTRATION_V2_OPERATIONS.md), [로컬 검증·독립 리뷰 기록](../testing/runs/20261106-orchestration-v2.md). 기본 v1·조정 OFF이며 새 job에만 opt-in한다. 실제 Linux/모델/장비/Jira 인수와 운영 baseline은 미완료다.

2026-11-05 GUI Test 구조 분리 RQ-54/D-57: [앱·Python·공유 UI 경계](../design/GUI_TEST_LAYOUT.md), [독립 Windows 빌드·설치](../gui_test/WINDOWS_BUILD.md), [검증·독립 리뷰 진행 상태](../testing/runs/20261105-gui-test-layout.md). 소스는 `backend.gui_test.*`, 설치 wheel은 기존 `gui_test.*`이며, 이전 한 폴더 복사는 세 경로 독립 내보내기로 대체한다.

2026-11-05 Test 현황 후속: [모듈별 TC 자동 목록·서버 문맥 검증](../design/MODULE_TC_SELECTION.md), [TC 소스 Git 계약](../design/GUI_TEST_CONTRACT.md), [화면 명세](../design/UI_SPEC.md), [현재 구현·검증 기록](../testing/runs/20261104-test-results-cleanup.md). 모드 선택의 환경 설정 전용 배치는 위 RQ-55의 공유 편집으로 대체하며 실제 Runner/장비 인수는 로컬 시험과 구분한다.

Windows Runner 포터블 EXE: [사용·빌드 안내](../gui_test/WINDOWS_RUNNER_PORTABLE.md), [패키징 설계](../design/WINDOWS_RUNNER_BUNDLE.md). RQ-51/D-53의 로컬 빌드·모의 검증과 회사 인수 T-160를 구분한다.

현재 전달 코드 기준은 `ab4580c36f1aad2ab627a1f12beb440da7004845`다. [다이어그램 이식](../porting/PORT-001.md), [종합 화면·공통 모션 이식](../porting/PORT-002.md)을 참조한다. 이전 다이어그램 검증 이력: [화이트 테마·37개 회귀](../testing/runs/20261104-workflow-diagram-light-groups.md), [배율·36개 회귀](../testing/runs/20261104-workflow-diagram-zoom.md), [오른쪽 펼침](../testing/runs/20261104-workflow-diagram-rightward.md). 회사/ACON 인수는 별도다.

별도 생성한 과거 참고 자료는 [다이어그램 디자인](../diagram-design-20261103/README.md), [시스템 다이어그램](../system-diagram-20261103/README.md)에 보존한다.

실제 사용 시작: [단계별 Linux/Windows 설정 마법사](../gui_test/SETUP_WIZARD.md). 설치·빌드·입력 저장/변경·보호된 토큰·연결 점검·이미지 설정을 제공한다.

회사판으로 기능을 가져갈 때: [이식 절차·Claude/OpenCode 요청문](../porting/README.md). 해당 기능 안내서와 회사 구조 차이·적용 이력부터 확인하고 관련 코드·시험·설계로 범위를 넓힌다. 일반 원본 개발의 읽기 순서는 아래와 같다.

2026-11-03 다이어그램 탭 **로컬 구현·모의 검증 완료**: [RQ-50 상세 설계](../design/WORKFLOW_DIAGRAM.md), [PORT-001 이식 안내](../porting/PORT-001.md), [32개 시험·두 빌드·독립 리뷰 결과](../testing/runs/20261103-workflow-diagram-implementation.md). 이전 [문서 작성·검사 기록](../testing/runs/20261103-workflow-diagram-docs.md)은 설계 당시 이력으로 보존한다. 실제 회사/ACON 인수 T-149는 별도다.

후속 [동작·효율성·연동 리뷰](../testing/runs/20261103-workflow-diagram-review.md): 현재 코드와 대조해 상태/연결 표시·조회 신선도·호스트 접점·100개 모듈 효율/이식 시험 기준을 보완했다. 문서 개선이며 제품 구현·회사 인수 완료가 아니다.

2026-11-03 최신 추가: [Windows 공유 TC 실행기](../gui_test/WINDOWS_RUNNER.md), [빌드 스크립트](../../scripts/README.md), [사용자 요구사항 RQ-46](../requirements/REQUIREMENTS.md), [D-47 결정](../governance/DECISIONS.md), [검토·시험 기록](../testing/runs/20261103-windows-runner.md).

기준일: 2026-10-12. 로컬 1차 구현의 실행 방법은 [루트 README](../../README.md), 실제 구현/검증 범위는 [진행 기록](../implementation/WORK_STATUS.md)을 따른다. 문서 작성 완료와 제품 구현 완료는 별개다. 이 문서 묶음은 기존 계획 v0.8의 운영 정책을 유지하고 구현 가능한 상세안으로 분리했다. 기술 선택은 별도 채택 기록 전까지 제안이다.


## 2026-11-08 · PR #5 게시 완료 기록 복구

RQ-39~43의 TC 작업 화면/반복/결과 추적 및 관련 문서는 PR #5로 이미 main 병합됨을 재확인했다. 당시 CI는 Python299, Dashboard 브라우저17, 단독 GUI12 및 Windows 패키지 PASS다. REG-0014도 동일 시험으로 재검증 완료했다. [고정 코드·병합·CI와 범위](../testing/runs/20261108-publication-closeout.md). 이 항목은 과거 게시 완료 기록이며 이후 main의 제품 상태나 최신 시험 판정을 대체하지 않는다.


## 2026-11-10 · 환경 탭 색상·최하단 저장 조작

RQ-55/REG-0077. Test 카드의 강조·텍스트·테두리를 대시보드 호스트 테마로 통일하고 BSP 저장/점검을 Test 설정 아래로 이동했다. 단일 BSP 폼과 GUI 개별 저장 범위, 접기/문맥별 draft를 유지한다. DB/API 변경 없음. Dashboard 빌드, 기존 설정 브라우저12 및 로컬 시각 수용1 PASS. 1360/375px 캡처 확인. 독립 리뷰 NOT_REVIEWED, 외부 인수 NOT_RUN이며 Git 게시/커밋은 수행하지 않았다. [명령·초기 환경 실패·재시험 근거](../testing/runs/20261110-settings-appearance.md).


2026-11-10 PORT 누락 보완: 같은 변경 단위에서 회사 이식 안내 갱신을 빠뜨린 것을 확인하고 [PORT-004](../porting/PORT-004.md)에 호스트 테마/폼/footer 접점·파일 해시·선행 조건·복원·검증·회사 확인사항을 추가했다. 이식 목록도 후속 준비 상태로 연결했다. 기존 고정 전달본과 미커밋 후속을 구분하며 코드 고정·독립 리뷰·회사 인수를 완료로 표시하지 않는다.


2026-11-10 사용자 커밋·푸시 지시 후 UI 코드를 `7cdc9fb6bcea18bd8f15ce7d8a72bb584a1e6b01`으로 고정했다. 코드/기존 시험의 SHA256이 로컬 PASS 기준과 동일함을 재확인하고 PORT-004·이식 목록·REG-0077·T-169~175 결과를 같은 대상에 연결했다. 위의 미커밋/고정 대기 표현은 당시 이력이다. 문서 검사와 Git diff 검사를 다시 수행하고 코드·문서를 원격 main에 반영한다. 실제 원격 게시 결과는 Git ref 확인을 기준으로 보고하며 독립 리뷰/회사 인수 상태는 변경하지 않는다.

## 2026-11-10 · 플러그인 테스트 대시보드 조회 설계

사용자는 bsp-upgrade 플러그인 테스트 진행을 대시보드에서 바로 확인하기를 요청했으며 구현은 별도 지시 전까지 금지했다. [설계 계획](../design/PLUGIN_TEST_DASHBOARD_MONITOR_PLAN.md)에 같은 테스트 서비스의 읽기 전용 조회, 진행 Run 자동 선택·전역 요약, 중복 GUI Worker 방지, identity·단절·동일 version 로그 갱신, 예상 파일/DB 영향·단계·검증·미결정을 정리했다. 조사 시점 HEAD `b93751a60798a39426ba1738ee3bdb71c9709cf1`. 상태 DESIGN_ONLY / IMPLEMENTATION_NOT_STARTED / 독립 검토 NOT_REVIEWED. 제품 코드·설정·DB·설치물 변경과 제품/장비 시험은 수행하지 않았고 실제 회사 시험은 사용자가 수행한다. 새 PORT와 구현 고정 커밋은 구현 이후 준비한다.

문서 검사 `python3 docs/testing/validate_docs.py` PASS(상대 링크 1,169·요구사항 61·시험 217·오류 0), `git diff --check` PASS. 제품 시험과 회사 인수의 근거로 사용하지 않는다.

## 2026-11-10 · 전체 대시보드 다운로드·자동 기동 설계 확장

후속 대화에서 사용자는 Test 화면을 넘어 현재 대시보드 전체를 포함하는 범위를 확인하고, 플러그인 설치/시작 때 다운로드해 설정에 따라 자동 실행하는 방식을 제안했다. [기존 계획](../design/PLUGIN_TEST_DASHBOARD_MONITOR_PLAN.md)을 전체 Dashboard UI/API/Worker의 고정 릴리스 설치·재사용, 서비스 관리, 설정 소유/revision, 단일 실행 관리자, 업데이트 유예·복원 중심으로 갱신했다. 이전 별도 GUI 서비스 조회 중계는 기본안에서 제외하고 당시 설계 기록은 보존한다. 실제 회사 plugin의 상태/배정/설치 접점과 배포 원본은 미확인이다. 기술 선택은 검토안이고 구현 승인은 없으며 DESIGN_ONLY / IMPLEMENTATION_NOT_STARTED / 독립 검토 NOT_REVIEWED를 유지한다. 제품 코드·설정·DB·설치물·이미지 생성과 제품/장비 시험은 수행하지 않았다.

확장 설계 문서 검사: `python3 docs/testing/validate_docs.py` PASS(상대 링크 1,169·요구사항 61·시험 217·오류 0), `git diff --check` PASS. 변경 범위는 계획·문서 지도·진행 기록의 Markdown 3개 파일이며 제품 시험은 NOT_RUN이다.
## 2026-11-12 · Windows Runner 설정 편의와 EXE 배포 종료

RQ-62/D-66/REG-0078. 기준 `5c6310f4a2fce255149801a4fc6403a5037bba51`, 대상 코드 `55447f87f3241df76a7a110c130252b73b29c941`. fastboot 경로/serial 읽기 전용 탐색, 단일 대상 자동 선택과 다중/변경 대상 명시 매핑, 공통 콘솔 입력/권장 개행, 명령·준비 로그 구분을 구현했다. 사용자 제공 `login :` 기본값과 TC root 로그인 역할을 반영하고 PORT-007/008·플러그인 패키지 안내를 갱신했다. 실제 lkshell 준비 프롬프트는 미확인이다. DB/API/런타임 실행 코드·의존성 변경 없음.

사용자 추가 지시에 따라 추적 EXE ZIP·체크섬을 제거하고 새 EXE를 생성하지 않았다. 웹 재빌드만으로 Runner를 재설치하지 않으며 편집 소스 갱신은 해당 파일 백업·선별 반영·정상 재시작을 안내한다. 집중 설정/플러그인 모의 62 PASS, 광역 회귀의 기존 시험/환경 실패는 [실행 기록](../testing/runs/20261112-runner-setup.md)에 별도 보존했다. 독립 리뷰 NOT_REVIEWED, 실제 Windows/회사 T-221 NOT_RUN이다. 사용자 지시로 코드와 관련 문서를 커밋·게시하되 기존 미커밋 대시보드 모니터 설계는 포함하지 않는다.
## 2026-11-12 · 사용자 표시명을 TEST BOARD CONNECTOR로 정리

사용자 제안에 따라 Windows Runner의 표시명을 TEST BOARD CONNECTOR로 변경했다. Windows는 지원 환경으로 표시하고 설명은 보드 연결·이미지 설치·테스트 실행으로 정리한다. Dashboard/단독 GUI·CLI·연결/플러그인 진단·편집 배포 안내·PORT-007/008에 반영하며 기존 경로·API·설정·DB·실행 명령을 보존한다. 앞선 게시 기준은 `11981b454efa7edb96da51817c64fd75896f2ed7`, 명칭 후속 코드 커밋은 `b122c57e40137be48b29dc5477ca462d5523facb`다. [검증 기록](../testing/runs/20261112-board-connector-name.md)에 두 빌드·기존 회귀와 미실행 범위를 구분한다. 실제 Windows/회사 인수와 독립 리뷰는 별도다.
## 2026-11-12 · TEST BOARD CONNECTOR 독립 Windows GUI 계획

사용자가 커넥터를 독립 Windows 창으로 제공하도록 선택하고 **계획만** 요청했다. [GUI 계획](../design/TEST_BOARD_CONNECTOR_GUI_PLAN.md)에 GUI/기존 Host/연결 관리자의 책임, 창 종료와 실행 수명 분리·단일 소유, 회사 8765/실제 로컬 포트·양방향 진단, 저장 설정·COM/fastboot·TC 시간/세션/스냅샷 정책, 예상 파일/의존성/DB 영향과 단계·검증·미결정을 정리했다. PySide6/Qt Widgets는 기술 검토안이며 버전/입력 wheel을 확정하거나 설치하지 않았다. 새 frozen EXE를 만들지 않는 방향을 유지한다.

현재 게시 기준 `6734c843c46e986ce5c35a0851c38ac009661b98` 이후 TC 제한시간·세션 영구 삭제 구현은 별도 미커밋 작업으로 보존하고 추가 코드 수정을 중지했다. 해당 중간 범위의 집중 모의 48 PASS와 초기 의존성/구형 Git 환경 실패는 로컬 로그에 남아 있으며 전체/회사 완료가 아니다. GUI 제품/실장비 시험 NOT_RUN, 독립 리뷰 NOT_REVIEWED다. 이번 지시 이후에는 계획과 문서 연결만 추가하고 GUI 제품 코드·이미지·설치물·새 배포 ZIP/EXE를 생성하지 않았다. 기존 전체 대시보드 설치 설계와 제품 변경을 섞지 않는다.

계획 문서 검사 `python3 docs/testing/validate_docs.py` PASS(상대 링크 1,197·요구사항 62·시험 221·오류 0), `git diff --check` PASS. 계획 전후 제품/시험 소스 17개 SHA256이 동일함을 `.local-reports/connector-gui-plan-20261112/preserved-implementation.json`으로 확인했다. 이 로컬 증거는 Git에 포함하지 않는다. GUI 구현·회사 인수 PASS와 커밋/푸시를 뜻하지 않는다.

## 2026-11-12 · 커넥터 공통 설정·보드 현황과 독립 리뷰/구현 승인

사용자 후속 요구를 [GUI 계획](../design/TEST_BOARD_CONNECTOR_GUI_PLAN.md)에 반영했다. 작은 연결/환경설정 2탭, 접을 수 있는 에러 로그, 검색 COM 콤보박스·탐색기 파일/폴더 선택, 보드별 작은 상태등과 공통 백엔드의 대시보드/플러그인 자동 보드 현황을 포함한다. TC 경로는 공통 서버가 소유하며 커넥터에 중복 입력하지 않는다. Linux/Windows 접근 경로는 회사 공통 프로파일의 대응 정보가 필요하다.

코드 조사에서 목록 조회 임시 복사와 매 Attempt 소스 트리 복사, TC 파일 합계 최대 128MiB를 bytes 사전에 읽는 구조를 확인했다. 공유 Z:/UNC 직접 실행은 현재 복사와 다른 보장으로 검토하고, 원본 동일성·cwd/쓰기·기존 plugin preview와 이미지 퓨징 계약을 구분한다. 전체 대시보드와 standalone integration의 인증/principal/health 차이를 구현 접점으로 기록했다. 실제 회사 소스/장비 검증은 수행하지 않았다.

사용자가 **별도 Astra 리뷰 → 지적 반영 → Sol 구현**을 명시 승인해 이전 계획 전용 제한을 해제했다. Mac에서도 같은 GUI의 명시적 모의 미리보기를 확인할 수 있어야 한다. Astra 독립 세션 리뷰를 시작했으며 현재 REVIEW_PENDING/GUI_IMPLEMENTATION_NOT_STARTED다. 기존 미커밋 timeout/세션 삭제와 사용자 전체 대시보드 계획은 보존한다. 새 EXE/전달 ZIP·실제 회사 SSH/보드/TC 실행·커밋/푸시는 이번 지시에 포함하지 않는다.

## 2026-11-12 · 보드 커넥터 GUI 구현 후속

사용자가 Astra 독립 설계 검토 후 Sol 구현을 승인했다. 최신 표시명은 보드 커넥터이며 기존 영문 기계 코드/timeout marker는 유지한다. registry/facade·source-less bootstrap·단일 Dashboard Worker 연결, 독립 manager/IPC, 같은 Qt real/mock view, 보드 수/nested 탭/로그 4탭, RX 원문/중앙 영속 오류와 실제 Dashboard 자동 상태 표시를 구현했다. 기존 사용자 monitor 계획과 timeout/영구 삭제 WIP를 보존했다. 기술 선택/한계/초기 실패와 재시험은 [실행 기록](../testing/runs/20261112-board-connector-gui.md), 이식은 [PORT-009](../porting/PORT-009.md)에 기록한다.

Qt offscreen/모의 검증과 Mac 사용자 창 확인은 Windows·회사 SSH/COM/TC·plugin 실제 수신 인수를 뜻하지 않는다. 직접 공유 원본 실행/새 자동 정리는 미완료 요구로 남기고 새 EXE/배포 ZIP·commit/push는 수행하지 않는다. 최종 로컬 검증 결과는 실행 기록의 최종 절을 따른다.

최종 검증: 광역605 PASS/간헐적 Mac killpg 1 FAIL, 해당 취소·connector·timeout/삭제 집중53 PASS, Dashboard/패키징/소스 집중111 PASS, 양 UI build와 settings-sync 브라우저13 PASS. 실패/재시험·소스 SHA manifest는 실행 기록에 보존한다. Astra [후속 코드 검토](../testing/runs/20261112-board-connector-code-review.md)는 잔여 4건 수정 확인 범위 APPROVED이며 시험 독립 실행/전체 제품/회사 승인이 아니다. 외부 TC Python bootstrap 분리는 그 이후 F2 보강으로 별도 검증했다.

## 2026-11-12 · 보드 커넥터 게시 승인 및 자동검증 재실행

사용자가 커밋·푸시 및 자동검증 재시도를 명시 승인했다. 동일 광역 Python 606 PASS, Chrome settings-sync 13 PASS, 양 UI build PASS, 최신 Qt 로그 4탭 offscreen 확인 PASS. 기존 실패 이력은 보존한다. 네이티브 Python 창 접근은 사용자 승인 후에도 도구 거절로 BLOCKED이며 실제 회사 인수 NOT_RUN과 구분한다. [재검증 기록](../testing/runs/20261112-board-connector-gui.md)과 [고정 대상](../porting/PORT-009.md)을 따른다. 기존 별도 전체 대시보드 관리형 설치 계획은 로컬에 보존하고 게시 범위에서 제외한다.

## 2026-11-12 · 보드 커넥터 사용자 가이드

사용자가 문서 작성과 커밋·푸시를 승인했다. 기존 가이드를 설치 명령·단계별 사용·예외 표·플러그인/대시보드 연동으로 개정하고 Windows–Linux 통신 다이어그램을 추가했다. 기존 안내·문서 지도·PORT-009에 연결했다. 코드·DB·설정·의존성 변경은 없다. 명령·화면·API 이름을 현재 코드와 대조하며 문서 검증은 [실행 기록](../testing/runs/20261112-board-connector-guide.md)을 따른다. 기존 전체 대시보드 자동설치 초안은 별도 로컬 작업으로 보존한다.

## 2026-11-13 · 커넥터 경로 읽기 전용 표시

사용자가 플러그인의 Linux 경로와 커넥터 실행 경로 확인을 요청했다. 서버 원본·선택 소스와 Windows 실제 작업 폴더를 연결 탭에서 읽기 전용으로 표시한다. 기존 실행 ID/runner pin으로 연결하고 미수신·이전 실행·단절을 구분한다. 경로 입력·이미지 선택·플래싱 실행 버튼은 추가하지 않는다. 가이드의 이미지 전달/플래싱 흐름도 보완했다. RQ-63/T-229, [실행 기록](../testing/runs/20261113-board-connector-paths.md), [PORT-009](../porting/PORT-009.md). 새 배포·실제 회사/장비 실행 없음.

사용자 지시로 경로 표시 코드 `9fa5a0f88a8b26d333be3906cf3d63fa767d570d`를 고정하고 원격 CI 복구 기준 위에 통합했다. 통합 후 커넥터·패키징 57 PASS, 문서 검사 PASS, 제품/시험 SHA256 mismatch0을 확인했다. 별도 대시보드 자동설치 초안은 로컬에 보존한다.

## 2026-11-13 · 보관 설계 초안 회사 검토용 게시

사용자가 남은 문서를 모두 게시하도록 지시했다. 전체 대시보드 자동설치·실행 설계와 문서 지도·기존 진행 기록을 함께 게시한다. 설계의 조사 기준일과 DESIGN_ONLY / IMPLEMENTATION_NOT_STARTED / NOT_REVIEWED 상태를 유지한다. 제품 코드·설정·DB 변경과 실제 회사 실행은 없다.

게시 전 문서 검사 PASS(상대 링크1,252·요구사항63·시험229·오류0), staged 공백 검사 PASS. 원본 로그는 `.local-reports/dashboard-plan-publish-7dbcbc27/`에 보존하며 Git에 포함하지 않는다. 문서 변경이므로 제품 시험은 실행하지 않았다.

## 2026-11-13 · RQ-64 연결 토큰 제거

사용자 지시로 서비스 연결 토큰 발급·복사·입력을 없앴다. Runner·등록·PluginClient·API/Worker·GUI supervisor·마법사·플래싱 설정과 생성 INSTALL 안내를 함께 수정했다. 사용자 가이드·계약·PORT-007/008/009·RQ/D/T·회귀 기록도 갱신했다. DB/새 의존성 변경 없음. 최종 259 PASS / Windows 10 SKIP; 광역 실행의 Mac /proc 18건은 지원 OS 재시험 필요. 실패와 토큰 계약 갱신 내역은 [실행 기록](../testing/runs/20261113-tokenless-connections.md)에 보존한다. 실제 회사·장비 인수와 독립 리뷰 미실행. 로컬 미커밋·미게시이며 자동 설치 구현은 계속 보류한다.

2026-11-13 게시 후속: 사용자 병합·푸시·브랜치 정리 지시로 제품·시험 변경을 `929158f672a5a155d00b89ca679cf775ea3744b3`로 main에 게시했다. 로컬과 원격 tree `674de51c3edc8c854f4b1895b64871d76212fc3e` 일치를 확인했다. 위 미커밋 표현은 최초 검증 시점 기록이다.

## 2026-11-13 · RQ-65 Windows 설치·실행 단일화

사용자 수동 명령 스크립트화·중복 정리 요청으로 루트 CMD와 표준 라이브러리 준비 코드를 추가했다. 기존 launch.cmd/start-windows-runner.ps1/connect-windows.ps1 제거. 기존 setup/run/doctor 호환·Linux·독립 웹 서비스·빌드 도구는 역할을 확인해 유지한다. 설치 잠금·정상 환경 재사용·신규 환경에서 의존성 준비·실패 시 기존 환경/프로파일 보존을 구현했다. Python 3.11/3.12 64비트·OpenSSH·회사 TC Python은 선행 조건이다. DB/실행 계약·새 의존성 변경 없음. 가이드·계약·PORT·RQ/D/T/REG를 함께 갱신했다. 로컬 회귀 220 PASS / Windows 전용 12 SKIP. 실제 Windows/회사·독립 리뷰 미검증은 [실행 기록](../testing/runs/20261113-connector-launcher.md)에 구분한다. 사용자가 완료 후 병합·푸시를 명시 승인했다.

RQ-65 게시 후속: 제품 `46a0cb9328f3cb351078b2d2b8e48faf0aaa2fc5`의 전체 CI SUCCESS. Windows 636 PASS/4 SKIP와 실제 최초 설치·오프라인 재사용, Linux 1444 PASS/20 SKIP, 브라우저 60+18 PASS. PR #20을 main `ad16eaac5c6837b85e73aea52864ce9b101170f1`에 병합했다. T-233 PASS로 갱신하고 회사 T-234 NOT_RUN은 유지한다.

## 2026-11-13 · 회사 Python 3.13 기준 반영

사용자 지시로 RQ-65 실행기를 Python 3.13 64비트 우선으로 수정하고 기존 3.11/3.12 호환을 유지했다. 설치 환경 건강 검사에 Python minor/비트 검사를 추가해 기존 환경으로 조용히 되돌아가지 않도록 했다. 소스가 빠지면 정확한 파일을 표시한다. 고정 의존성·DB·저장 설정·TC Python은 변경하지 않는다. Windows CI 기준을 3.13으로 바꾸고 버전·첫 설치·오프라인 재사용을 확인한다. 가이드·PORT·계약·시험과 회귀 기록을 함께 수정했다. [실행 기록](../testing/runs/20261113-connector-python313.md)에 로컬/CI/회사 결과를 구분한다. 사용자 커밋·푸시 승인 범위이며 실제 회사 실행과 Z: 문제 재현은 미실행이다.

Python 3.13 게시 후속: 제품 `1447c207515f828dcf925075625b6f0f7c3a6d60`의 전체 CI SUCCESS, PR #21을 main `4c7b18ae6f21dcfb9981b4ce61e338a25d48b1f6`에 병합했다. Windows 3.13.17 회귀 644 PASS/4 SKIP·실제 첫 설치/오프라인 재사용 PASS, Linux 1451 PASS/21 SKIP·브라우저 60+18 PASS. T-235 PASS이며 회사 T-234는 NOT_RUN이다.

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

코드 재사용 전달 후속: 사용자는 플러그인에서 코드를 그대로 복사해 사용할 수 있도록 요구했다. 기존 PluginClient의 core/httpx 의존성과 소스 내보내기/headless staging을 확인하고, 의존 소스·설치 진입점·시험 동봉 및 원본 저장소 없는 폴더에서의 독립 검증을 설계·PORT-007·플러그인 요청서에 완료 조건으로 추가했다. Agent Monitor의 플러그인 설치/관리 관계와 상주 서비스·Windows 커넥터의 별도 수명을 구분했다. 새 전달 검증 NOT_RUN, 제품 코드·배포물 변경 없음.


## 2026-11-14 · 보드 커넥터 웹 기본 화면·CMD 진단

사용자 지시에 따라 기본 진입을 browser로 전환하고 Qt는 `--ui qt` 호환 옵션으로 보존했다. 같은 Windows Manager/Host/COM 코어를 재사용하며 전용 브라우저 세션·CSRF·설정 revision/잠금·수집 시각 stale·Windows 경로 선택·공통 설정/로그 UI를 연결했다. CMD BC 진단/로컬 로그/Python override/읽기 전용 진단과 source/wheel/bundle 자산 연결을 포함한다. 새 DB 이전·커밋·게시·배포 ZIP 없음.

최신 통합 관련 회귀 241 PASS/20 Windows SKIP, Chromium 12 PASS. 첫 연속 조작 누락(REG-0087)과 Astra 리뷰 지적 네 건(REG-0088)을 수정해 재시험했다. 같은 폴더의 보드/로그 탭 추가도 보존하고 다중 COM 오류/ARIA 두 P2 delta를 보완해 Astra xhigh APPROVED를 받았다. storage/BC-29의 실제 동작은 이 GUI 승인 범위가 아니다. Astra xhigh는 web 단위 34건을 독립 PASS하고 최종 로그를 확인해 웹 기본 전환/수정 범위를 APPROVED했다. 사용량 제한 실패·CHANGES_REQUESTED 이력은 보존했다. 회사 CMD 원인(REG-0086)과 Z:/UNC·실제 Windows 파일 선택·SSH/COM/USB 인수 T-250 및 별도 public-tools 실제 설치는 NOT_RUN이다. 새 커밋·게시 없음. [시험·manifest](../testing/runs/20261114-connector-web.md), [리뷰 상태](../testing/runs/20261114-connector-web-review.md), [사용·오류 해결](../gui_test/TEST_BOARD_CONNECTOR_GUI.md), [회사 적용](../porting/PORT-009.md)을 따른다.


## 2026-11-14 · RQ-68/D-72 잔여 로컬 구현

사용자가 회사 확인 항목을 제외한 모든 잔여 구현과 문서 갱신을 지시했다. 상주 분석·BSP 입력 변경 재실행·양쪽 캐시 정리·공개 도구 준비·runtime 검사/이관/롤백·공통 UI를 구현했다. 별도 Astra/xhigh 리뷰 지적을 반영하고 Python1009 PASS/24SKIP, 커넥터 Chromium13 PASS, Monitor Chromium6 PASS, 두 UI 빌드 PASS를 확인했다. 초기 실패와 최종 source/test SHA, 정확한 명령은 [실행 기록](../testing/runs/20261114-remaining-implementation.md), 리뷰 범위·판정은 [독립 리뷰](../testing/runs/20261114-remaining-code-review.md)에 보존한다. 요구사항·결정·계약·API 안내·PORT007/009·가이드·시험 목록/결과를 함께 갱신했다. 회사 전용 adapter·실제 설치/장비 T-256은 NOT_RUN. 커밋·푸시는 하지 않았다.

RQ-68 독립 리뷰 최종: Astra/xhigh APPROVED. 독립 Python432 PASS/19SKIP, 증분78 PASS, Chromium13 PASS. 검토 범위 미해결 P1/P2 없음. 부모 최종 실행과 구분해 기록했다.

## 2026-11-14 · 게시 지시 후 커밋 고정

사용자가 회사 확인 항목을 제외한 완료 변경의 커밋·푸시를 지시했다. 제품·시험·문서를 `475e285cc35765b29470348b581194aa03c47677`로 커밋하고 PORT-007/009와 공개 안내에 고정 기준을 기록했다. 소스/시험이 최종 검증 manifest와 같은지 다시 확인했고 runtime·로그·EXE·ZIP은 포함하지 않았다. [전달 기준](../testing/runs/20261114-agent-monitor-publication.md).

## 2026-11-14 · 회사 전달 요청문 최신화

사용자가 회사 플러그인에 복사할 요청문 갱신을 지시했다. BSP_UPGRADE_PLUGIN_REQUEST의 최신 블록에 게시된 적용 기준 b685ab9·제품 커밋475e285, 최종 검증/리뷰, 플래싱·TC·분석·정리·설치/복구 범위와 회사 연결 책임을 모았다. 과거 요청문을 이력으로 표시하고 미커밋 안내·하단의 중복 후속 설명을 정리했다. 제품 코드는 변경하지 않았다. 문서 검사(validate_docs.py)와 git diff --check PASS. 실제 회사 적용/장비 실행은 하지 않았다.


## 2026-11-14 · 실제 Mac 미리보기 기동 후속

사용자 요청으로 기본 --preview CLI와 native Chrome에서 모의 보드2대 연결을 확인했다. 최초 포트0 거부(REG-0090)를 유효 preview 포트/fallback으로 수정하고 신규 web 시험36 PASS를 확인했다. 기존 Windows 설정/COM/SSH는 사용하지 않았으며 실행 중인 미리보기는 임시 프로파일이다. 새 커밋·푸시 없음. [실행 기록](../testing/runs/20261114-connector-preview.md), [가이드](../gui_test/TEST_BOARD_CONNECTOR_GUI.md).


## 2026-11-14 · 보드 커넥터 간략 화면

사용자 피드백으로 보드 리스트 명칭/한 줄 목록·상태등·접힌 연결 안내·작은 접이식 로그를 반영하고 TC 로그와 UART/PuTTY의 의미를 구분했다. 기존 실행·수동 제어·DB/API는 유지한다. Chromium14 PASS, web36 PASS, 실행 중 Mac 모의 미리보기 갱신 확인. 회사 장비 인수는 NOT_RUN이며 이번 후속은 미커밋이다. [T-258 실행 기록](../testing/runs/20261114-connector-compact-ui.md).

## 2026-11-14 · 커넥터 후속 게시 전 재검증

추가된 연결 전원 버튼·상태 tooltip과 preview/간략 화면 변경을 현재 파일 기준 web36 PASS/Chromium14 PASS로 재검증했다. 이전 코드와 달라진 source/test manifest를 새로 고정하고, 사용자 지시에 따라 코드·가이드·PORT·시험 기록을 함께 게시한다. 로그는 .local-reports/20261114-connector-publish-check에 보존한다. 실제 회사 인수와 새 독립 리뷰는 별도다.


## 2026-11-14 · 상태 설명·단일 전원·로그 상시 표시

사용자 피드백으로 Windows/SSH/서버/왕복의 작은 hover/focus 설명, 단일 연결 전원 버튼, 목록/상세 패널 높이 정렬을 반영했다. 로그 접기는 제거하고 항상 표시한다. 기존 상세 안내/경로만 접는다. 종료 안전 검사·stale 차단과 로그/편집 보존을 유지한다. [T-259 결과](../testing/runs/20261114-connector-status-help.md). 이번 후속은 미커밋이며 회사 인수와 구분한다.

커넥터 후속 제품·시험·문서 커밋을 `5ca4d8df925fbb329048322f4e7635b575265110`로 고정했다. PORT-009와 회사 전달 요청문의 적용 기준을 함께 갱신한다. 이전 로컬 검증과 실제 회사 인수의 구분은 유지한다.

2026-11-14 배치·제목 후속: 사용자 지시로 로그 → 소스/실행 경로 → 연결 상세 순서를 적용하고 중복 한글 제목·일반 소개 문장을 제거했다. 실행/DB/API 변경 없이 `5775661` 위 로컬 수정이다. [T-259 재검증](../testing/runs/20261114-connector-status-help.md#배치제목-후속).


## 2026-11-14 · PuTTY 입력 통합·로그 탭/메시지 정리

사용자 지시로 PuTTY 열기에서 입력 제어권을 취득하고 창 종료/실행 실패 시 해당 grant만 반환한다. 웹/Qt의 별도 수동 제어 버튼을 제거하고 TC/예약/UNKNOWN·stale 게이트를 유지한다. 메시지는 연결 단계 옆에서 줄바꿈하고 연결 서버를 보드 리스트에 표시한다. 로그 제목을 제거해 탭과 폴더 열기를 같은 행에 배치했다. RQ-63/66·D-74·[T-265/266 실행 기록](../testing/runs/20261114-connector-putty.md). 실제 Windows/장비 인수와 게시 상태는 해당 기록을 따른다.

D-74 리뷰 후속: REG-0092 반환 통신 오류를 같은 grant 재시도·반환 중 표시로 보완했다. 최종 Python95/Chromium15 PASS, Astra/xhigh는 이 P2 수정 범위에 한해 APPROVED(전체 최신 통합 독립 재실행 아님). [검증/미검토 범위](../testing/runs/20261114-connector-putty.md).

2026-11-14 게시 완료: 제품·시험·문서를 `916676d5f46df9050be2c149f0798b273466bd39`로 main에 게시했다. 일반 Git HTTPS 푸시는 인증 정보가 없어 실패했으며 연결된 GitHub Git API로 28개 blob의 SHA와 전체 tree SHA를 로컬 커밋과 대조한 뒤 expected HEAD 조건으로 main을 전진시켰다. fetch 후 로컬/원격 tree 일치·작업 트리 clean을 확인하고 적용 요청문·PORT/API 안내에 제품 커밋을 고정한다. 로컬 작성 커밋과 리뷰 전 커밋은 backup 브랜치에 보존했다.

2026-11-15 로컬 배치 시안: PuTTY 열기를 선택 보드 이름 옆 작은 터미널 아이콘으로, 대수 요약을 보드 리스트 제목 오른쪽으로 옮겼다. 입력 제어/DB/API 변경 없이 공간을 줄이는 후속이다. 이번 시안은 미커밋이며 기존 게시 기준과 구분한다. [T-266 시험 기록](../testing/runs/20261115-connector-header.md).

2026-11-15 화면 이동 시안: 상단 보드 현황/환경설정 탭 줄을 제거하고 기본 보드 현황에서 전원 왼쪽 환경설정 버튼으로 이동한다. 기존 설정 폼과 초안을 유지하며 보드 현황 복귀/초점 이동을 제공한다. 다른 동시 작업은 보존하며 이번 후속은 미커밋이다. [T-266 기록](../testing/runs/20261115-connector-navigation.md).

2026-11-15 로컬 시안 후속: 환경설정을 톱니바퀴 아이콘으로 바꾸고 RUNNING 보드 상태등에 느린 점멸을 적용했다. 상태 변경 시 정지·OS 동작 줄이기 설정을 준수한다. 미커밋이며 실행/API/DB 변경은 없다. [T-266 검증](../testing/runs/20261115-connector-navigation.md).

2026-11-15 상단 정렬 후속: 설정·연결 전원 버튼을 상태등 행에 맞추고 일반 창 종료 안내와 중복 footer/toolbar를 제거했다. stale/소스 미준비 안내와 실제 연결/시험 수명은 유지한다. 사용자가 이번 커넥터 UI 변경의 커밋·푸시를 지시했으며 다른 기능 WIP는 제외한다. [최종 T-266 기록](../testing/runs/20261115-connector-navigation.md).

2026-11-15 커넥터 UI 게시: 제품/시험/관련 문서13개를 `bb803c3846a554acc39a9272beb466814429b286`로 main에 반영했다. 별도 제한시간/Mock 관련9개 WIP 파일과 이 문서의 해당 설계 절은 index에서 제외하고 해시/원문 보존을 확인했다. 커밋 격리 환경에서 Chromium15 PASS(27초)·문서 검사 PASS, GitHub blob13개/전체 tree를 로컬과 일치 확인 후 expected HEAD로 게시했다. 최신 전달 요청서/PORT/API 안내도 이 코드 커밋으로 고정한다. 실제 회사/Windows 시험과 새 독립 리뷰는 수행하지 않았다.

## 2026-11-17 · 보드 커넥터 명칭·스크립트·설치 안내 정리

사용자는 플러그인 설치 후 Windows 커넥터의 받는 위치, 루트 CMD와 scripts의 중복 및 옛 Windows Runner 명칭 잔여를 지적하고 전체 정리 후 Astra 리뷰를 지시했다. RQ-61/63/65/67/T-270/REG-0102 범위에서 현재 안내와 고급 CLI·과거 EXE를 구분하고, 호환 frozen 진입점/lock/새 CLI 출력명/생성 README·INSTALL과 소비 시험·PORT를 함께 갱신한다. 기준은 `1da1da2173c84689662de669d6a95fb8775c7037`, 아직 미게시 작업 트리다. 기존 제한시간 7파일 WIP·사용자 home·DB·API/설정 계약과 과거 실패 이력은 보존한다. [실행·검증·제약](../testing/runs/20261117-connector-cleanup.md), [Astra 리뷰 기록](../testing/runs/20261117-connector-cleanup-review.md). 독립 리뷰는 실제 수행 전 NOT_REVIEWED, 실제 Windows·회사 설치/장비·새 ZIP은 NOT_RUN이다.

2026-11-17 후속: 사용자가 두 호스트의 강제 종료 명령, 플러그인에서 연결 확인 가능 여부·기본 설정 위치 안내, 완료 후 커밋/main 병합을 추가 지시했다. D-77/RQ-71/T-271~272를 등록하고 로컬 소유 트리 pin/종료·SSH receipt·부분 종료 pending/start barrier를 구현했다. Astra 초기 CHANGES_REQUESTED와 REG-0103 수정/실패 로그를 보존했다. 현재 통합553 PASS/23 SKIP/기존 Mac 제약1 FAIL, 최종 격리 후보와 독립 리뷰를 진행한다. 실제 서비스 종료/장비 인수는 수행하지 않았고 동시 진행 중인 다른 변경은 이번 커밋 범위에서 제외한다.

2026-11-17 최종: 격리 후보553 PASS/24 SKIP/기존 Mac /proc 제약1 DESELECTED. 해당 시험은 앞선 현재·기준 HEAD 2회 실패를 그대로 보존했다. Astra는 최종51 PASS/12 SKIP·제품22항목 hash 불일치0을 확인하고 코드/모의 범위를 APPROVED했다. 초기 CHANGES_REQUESTED와 REG-0103 수정 이력은 보존한다. 실제 Linux/Windows·회사·새 ZIP은 NOT_RUN이며 사용자 승인에 따라 이번 변경만 로컬 커밋/main 병합한다.

2026-11-17 main 통합 최종: 동시 게시된 COM 자동 연동을 유지해 문서 append 충돌을 해결했다. 통합596 PASS/25 SKIP/기존 Mac 제약1 DESELECTED, 문서1880링크/71요구/273시험 PASS, Astra delta75 PASS/3 SKIP·APPROVED다. 초기 통합의 정규화 전 port fixture1 FAIL과 수정 근거를 실행 기록에 보존했다. 별도 telemetry/timeout WIP는 제외하고 커밋/main 병합한다.

2026-11-17 코드·시험 고정: `af269448dfbdbc426d0403738e82453118cf8638`. 검증한 최신 main 통합 코드를 로컬 커밋하고 문서 pin을 갱신했다. source working tree와 비대상 index를 보존해 main에 반영한다. 원격 push·실제 서비스 강제 종료는 수행하지 않는다.
## 2026-11-17 · D-78 Sonnet 기본·관측 사용량/시간

사용자 상세 답변에 따라 전체→모듈→단계→ROUND 계층의 작은 표시를 구현했다. CLI 외곽 관측값만 수집하고 실패·재시도·별도 리뷰·조정/질의도 포함한다. 새 기본 Sonnet과 명시 OpenCode·과거 고정 job/모델을 구분한다. 상태 CAS/보고 hash·승인/배타 게이트를 보존한다. 실제 검증과 기존 macOS 제약 비교는 [실행 기록](../testing/runs/20261117-sonnet-telemetry.md)에 남기며 다른 세션 WIP는 이번 게시 범위에서 제외한다. 사용자가 완료 후 커밋·main 병합을 지시했다.

2026-11-17 최종: 격리 후보553 PASS/24 SKIP/기존 Mac /proc 제약1 DESELECTED. 해당 시험은 앞선 현재·기준 HEAD 2회 실패를 그대로 보존했다. Astra는 최종51 PASS/12 SKIP·제품22항목 hash 불일치0을 확인하고 코드/모의 범위를 APPROVED했다. 초기 CHANGES_REQUESTED와 REG-0103 수정 이력은 보존한다. 실제 Linux/Windows·회사·새 ZIP은 NOT_RUN이며 사용자 승인에 따라 이번 변경만 로컬 커밋/main 병합한다.

2026-11-17 최종 main 이동 보존: Sonnet·사용량 작업41ba537까지의 main 이력을 유지했고 이번 제품22항목 hash는 승인본과 동일하다. 최종 트리에서596 PASS/25 SKIP/기존 Mac 제약1 DESELECTED, 문서1902링크/72요구/277시험 PASS를 재확인했다. 별도 작업과 실제 OS/장비 인수 경계를 유지한 채 로컬 main에 반영한다.

2026-11-17 BAT/포트 최종: 루트 BAT를 기존 CMD·서버 포트 저장/재사용에 연결하고 전체 source exporter와 Windows 계약 시험을 확장했다. 최신 main 포트·자동 COM·Sonnet 이력을 보존한 최종623 PASS/33 SKIP/기존 Mac 제약1 DESELECTED, Astra90 PASS/21 SKIP·APPROVED. T-279 Windows와 T-272 회사/네이티브는 NOT_RUN이다. 원본의 추가 TC 상태 polling WIP도 별도 보존한다.

2026-11-17 최종 BAT 코드·시험 pin: `9450e9f30e95e2c956f9890b3512ba2b80e5f933`. 최종623 PASS/33 SKIP/기존 Mac 제약1 DESELECTED와 Astra90 PASS/21 SKIP·APPROVED를 문서 pin에 연결했다. 다른 TC 상태 polling WIP와 비대상 index를 보존해 로컬 main에 반영한다.

2026-11-17 원격 게시 후속: 로컬 미게시 이력을 보존하고 연결된 GitHub API로 검증된 tree를 게시한다. CODE pin `f30f57263992ce87c58bef181b6bf13456ba0f5d`, 시험 이식성 delta Astra18 PASS·APPROVED, 전체623 PASS/33 SKIP/기존 Mac 제약1 DESELECTED. 문서 pin을 실제 API 코드 commit에 연결하고 PR main 반영으로 검증한다. 별도 TC 상태/timeout WIP는 제외하며 실제 Windows/회사 인수는 NOT_RUN이다.


2026-11-17 PR #24 Windows CI 후속: REG-0111의 CMD/BAT ampersand 경로 결함을 바깥 quote caret escape로 수정했다. 코드 `b6f1c30fb0ba8a3a13d1b16544fd8c0c0254a0f7`, 관련625 PASS/32 SKIP/기존 Mac1 DESELECTED. Windows 실제 CMD+stub16개 계약 T-279 PASS이며 기존 CMD4건과 새 BAT4건 실패가 해결됐다. 전체 CI Linux7·Windows10과 standalone demo의 기존 실패는 남아 있다. [초기 실패·baseline·재시험](../testing/runs/20261117-connector-cleanup.md#원격-pr-24--windows-인용-오류-수정과-ci-비교). 회사/실제 강제 종료 T-272 NOT_RUN, 별도 TC 상태/timeout WIP 보존.

2026-11-18 RQ-74 최종 로컬: Python320 PASS/Windows20 SKIP·미러 Chromium15/커넥터16 PASS·두 UI build PASS·Astra high 최종 코드/계약 APPROVED. 초기 CHANGES_REQUESTED와 Node/browser 환경 실패·중단은 실행 기록에 보존했다. 실제 회사 Git 이동과 장비 T-286 NOT_RUN.

## 2026-11-18 · 웹 커넥터 좌우 패널

RQ-63/73·D-81·T-287. 사용자 승인에 따라 보드 선택은 상단 가로 신호등, 본문은 좌TC/우로그로 배치한다. 조절 경계·기본30:70·로컬 비율 보존·키보드·독립 스크롤과 조회용 검색/필터를 구현했다. 기존 RUNNING 점멸/동작 줄이기·보드 상태·제어권과 다른 WIP를 보존한다. 변경 파일/검증 결과·미실행 범위는 [실행 기록](../testing/runs/20261118-connector-split.md)을 따른다. 테스트는 직접 영향받는 브라우저8개·JS 구문·문서 검사로 제한한다. 실제 회사/Windows 인수 NOT_RUN, 독립 Claude 리뷰 NOT_REVIEWED. 커밋·게시·운영 재시작 없음.

RQ-63/73 좌우 패널 최종 검증: 대량 목록을 포함한 일괄7개 PASS와 기존 로그 시험 단독1개 PASS, JS 구문·문서·diff 검사 PASS. 가로 보드 줄의 숨김 상태 텍스트 overflow(REG-0114)를 수정했고 첫6 PASS/2 FAIL, 두 번째7 PASS/1 FAIL 및 변경 없는 로그 단독 재시험1 PASS를 모두 보존했다. 일괄 실행의 로그 상태 반영 지연 원인은 확정하지 않았다. 광역 backend/build 및 실제 회사/Windows 시험은 실행하지 않았다.

좁은 창 캡처에서 발견한 로그/접기 항목 겹침(REG-0115)을 수정하고 기하 assertion을 추가했다. 최종 현재 파일 기준 `browser-final-panels.log`7 PASS(2.9분)·`browser-final-logs.log`1 PASS(19.9초), JS 구문·문서·diff 검사 PASS다. 이전 코드 PASS를 최종 결과로 재사용하지 않았으며 최종 bytes는 로컬 manifest와 실행 기록에 고정했다. 구현 범위 밖 광역/실장비 시험과 독립 Claude 리뷰는 미실행이다.


2026-11-18 게시 후속: 최신 main에서 화면 변경만 분리하고 원격과 충돌한 임시 ID를 D-81/T-287/REG-0114~0115로 조정했다. 코드·시험 고정 커밋 `2609d394660f7cab9acee49baa8e3c844a4318b1`, 원래8개와 동일 UI/시험/모의 host bytes 확인 및 분리본 대량 패널1개 PASS다. [게시/이식 기록](../testing/runs/20261118-connector-split-publication.md).


## 2026-11-27 · 보드 커넥터 자동 연결과 플러그인 수신 표시

Manager가 GUI 실행 시 저장한 프로필로 연결하고 첫 탭은 플러그인 발신 보고를 구분한다. 공통 설정의 발신자 표시 오류를 수정했다. DB 변경 없음. [실행 기록](../testing/runs/20261127-plugin-overview.md)

## 2026-11-28 · TC 경로 위임 및 linux ADB 실행

RQ-78/81 · T-321 · REG-0139. 표시용 카탈로그 전송을 실행에서 분리하고 Host에서 Single·Dual·ADB를 분류했다. DB 이전 없음. 참조 패키지 전달 경로, 검증 범위, 제안 단계인 dmesg와 실제 장비 인수 범위는 [실행 기록](../testing/runs/20261128-connector-path-run.md)에 있다.

T-321 후속에서 보드 ADB 연결과 셸 응답 확인을 추가하고 별도 세션의 취소·시간 초과·진단 판정 리뷰를 반영했다. UART 모드 진입 명령은 현장 재확인 대상이다. [회귀 기록](../testing/runs/20261128-connector-path-run.md#adb-모드와-실행-직전-확인)

RQ-79 · T-322. 실패 TC 증거 보관, 참조 분석기와 공개 플러그인 CLI 조회, DB v4 이전 및 시도별 재조회·삭제를 구현했다. [모의 검증과 실제 인수 범위](../testing/runs/20261128-failure-evidence.md)

## 2026-11-29 · GitHub Actions 회귀 복구

RQ-66/67 · REG-0141. 커넥터 시작·공통 설정·시리얼 시험의 환경 가정을 수정했다. [기준 실행과 재시험 범위](../testing/runs/20261129-actions-regression.md)

## 2026-11-29 · 회사 플러그인 활성화와 대시보드 접속

RQ-86 · T-323 · REG-0142. 별도 세션의 구현 전·후 리뷰를 반영해 Linux 관리형 서비스 준비, 같은 설치의 포트 전달, Windows 웹·Qt의 접속 주소를 구현했다. 회사 플러그인의 활성화 훅과 현지 인수 항목은 [PORT-020](../porting/PORT-020.md)에 있다. [빌드·회귀·미실행 범위](../testing/runs/20261129-monitor-activation.md)

## 2026-11-29 · 회사 전달본의 버전별 의존 검사

PORT-020을 포함한 복사본에서 필수 포트 모듈이 빠지면 export와 verify가 실패한다. 구버전 두 쌍의 증거와 최신 복사본을 같은 검증기로 확인한다. T-320/323 · REG-0143. [재현과 재시험](../testing/runs/20261129-port020-release.md)

## 2026-11-24 · SSH 역방향 터널 바인드 성공 누락

RQ-77 · T-292 · REG-0125. 원본 기준 `35cde2f`. 임시 키와 사설 loopback 포트의 OpenSSH 10.3p1에서 두 로그 수준 모두 터널로 데이터를 전송했다. `VERBOSE`에서는 바인드 성공 문구가 없었고 `DEBUG1`에서는 나타났다. 기존 가짜 SSH 시험은 요청된 로그 수준과 무관하게 성공 문구를 내보냈다. 수준을 반영하도록 시험을 수정해 2건 FAIL을 확인했다.

주 터널의 로그 수준을 수정한 뒤 제품 SSH 인자와 파서로 같은 루프백에서 바이트 수신·바인드 인식을 확인했다. 직결 커넥터 pytest 5개 파일에서 49건 PASS. 근거는 로컬 `.local-reports/ssh-bind-gzDxKR/`의 `loopback.log`, `red.log`, `product-loopback.log`, `regression.log`다. 회사 Windows OpenSSH와 신고 PC의 실제 원인은 미검증이다.

## 2026-11-24 · 모듈 후보 조회 명령 정정

RQ-75 · T-288 · REG-0124. 환경설정의 빈 후보 목록 안내에 회사 명령 `bsp list_modules --available --json`을 표시한다. 회사 플러그인이 JSON을 변환·게시하고 대시보드가 게시된 후보를 조회한다. [모듈 게시 계약](../design/PLUGIN_MODULE_CATALOG.md)

로컬 실행 `module-command-kbh7ev`에서 수정 전 빈 목록 화면의 명령 단언 1건이 실패했다. 대시보드 재빌드 후 `settings-sync.spec.ts -g 'plugin module'` 2건과 `tests/test_plugin_module_catalog.py` 9건이 통과했다. 원본 로그는 로컬 `.local-reports/module-command-kbh7ev/`에 보관했다. 회사 BSP CLI 실호출은 NOT_RUN이다.

## 2026-11-29 · 보존 브랜치의 플러그인 변경 통합

RQ-60/74/81 · T-302/310. 보존 브랜치의 개인 직결 플러그인 상태·실행 경로 표시와 HTTP 미리보기 선택을 현행 공유 모드 및 퓨징 입력 확인과 통합했다. 제품·시험 커밋 `f0196e7`. [재현과 회귀시험](../testing/runs/20261129-branch-integration.md).

## 2026-11-30 · 플러그인 퓨징 정보의 출처

대시보드 실행 런타임의 공통 설정이 플러그인 퓨징 정보로 보이는 문제를 재현했다. 개인 직결 Host가 받은 플러그인 보고를 대시보드와 Windows 웹·Qt에서 표시한다. DB 변경은 없다. [재현과 재시험](../testing/runs/20261130-plugin-flash-source.md)

## 2026-12-01 · 보드 커넥터 UI 실시간 `logs/connector.log` 조회

RQ-63/77 · T-329 · REG-0159. 웹·Qt 보드 커넥터 UI에 `커넥터 로그` 탭과 Manager 단독 조회 경로(`/connector-log`, `/ui/<instance>/api/connector-log`)를 구현했다. Host 3초 상태 조회의 연속 `STATUS_UNAVAILABLE` 횟수·시각과 `fresh=True` 회복(`STATUS_RECOVERED`)을 파일 기록과 일치시켰고, `fstat` 기반 64 KiB 경계 처리(온전한 줄 보존·부분 비밀줄 제거), 가시 탭 전용 비차단 폴링, 검색·오류 필터·복사·마스킹·COM/신호 보존을 로컬 Python 163 PASS(1 Windows-only SKIP) 및 `check_tail.py` 2 checks로 검증했다. Chromium 회귀 38건과 실제 Manager에서 브라우저까지 실패·회복 로그 전달을 확인했다. 회사 Windows·장비 인수는 미실행이다. [재현 및 시험](../testing/runs/20261201-connector-log-viewer.md)
