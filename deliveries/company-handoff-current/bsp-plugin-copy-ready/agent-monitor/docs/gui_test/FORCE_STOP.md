# 대시보드·보드 커넥터 강제 종료

사용자가 명시적으로 실행하는 로컬 비상 명령이다. 정상 종료와 별도로 제공한다. 진행 중인 TC·빌드가 중단될 수 있으며, 명령 성공은 시험 성공이나 보드의 안전 상태를 뜻하지 않는다. 예약·DB·실행/UNKNOWN 기록은 지우지 않는다.

## Linux Agent Monitor

저장소 또는 전체 전달 폴더 최상위에서 실행한다.

```bash
bash run.sh force-stop
```

해당 설치 home의 supervisor·API·Worker와 확인한 소유 하위 프로세스를 종료한다. 보드 커넥터나 SSH로 다른 호스트에서 실행 중인 외부 작업까지 종료됐다고 간주하지 않는다. 기존 안전 종료는 `bash run.sh stop`이며 작업이 있으면 보류할 수 있다. 강제 종료는 그 작업 게이트를 사용하지 않는 별도 명시 명령이다.

관리자를 직접 호출하거나 다른 설치 home을 사용한다면 다음처럼 같은 home/runtime을 지정한다.

```bash
python3 apps/agent-monitor/manage.py force-stop --home /path/to/existing-home --runtime /path/to/existing-runtime
```

`run.sh`를 사용할 때 기존 `BSP_RUNTIME` 또는 `--runtime`, `--home` 지정은 계속 유지한다. 종료할 설치본의 설정을 다른 runtime에 연결하지 않는다.

## 보드 커넥터

기본 Profile home은 `%USERPROFILE%\.bsp-dashboard\windows`다. 기본 경로로 실행했다면 경로 입력 없이, 종료할 Windows PC의 전체 소스 폴더에서 아래 명령 하나를 실행한다.

```powershell
.\board-connector.bat --force-stop
```

정상 종료 중 Manager가 Host 상태를 확인하지 못하면 `STOP_READINESS_UNAVAILABLE`를 돌려준다.

구형 설치본이 SSH 소유권 기록 누락으로 종료되지 않을 때는 [단일 복구 스크립트](../../deliveries/connector-recovery/stop-board-connector.py)를 Windows PC에 저장한 뒤 `py -3 .\stop-board-connector.py`로 실행할 수 있다. 표준 라이브러리만 사용하며 기본 Profile home은 같다.

사용자 지정 home이 있다면:

```powershell
.\board-connector.bat --force-stop --home "D:\existing-connector-home"
```

Windows 명령은 퓨징 쓰기 잠금과 실행 DB를 먼저 검사한다. 활성 FLASHING, 종료를 확인하는 설치 프로세스 또는 판독할 수 없는 DB가 있으면 `FORCE_STOP_BLOCKED`와 사유를 출력하고 프로세스를 유지한다. 퓨징 종료 후 다시 실행한다. 그 외에는 해당 home의 Manager·Host·SSH 및 확인한 소유 하위 프로세스를 종료한다. 브라우저 탭은 남을 수 있으며 다시 접속할 수 없는 화면이 된다. Linux 서버는 별도이므로 Linux의 강제 종료 명령도 그 호스트에서 실행한다. GUI의 연결 종료는 기존 안전 검사를 유지한다. 이 명령은 패키지 설치·공개 도구 준비·GUI 열기·장비 접속을 시작하지 않는다. 지원 Python은 이미 사용 가능해야 하며 없으면 설치 없이 실패한다.

## 결과와 재시작

- `FORCE_STOPPED`: 이번에 식별한 로컬 소유 프로세스의 종료를 확인했다. 결과의 `execution_state=UNKNOWN`을 시험 PASS나 장비 준비 완료로 해석하지 않는다.
- `FORCE_STOP_PENDING`: 부분 종료·권한·기록·프로세스 탐색/종료 확인이 남았다. 종료 기록은 `force-stop.json`에 남는다. Windows 커넥터의 다음 시작은 현재 프로필을 다시 검사한다. Linux Monitor는 명시적인 종료 확인이 필요하다.
- `FORCE_STOP_BLOCKED`: 소유권을 확인할 수 없다. 포트 점유자나 이름이 같은 모든 Python 프로세스를 추측해 종료하지 않는다. OS 소유권 기록이 없는 과거 Monitor 실행본은 먼저 정상 종료·갱신이 필요하다. 구버전에서 SSH의 PID·생성 시각을 기록하지 않았을 때의 자동 복구는 아래를 따른다.

구형 SSH 실행 기록이 남으면 같은 명령이 먼저 이 설치본의 소유권을 확인한 Manager·Host·SSH를 정리한다. 구형 런처가 살아 있으면 해당 프로세스 트리를 확인하고, 이미 종료됐으면 Windows 프로세스 목록에서 해당 런처의 자식 SSH가 남았는지 확인한다. 다른 부모의 SSH와 재사용된 PID의 새 프로세스는 보존한다. 남은 후보가 없으면 `FORCE_STOPPED`다. 소유권을 입증할 수 없는 SSH가 실제로 남았으면 후보 PID를 표시하고 `FORCE_STOP_PENDING`으로 유지한다. 해당 SSH가 종료된 후 같은 명령을 다시 실행하면 상태를 재검사한다.

### 프로세스가 모두 종료됐는데 DiscoveryIncomplete 또는 PENDING이 남은 경우

갱신된 Windows 소스에서 평소 명령 `.\board-connector.cmd`를 실행한다. 사용자 지정 프로필은 기존 `--home`을 그대로 지정한다. 시작 직전 같은 프로필 잠금을 잡고 Manager·Host·SSH, 기록된 프로세스 세대와 자식 후보, 현재 점유된 잠금을 검사한다. 모두 해제된 것이 확인되면 이전 종료 기록을 갱신하고 즉시 시작한다. 이 검사에서는 프로세스에 종료 신호를 보내지 않는다.

계속 차단되면 `<커넥터 home>\runtime\force-stop.json`의 `detail`, `remaining_processes`(역할·PID), `remaining_locks`를 확인한다. 빈 배열은 검사한 항목이 0개, `null`은 조회 미완료를 뜻한다. 실제로 남은 소유 프로세스는 명시적인 강제 종료로 정리할 수 있다. 잠금 소유자나 조회 권한을 확인해야 하는 경우에는 해당 사유가 표시된다. 이전에 자식 조회가 끊긴 경우 `previous_tree_unverified`가 당시의 불확실성을 보존하며 중단된 실행 결과는 `UNKNOWN`이다.

기존 UTF-8 BOM 및 UTF-16 BOM 기록을 읽을 수 있다. CMD·PowerShell 파이프로 오류를 수집하면 JSON의 `detail`을 디코딩해 한글 원문을 확인한다.

### 강제 종료에서 PermissionError가 표시될 때

Windows의 갱신한 소스 폴더에서 커넥터를 시작했던 계정과 프로필로 강제 종료한다. 예전에 관리자 권한으로 시작했다면 같은 계정의 관리자 PowerShell에서 실행한다. 기존 프로필을 지정했다면 평소와 같은 `--home`을 사용한다.

- 예전 PID가 이미 종료됐거나 생성 시각상 다른 프로세스로 재사용된 것이 확인되면 정리를 계속한다.
- `PID … 종료 권한` 또는 `생성 시각 조회 권한`이면 표시된 PID와 해당 커넥터를 시작한 Windows 권한 수준을 확인한다. 다음 GUI 시작에서도 프로세스 권한 오류의 상세 내용을 볼 수 있다.
- `force-stop.json을 갱신할 수 없습니다`이면 표시된 파일을 열어 둔 프로그램과 프로필의 쓰기 권한을 확인한다. 짧은 파일 점유는 명령이 자동 재시도한다. 파일이 계속 잠겨 있으면 이전 기록을 보존한다.

`FORCE_STOPPED`가 출력되면 같은 프로필로 다시 실행한다.

기록은 Linux `<설치 home>/force-stop.json`, Windows `<커넥터 home>/runtime/force-stop.json`이다. 종료 대상은 OS PID와 생성 시각으로 기록한다. SSH 접속 설정에는 키 파일 경로만 저장한다. Linux는 pidfd를 지원하는 환경, Windows는 process handle 권한이 필요하다. 새 코드로 시작한 Monitor는 소유 supervisor/API/Worker 세대를, 커넥터는 SSH 세대를 함께 기록한다.

종료 확인 후 평소 명령 `bash run.sh` / `.\board-connector.cmd`로 다시 시작한다. 기존 시작 시 복구가 중단된 실행을 UNKNOWN으로 다루며 종료·보드 상태를 확인하기 전 자동 PASS·예약 해제를 하지 않는다. 외부 작업의 실제 종료는 별도 근거가 필요하다. [계약](../design/BOARD_CONNECTOR_CONTRACT.md), [검증·미실행 범위](../testing/runs/20261117-connector-cleanup.md), [회사 전달](../porting/PORT-009.md).

BAT는 기존 CMD를 호출하므로 `board-connector.cmd --force-stop`도 같은 명령이다. `--server-port` 설정 변경과 강제 종료를 한 호출로 결합하지 않는다.

## 주 SSH 시작 전에 Linux 8771에서 현재 Host가 응답한 경우

이 메시지는 이미 열린 경로를 통해 현재 Windows Host의 identity가 확인됐다는 뜻이다. 보드가 보이는 상태에서도 발생한다. Manager는 같은 포트에 주 SSH를 추가하지 않고 다시 확인한다. 판정에는 설정한 Linux 포트를 사용한다.

- 안내에 **이전 주 SSH의 PID**가 있으면, 이 프로필이 같은 서버·계정·포트로 띄운 SSH가 같은 생성 시각으로 살아 있다. 진행 중인 TC나 플래싱을 확인한 뒤 같은 Windows 프로필에서 `board-connector.cmd --force-stop`을 실행한다. 결과가 `FORCE_STOPPED`이고 해당 포트가 `FREE`면 `board-connector.cmd`로 다시 시작한다. 사용자 지정 프로필은 두 명령 모두 같은 `--home`을 지정한다.
- 안내에 **수동 터널 또는 다른 프로필**이 나오면 기존 경로를 계속 사용할 수 있다. Manager가 터널을 관리해야 한다면 기존 터널을 연 사용자가 종료하거나 서로 다른 Linux 포트를 설정한다. 포트가 비면 실행 중인 Manager가 자동으로 재시도한다.

로컬 종료 결과와 함께 `remote_ports`가 출력되고 `runtime/force-stop.json`에 저장된다. `FREE`는 SSH 서버에서 해당 TCP 포트의 LISTEN 행이 없음을 확인한 결과다. `BUSY`이면 서버가 제공한 주소와 프로세스 정보를 확인한다. 계정 권한에 따라 프로세스 정보는 비어 있을 수 있다. `UNKNOWN`이면 구버전에 접속 대상이 기록되지 않았거나 SSH 또는 `ss` 확인이 불가능한 상태다. 이때 회사 Linux에서 `ss -ltnp 'sport = :8771'`로 실제 포트를 확인한다. 예전 단일 복구 스크립트는 오프라인 로컬 종료용이다.

## Windows 실행 기록이 없을 때

같은 Windows 계정에서 `board-connector.cmd --force-stop`을 실행하면 PowerShell의 `Get-CimInstance Win32_Process`로 실행 중인 SSH·Python을 찾는다. 별도 프로필을 썼다면 `--home "D:\BSP 프로필"`처럼 시작할 때 지정한 경로를 준다. 출력의 `discovered_processes`에서 이번 조회로 찾은 역할, PID, 생성 시각을 볼 수 있다.

- Manager·UI·Host·런처는 실행 모듈이나 스크립트와 프로필 경로를 확인한다. 해당 프로필의 `venv\Scripts` 또는 `connector-environments\env-…\Scripts`에 설치된 Python으로 실행 중인 작업도 종료 대상이다. 강제 종료 전에 진행 중인 TC·플래싱을 확인한다.
- 이 버전으로 시작한 주 SSH와 대시보드 SSH는 명령줄에 프로필 식별값이 있어 PID 파일이 지워져도 찾을 수 있다. 구버전 SSH는 남은 PID·생성 시각 또는 확인된 부모 프로세스 트리로 식별한다. 두 근거가 모두 사라진 구버전 SSH는 수동 터널과 구분할 수 없다.
- 종료 대상을 Windows 프로세스 핸들로 확인하고 종료 후 다시 조회한다. 조회 실패 또는 잔여 대상은 `FORCE_STOP_PENDING`으로 표시한다. 로컬 종료 후 Linux 포트가 `BUSY`면 해당 포트의 소유자를 확인한다.

### SSH 터널 소유권 기록 오류 후 복구

현재 전달본의 `board-connector.cmd --force-stop`과 단독 `py -3 .\stop-board-connector.py` 모두 종료 전에 현재 Windows 계정의 커넥터 Python·SSH를 조회한다. 시작할 때 사용한 계정·권한과 같은 `--home`을 사용한다. 터널 상태 파일에서 PID가 빠졌어도 같은 runtime의 `ssh-ownership.json`에서 PID와 생성 시각이 현재 SSH와 일치하면 종료 대상으로 사용한다.

`runtime\force-stop.json`의 `remaining_locks`와 `remaining_processes`에서 재검사 시 남은 잠금명과 확인된 프로세스의 역할·PID를 확인한다. 예를 들어 `ssh-tunnel.lock`과 UI PID가 함께 남으면 그 PID는 확인된 UI를 가리킨다. 잠금 소유자는 별도로 확인해야 한다. 프로세스 종료와 잠금 해제가 확인되면 두 명령 모두 `FORCE_STOPPED`를 기록한다. 단독 스크립트는 오프라인으로 동작한다.
