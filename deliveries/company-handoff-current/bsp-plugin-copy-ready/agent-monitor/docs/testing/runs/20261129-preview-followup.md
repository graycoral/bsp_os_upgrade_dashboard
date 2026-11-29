# 개인 퓨징 미리보기와 HTTP 다중 창 후속 검증

실행 ID `20261129-preview-followup` · T-326 · REG-0149~0151. 기준 `dff049d`, 제품 및 시험 커밋 `ef7560e60d13dea6574318ec082ce8385c1f82b9`. macOS Python 3.11에서 임시 런타임, 워커가 정지된 모의 Host, HTTP 참조 클라이언트와 로컬 루프백을 사용했다.

| 사례 | 수정 전 관측 | 수정 후 확인 |
|---|---|---|
| 호출 폴더와 프로젝트 | 변경한 프로젝트와 Python 기본 프로젝트 모두에서 미리 본 A와 다른 이미지 B가 제출 함수까지 도달했다. 시험 대역에서 제출을 중단했다. | CLI 기본 cwd를 하위 폴더로 바꾸거나 Python 기본 프로젝트로 전환한 경우 모두 제출 전 409 PREVIEW_CHANGED. 내용이 같아도 TC 루트가 바뀌면 거절한다. |
| 연속 빌드와 미소비 미리보기 | A 접수 후 B를 한 번만 미리 봐도 버전 없는 실행이 거절됐다. | A/B/C를 각각 한 번 미리 본 뒤 버전 없이 접수했고, 각 Run의 설치물 스냅샷이 해당 미리보기와 일치했다. 미소비 미리보기 두 개는 버전 생략·이전 버전을 거절하고 최신 버전만 접수했다. |
| HTTP 다중 창 | 두 창의 TC 패턴 또는 설치물이 다른데도 첫 창의 인자 없는 실행이 거절되지 않았다. | 충돌 시 암묵적 실행 0건. 최신 선택의 설치물·패턴을 명시하면 접수하고, 늦게 도착한 이전 창의 암묵적 재실행은 차단한다. 준비 결과를 기다리는 동안 다른 창이 미리보기를 바꾼 경우에도 새 기록을 보존한다. |
| 이전 런타임과 실패 복구 | 이전 파일에 유효한 TC 루트와 전역 순서가 없다. | 이전 파일을 보존하고 재확인 후 전환한다. 제출 응답 실패 시 미소비 상태를 유지하고 확인된 재시도 후에만 소비한다. 기존 HTTP 응답 유실 시험에서 같은 키·요청·토큰의 재사용도 확인한다. |

## 실행과 근거

수정 전 추가 방지 시험은 5 FAIL(`before.log`). 수정 후 집중 시험은 13 PASS(`guards-final.log`). 전체 stdout/stderr는 저장소에서 제외한 `.local-reports/20261129-preview-followup/`에 보존한다. 원본 수치에는 같은 시험이 여러 실행에 포함된다.

```sh
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest -q -rs \
  tests/test_plugin_runtime.py tests/test_connector_run_replay.py \
  tests/test_direct_connector_unit3.py tests/test_direct_connector_unit4.py \
  tests/test_force_stop.py tests/test_multi_plugin_host.py tests/test_multi_plugin_client.py \
  tests/test_agent_monitor_recovery.py backend/gui_test/tests/test_board_connector.py \
  backend/gui_test/tests/test_flashing.py tests/test_plugin_delivery.py \
  tests/test_company_connector_delivery.py tests/test_ssh_bind_probe.py \
  backend/gui_test/tests/test_shared_connector_control.py backend/gui_test/tests/test_plugin_integration_service.py
python3 docs/testing/validate_docs.py
```

최종 제품·시험 커밋에서 15개 모듈 회귀는 434 PASS, 1 SKIP, 경고 3건, 213.46초에 종료했다(`final.log`). 건너뛴 한 건은 Windows Toolhelp 프로세스 조회다. 패키지·플러그인 4개 모듈의 별도 재시험은 89 PASS(`committed.log`). 문서 검사는 상대 링크 2,540개, 요구사항 87개, 시험 항목 325개에서 오류 0건이었다(`docs-final.log`).

회사 설치·회사 SSH·실제 Windows·보드 퓨징은 NOT_RUN. 현재 공식 전달본은 [PORT-022](../../porting/PORT-022.md)의 전환 절차를 적용하기 전 버전이다.

## 2026-11-30 · Gemini 최종 독립 재검토

검토 대상은 `f8762c18855ff3c4382381d419d297400e2c0834`이고 제품·방지 시험은 `ef7560e`다. Gemini는 REG-0149(런타임·TC 루트 확인), REG-0150(연속 빌드와 응답 실패), REG-0151(HTTP 다중 창 충돌)과 문서·CLI 계약 `2026-11-29.4`를 모두 PASS로 판정했다. 최종 판정은 **APPROVED**이며 이 검토 범위에 남은 코드·문서 결함은 0건이다. 회사 설치·SSH·Windows·장비 인수는 NOT_RUN이다.

검토 원본은 로컬 Antigravity 보고서 `f8762c1_final_review_report.md`이며 SHA-256은 `710ceca5b15f3521cec63bfd193b4937936c16202bf6d0399e6b35bfbf4ef603`다.
