# 회사 플러그인 연동 실패 케이스 재현과 수정 검증

실행 ID `20261129-plugin-input-guards` · T-325 · REG-0145~0148. 원본 비교 기준은 `a07120750f5450f67ff25e4855076261544dce22`, 제품 수정은 `9f889c770fc8dd101fc972a2443aba5e2fd85c83`이다. macOS에서 임시 DB, 모의 보드·프로세스 트리, FastAPI, 로컬 loopback OpenSSH를 사용했다. 원본 stdout/stderr는 로컬 `.local-reports/20261129-plugin-input-guards/`에 보관한다.

| 결함 | 수정 전 관측 | 수정 후 확인 |
|---|---|---|
| REG-0145 · 개인 퓨징 입력 변경 | 원본 a071207에서 미리보기 후 다른 BAT 경로, 같은 경로의 이미지 변경, TC 변경 모두 기존 run이 접수됐다. 3 FAIL, 동일 입력 1 PASS. `baseline-isolated.log` | 새 CLI 프로세스의 변경 요청을 PREVIEW_CHANGED로 거절하고 Host Run 0건을 확인했다. 동일 패턴·경로 실행은 접수한다. 두 번째 미리보기 이후 버전 생략과 이전 버전은 거절하고 현재 버전은 접수한다. |
| REG-0146 · 비상 종료 | 직결 시도, batch, 독립 복구 스크립트 세 경로에서 가짜 종료 함수에 도달했다. `before.log` | 활성 쓰기, 프로세스 종료 감독, 판독 불능 DB에서 종료 신호를 보내지 않는다. 실행 DB의 쓰기 잠금으로 점검과 종료 사이에 활성 단계가 바뀌는 것을 막고, TC 이력이 있는 정상 DB는 바이트를 보존한다. |
| REG-0147 · SSH 배너 | FREE/BUSY 앞에 안내문이 오면 두 경우 모두 UNKNOWN이었다. `before.log`. identity의 배너 유무는 직전 검토 로그에도 기록했다. | identity·공통 설정·리스너별 응답 경계를 사용한다. 정상 배너와 오류 응답·잘못된 Runner·과대 출력을 구분한다. |
| REG-0148 · 오류 DB 교체 | 새 DB가 이전 after를 그대로 반환했다. `before.log` | 낮은 seq, 더 많은 이벤트가 쌓인 새 DB, 관리 reset, 같은 DB의 다음 페이지를 검증했다. PluginClient와 FastAPI로 epoch를 왕복하고 Host의 세션 교체 후 오류를 다시 조회했다. `cursor-http.log` |

## 시험 명령

저장소 루트에서 아래 명령을 사용한다. 전체 로그 처리 규칙은 [로그 처리](../LOG_HANDLING.md)를 따른다.

```sh
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -rs \
  tests/test_connector_run_replay.py tests/test_direct_connector_unit3.py \
  tests/test_direct_connector_unit4.py tests/test_force_stop.py \
  tests/test_multi_plugin_host.py tests/test_multi_plugin_client.py \
  tests/test_agent_monitor_recovery.py backend/gui_test/tests/test_board_connector.py \
  backend/gui_test/tests/test_flashing.py tests/test_plugin_delivery.py \
  tests/test_company_connector_delivery.py tests/test_ssh_bind_probe.py
python3 docs/testing/validate_docs.py
```

초기 퓨징 fixture에서 TC 허용 루트와 등록 BAT 바이트가 잘못되어 접수 전 검사가 실패했다. 이를 바로잡고 별도 기준 트리에서 재현했다. 작업 폴더의 pytest 설정을 따라간 초기 비교 `baseline-a071207.log`는 기준 판정에서 제외하고 독립 경로의 `baseline-isolated.log`를 사용했다. 첫 광역 회귀의 1건 실패는 기존 고아 SSH 시험이 실행 DB 자리에 일반 바이트를 사용한 데서 발생했다. 유효한 SQLite의 기존 UNKNOWN TC 이력 보존과 손상 DB의 무신호 차단을 각각 시험한다. `regression.log`에 당시 실행을 보존했다.

최종 12개 모듈 회귀시험은 365 PASS, 1 SKIP, 경고 3건으로 204.02초에 종료했다. 건너뛴 시험은 Windows 전용 Toolhelp 프로세스 조회다. 상세 결과는 로컬 `final.log`에 보관했다. 문서 검사도 PASS로 상대 링크 2,525개, 요구사항 87개, 시험 항목 323개를 확인했으며 오류는 0건이다.

회사 Linux 계정·제한망, 실제 Windows 프로세스 트리·COM, 실제 BAT·보드 퓨징·UART→ADB, 회사 플러그인 적용과 독립 모델 검토는 NOT_RUN이다.
