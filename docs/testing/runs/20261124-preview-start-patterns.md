# HTTP 참조 플러그인 preview 선택 유지

T-310 · REG-0120 · RQ-60/74. 기준 `018637c` 위 로컬 작업 트리에서 검증했다. start가 패턴을 생략하면 저장된 preview 선택을 읽는다. 기존 세션 파일·DB·API 스키마 변경은 없다.

| 실행 | 결과 |
|---|---|
| 수정 전 `pytest -q tests/test_plugin_runtime.py::test_start_uses_saved_preview_patterns_when_omitted` | 1 FAIL. preview에서 전역값과 다른 패턴을 고른 뒤 start에서 생략하면 전역값을 다시 읽어 `PREVIEW_CHANGED`를 반환했다. |
| 수정 후 `pytest -q tests/test_plugin_runtime.py backend/gui_test/tests/test_plugin_integration_{service,http,batches,remote,recovery}.py tests/test_plugin_delivery.py` | 89 PASS. 재생성한 세션에서 preview 선택·토큰 유지, 다른 명시 패턴 거부, preview 없는 다음 실행에서 기본값 사용, 기존 요청 재전송과 복사형 패키지를 포함한다. |
| 이전 HTTP 재현 시나리오 재시험 | 4 PASS. preview에서 선택한 `case.py`를 start에서 생략해 접수했다. 접수 직후 응답 유실을 주입한 경우 새 세션이 동일 키·본문·토큰을 재전송했고 같은 Run ID와 Run 1건을 확인했다. 별도 모의 Windows Host 시험 2건에서 정상 및 응답 유실 뒤 장비 예약 반납을 확인했다. |

로컬 로그는 `.local-reports/preview-pattern-fix-H5ySie/`의 `before.log`, `suite.log`, `scenario.log`에 있다. 회사 CLI·Windows·USB 인수는 NOT_RUN이다.
