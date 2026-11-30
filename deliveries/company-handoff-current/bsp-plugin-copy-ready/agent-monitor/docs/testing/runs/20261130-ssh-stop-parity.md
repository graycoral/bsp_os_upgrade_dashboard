# Windows SSH 소유권 기록과 단독 강제 종료

RQ-71 · T-271 · REG-0152. 실행 ID `20261130-ssh-stop-parity`. 수정 전 원본 `64552b0a8967c2e392c0bec7d3e6d52018bd400d`.

## 재현

임시 프로필의 SSH 터널 잠금과 Windows 프로세스 목록을 모의하고, 수동으로 실행한 다른 프로세스를 함께 둔다. 일반 명령과 단일 파일 복구 도구에 아래 조건을 각각 적용한다.

| 조건 | 확인할 결과 |
|---|---|
| 터널 상태 파일 없음. CIM에서 같은 프로필의 SSH를 식별 | 해당 SSH 종료 및 잠금 해제 후 `FORCE_STOPPED`. 무관한 프로세스 보존 |
| 터널 상태 파일 없음. 같은 runtime의 SSH 소유 기록만 현재 PID·생성 시각과 일치 | 같은 결과를 종료 기록에 저장 |
| 소유 기록의 PID가 재사용됨. SSH 잠금과 해당 프로필 UI가 남음 | 종료 신호 없이 대기. 잠금명과 UI PID를 표시하고 `FORCE_STOP_PENDING`을 저장 |

수정 전 `tests/test_force_stop.py -k 'locked_ssh_uses or unowned_ssh_lock'` 결과는 4 FAIL, 2 PASS였다. 일반 명령은 소유 기록만 남았을 때 잠금 검사에서 중단했다. 단일 파일은 종료 대상 선정 이후에만 CIM을 조회했고 잠금 검사에서 중단하면 PID와 잠금 상세를 기록하지 않았다.

Windows 실프로세스 시험은 임시 프로필과 별도 폴더로 복사한 단독 스크립트, 격리된 Python과 로컬 소켓에 연결한 OpenSSH를 사용한다. 회사 Windows 계정·SSH 서버·실장비 인수는 NOT_RUN이다.

## 로컬 재시험

구현·회귀 시험 커밋 `aa8f8626b1aa3c2bd38e02c5b895bf0946c23f0d`. macOS · Python 3.11에서 임시 프로필과 Windows 프로세스 모의를 사용했다.

| 시험 파일 | 결과 |
|---|---|
| `tests/test_force_stop.py` | 82 PASS, 1 SKIP. 소유 SSH가 종료된 뒤에도 잠금이 남으면 PENDING이 유지되고 재시도로 복구됐다. 다른 프로필의 소유 기록은 거부했다. |
| `test_board_connector_launcher.py`, `test_setup_runtime.py`, `test_direct_connector_unit2.py` | 94 PASS, 36 SKIP. 첫 실행에서 샌드박스의 루프백 제한으로 4건 실패한 뒤 로컬 소켓을 허용해 재시험했다. |
| `test_plugin_delivery.py`, `test_company_connector_delivery.py` | 22 PASS. 첫 실행은 로컬 소켓 차단으로 2 FAIL, 20 PASS였다. |

로컬 전용 원본 로그는 `.local-reports/20261130-ssh-stop-parity/`에 보관한다. Windows 전용 사례를 포함한 SKIP 건은 위 PASS 건수에 포함하지 않았다.
