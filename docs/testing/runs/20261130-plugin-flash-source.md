# 개인 직결 플러그인의 이미지 퓨징 정보

RQ-83 · T-309 · REG-0154. 실행 ID `20261130-plugin-flash-source`. 기준 `b44aab5` 이후 로컬 작업 트리에서 검증했다.

플러그인과 대시보드에 다른 런타임을 지정하고 같은 개인 직결 Host에 차례로 연결했다. 수정 전에는 플러그인의 연결 보고에 설치 BAT와 프로파일이 있어도 대시보드 퓨징 화면이 자체 공통 설정 API를 읽었다. Windows 커넥터도 공통 설정 폼에 선택된 API 또는 최근 피어의 값을 표시했다. 브라우저 두 곳과 Python 직결 시험에서 재현했다.

수정 후에는 연결된 플러그인의 보고와 활성 설정 리비전이 일치할 때만 보고된 퓨징 값을 표시한다. 공통 설정 편집을 별도로 열 수 있다. 미보고 항목과 오래된 연결 보고에 대한 표시도 검사했다. 개인 모드의 표시 변경이며 DB 이전은 없다. 회사 어댑터가 이번 빌드 정보를 게시하는지와 실제 Windows 장비 퓨징은 NOT_RUN이다.

| 로컬 시험 | 결과 |
|---|---|
| Python 직결 클라이언트·대시보드 프록시·Windows Manager·공통 제어·Qt·웹 API 회귀 | 113 PASS. 서로 다른 임시 DB와 루프백 HTTP Host에서 플러그인 이후 Monitor가 접속한 경우를 포함한다. |
| 대시보드 보드 커넥터 탭 Chromium | 17 PASS. 최초 로드에서 플러그인이 확인되면 대시보드 설정 GET은 0회다. 공통 설정 편집을 열면 대시보드 값을 별도로 확인할 수 있다. |
| Windows 웹 커넥터 모의 Chromium | 34 PASS. 서버 공통 설정을 수동으로 다시 읽은 후에도 플러그인 경로가 표시됐다. |
| 대시보드 공통 설정 Chromium | 6 PASS. 수동 저장·충돌 처리·경로 선택·초안 보존을 확인했다. |
| 웹 대시보드와 독립 GUI Test 빌드 | 두 앱 모두 TypeScript·Vite 빌드 PASS. |

저장소 루트에서 아래 명령으로 재시험한다. 브라우저 시험에는 설치된 Node와 Chromium이 필요하다.

```sh
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q tests/test_direct_connector_unit4.py tests/test_direct_connector_unit5_and_security.py backend/gui_test/tests/test_shared_connector_control.py backend/gui_test/tests/test_connector_web.py backend/gui_test/tests/test_shared_control.py
(cd apps/web && npm run build && npx playwright test connector-mirror.spec.ts --reporter=line)
(cd apps/gui-test && npm run build)
.venv/bin/python scripts/test_connector_browser.py
BSP_E2E_PORT=19843 .venv/bin/python scripts/test_dashboard_browser.py shared-control.spec.ts --reporter=line
```

원본 로그는 로컬 전용 `.local-reports/20261130-plugin-flash-source/`에 있다. 수정 전 실패는 `before*.log`에 보존했다. 중간 Python 시험에서 Manager 없는 Host의 연결 보고를 찾지 못해 해당 Host가 수신한 피어와 대상 포트를 사용하도록 고쳤다. 중간 브라우저 시험에서는 BAT 입력의 접근성 이름에 ‘서버에서 선택’이 포함돼 정확한 문자열 조회가 실패했다. 입력 역할과 실제 이름으로 재시험했다. 최종 로그는 `python-final.log`, `mirror-retest.log`, `web-full.log`, `shared-ui.log`다.
