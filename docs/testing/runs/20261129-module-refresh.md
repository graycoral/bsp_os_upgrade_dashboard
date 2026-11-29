# 2026-11-29 · 환경 설정의 모듈 추가·삭제와 최신화

RQ-75 · D-82 · T-288 · REG-0144. 기준 `d471ce7` 작업 트리. 이 작업 폴더의 기존 `.runtime/dashboard.db`를 읽기 전용 조회한 결과 `plugin_module_catalog` 행이 없었다. 이때 API의 초기값은 v0, 후보 0개다.

## 재현과 수정

빈 후보를 제공한 수정 전 브라우저에서 추가 콤보박스가 비활성화됐다. 별도 최신화 시험에서는 버튼을 찾지 못했다. 두 시험 모두 FAIL이고 로그와 trace는 `red.log`와 `red-artifacts/`에 보존했다. 기존 직접 입력란은 사용할 수 있었다. 서버는 마지막 모듈을 제거한 설정 저장을 HTTP 422로 거부한다.

환경 설정에서 후보가 없어도 **직접 입력…**을 선택할 수 있고 마지막 한 개는 삭제 전에 최소 수량을 안내한다. 직접 입력 시 중복 이름·키와 추가 가능 여부를 표시한다. 최신화 버튼은 실제 요청, 정상 응답의 버전과 후보 수, 직전 조회 대비 변경 내용을 표시한다. 조회에 실패하면 화면에 원인을 남기고 재시도할 수 있다. API·DB 스키마 변경 없음.

## 검증

원본 로그는 로컬 전용 `.local-reports/20261129-module-refresh/`에 있다.

| 시험 | 결과 | 근거 |
|---|---|---|
| 수정 전 브라우저 | 새 시험 2건 FAIL | 빈 후보 콤보박스 disabled, 최신화 버튼 없음. `red.log` |
| 대시보드 TypeScript·Vite | PASS | `bash scripts/build-ui.sh dashboard --skip-install`, `build-final.log` |
| Chrome 환경 설정 브라우저 | 17 PASS | `playwright test settings-sync.spec.ts`, `browser-final.log`. 직접 입력 및 중복 거부, 삭제 취소·확인·저장·재열기, 한 개 유지, 후보 증감·필드 변경·동일, HTTP 503·잘못된 응답 후 재시도, 편집 중 값 보존 |
| 모듈 API·설정 | 30 PASS | `pytest -q tests/test_plugin_module_catalog.py tests/test_settings.py`, `api-final.log`. 후보 0개에서 설정 추가·제거 저장, 마지막 모듈 제거 시 422와 기존 DB 값 보존, 게시 권한·CAS·재시작 검증 |
| 브라우저 → FastAPI → 임시 SQLite | PASS | 실제 HTTP 경로에서 기본 5개 중 하나를 삭제하고 직접 입력한 모듈을 추가해 설정 v1 → v2 저장·재열기를 확인했다. 같은 서버에 참조 플러그인으로 후보를 게시한 뒤 수동 조회에서 추가된 이름, 두 번째 조회에서 변경 없음, 설정 v2 유지를 확인했다. `smoke-native.log`, `smoke-publish.log` |
| 회사 플러그인 CLI·게시 확인 | NOT_RUN | 회사 실행 환경 및 게시 이력 미제공 |

초기 빌드 시 앱 내장 Node의 macOS 서명 제한으로 Rollup을 로드하지 못했다. 로컬 개발용 Node 22.23.2에서 같은 소스와 설치된 의존성으로 기준 빌드 및 최종 빌드를 수행했다. 수정 파일 SHA-256은 `3ae8ab29c3a4d7828850c396d84533b8baef61697d19b18a7a14b0b8dadac6e3`다. 브라우저·Python 시험 파일을 위 표 순서로 이어 붙인 SHA-256은 `4bc8a601ac15d9a414586bf4ea0421065680ea41774bbb3c384533c39e029ca5`다.

로컬 실서버 시험의 초기 Chrome 실행은 브라우저 조작 대기 시간을 초과했다. 같은 경로에서 대기 시간을 늘린 Chrome 실행과 arm64 Chromium 재실행이 통과했다. 각 시도는 별도 임시 런타임을 사용했다. `smoke*.log`

## 게시 기준 재시험

원격 main 기준 `3fe9369`에 모듈 화면 변경과 회귀 시험을 적용한 커밋은 `df24fcc15fd0229e488e878a115e087bf5180330`이다. 이 커밋에서 대시보드를 다시 빌드하고 `settings-sync.spec.ts` 17건과 모듈 API·설정 시험 30건의 통과를 확인했다. 원본 로그는 작업 PC의 `.local-reports/module-refresh-publish-B9cYZr/`에 있다. [PORT-012 적용 안내](../../porting/PORT-012.md)
