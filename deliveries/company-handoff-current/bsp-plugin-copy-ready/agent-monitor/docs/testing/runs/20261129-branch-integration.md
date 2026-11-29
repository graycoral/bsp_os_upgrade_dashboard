# 보존 브랜치의 플러그인 변경 통합 검증

실행 ID `20261129-branch-integration` · T-302/310 · REG-0120/0138. 원격 기준 `2fffb84`, 제품·시험 커밋 `f0196e7437a8238fb67d2b31816d260f5a077634`. 11월 24일의 HTTP 선택 및 11월 27일의 개인 직결 보고 변경을 PORT-021 공유 모드와 PORT-022가 있는 main에 적용했다. 회사 전달본은 현지 적용 전까지 기존 고정 버전을 사용한다.

| 확인 | 관측 |
|---|---|
| 원격 기준에 과거 방지 시험만 적용 | 3 FAIL. HTTP start가 직전 미리보기와 다른 전역 패턴을 선택했다. CLI의 별도 프로세스가 작업 디렉터리와 실행 파일을 보고하지 않았고 Qt의 플러그인 신호등도 없었다. |
| HTTP 플러그인 | 세션 재생성, 명시적으로 변경한 패턴 차단, 미리보기 선택과 준비 토큰 재사용, 미리보기 없는 다음 실행의 전역 기본값을 확인했다. |
| 개인 직결 플러그인 | 실제 CLI의 작업 디렉터리를 프로젝트 경로와 다르게 지정해 루프백 Host 수신값을 확인했다. 웹·Qt의 미보고, 정상 보고, 만료, 불일치, 지연을 확인했다. 공유 모드는 작업별 Monitor 화면을 사용한다. |
| Python 회귀 | macOS에서 12개 시험 모듈 295 PASS, Windows 전용 29 SKIP. 제품 연동, 공유 모드, 패키지, 구 브랜치의 작업 기본 모델·런처·텔레메트리 대응 시험을 포함한다. |

루트에서 아래 명령으로 재시험한다. 브라우저는 준비된 Chromium과 Node를 사용한다.

```sh
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -rs \
  tests/test_plugin_runtime.py tests/test_direct_connector_unit4.py \
  backend/gui_test/tests/test_shared_connector_control.py tests/test_plugin_delivery.py \
  tests/test_multi_plugin_host.py tests/test_multi_plugin_client.py tests/test_new_job_tool_policy.py \
  tests/test_force_stop.py tests/test_board_connector_launcher.py tests/test_runner_ports.py \
  tests/test_telemetry.py backend/gui_test/tests/test_plugin_integration_service.py
.venv/bin/python scripts/test_connector_browser.py
python3 docs/testing/validate_docs.py
```

최초 Chromium 회귀에서는 30 PASS, 1 FAIL이었다. 보존 브랜치의 신호등 로직이 최근 조회가 지연됐을 때 기존 SSH 연결 표시까지 변경했다. 제품에서 기존 SSH 표시 규칙을 복원하고 같은 브라우저 시험을 다시 실행해 Chromium 31건이 모두 통과했다. 문서 검사는 링크 2,535개·요구사항 87개·시험 항목 324개, 오류 0건이었다.

로그는 로컬 `.local-reports/20261129-branch-audit/`의 `before.log`, `python.log`, `browser.log`, `browser-final.log`에 있다. 실제 회사 Windows·Linux 및 장비 시험은 NOT_RUN이다.
