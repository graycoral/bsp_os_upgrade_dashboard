# 회사 전달 폴더

현재 전달본은 **PORT-022**다. [복사할 폴더·회사 인수 절차](company-handoff-current/00_START_HERE.md)와 [직전 공식본 대비 변경 파일](company-handoff-current/MANIFEST_DELTA.tsv)을 확인한다. 다음 전달 때도 같은 `company-handoff-current/` 위치를 사용한다.

Windows에서 기존 커넥터 작업을 강제로 중단하려면 [단일 종료 스크립트](connector-recovery/stop-board-connector.py)를 해당 PC에 복사하고 PowerShell에서 `py -3 .\stop-board-connector.py`를 실행한다. 실행 중인 TC는 중단될 수 있다. 이 스크립트는 활성 퓨징이 확인되면 종료를 차단한다. 기본 Profile home을 자동으로 찾고 사용자 지정 설치에는 `--home`을 사용한다. `FORCE_STOPPED`가 출력되면 해당 설치본의 로컬 종료가 확인된 것이다. [부분 종료와 재시도](../docs/gui_test/FORCE_STOP.md)

과거 전달본은 Git 커밋으로 복구한다. [이전 전달본 10개의 목록과 복사 경로](https://github.com/graycoral/bsp_os_upgrade_dashboard/blob/a75fff27dbeae987f83c8563775249d775fccfd8/deliveries/README.md)를 참고한다.
