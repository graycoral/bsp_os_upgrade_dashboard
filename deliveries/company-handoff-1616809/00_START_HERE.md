# PORT-019 회사 전달본 · TC 경로 실행과 실패 로그

**Linux에는 [bsp-plugin-copy-ready-20261129-1616809](bsp-plugin-copy-ready-20261129-1616809/README.md) 폴더 전체를 복사한다.** 회사 플러그인 저장소의 새 버전 디렉터리에 둔다. Windows에는 같은 패키지 안의 `agent-monitor/` 전체를 복사한다. 운영 중인 Host를 유휴 상태에서 중지하고 프로필·SQLite를 백업한 뒤 교체한다. 회사의 기존 runtime, SSH 설정, 프로젝트별 실행 이력을 유지한다. 이 폴더는 PORT-019만 고정해 적용할 때 사용한다. [전체 버전 목록](../README.md)

[PORT-019 이식 안내](../../docs/porting/PORT-019.md)에 Windows 보드 ID·ADB 시리얼 매핑, DB v4 적용·복원, 회사 인수 절차가 있다. 플러그인은 TC 루트를 넘기고 Run ID를 빌드에 연결한다. 실패 시 `active_analysis.attempt_id`로 해당 TC의 로그와 보드별 커널 로그를 조회한다.

```sh
python3 -IB plugin.py verify . --pristine
python3 plugin.py test run --tc-root "$TC_ROOT" --no-follow
python3 plugin.py test status "$RUN_ID"
python3 plugin.py test logs "$RUN_ID" --failure-attempt "$ATTEMPT_ID"
```

| 검증 항목 | 고정값 |
|---|---|
| 기능 원본 커밋 | `161680977a2e7d7a581550d7acb5c6bcbb6a84ed` |
| 패키지 release ID | `82595454a78e418b0b58d761f1b02ed56e2a6dc3de4a68d58e6100d820a56b7f` |
| PLUGIN_PACKAGE.json SHA-256 | `15a071c83fa47f1e4c1d89e13545a0131d0525bb0649b4acc3f81cd30cf35ad7` |
| RELEASE_EVIDENCE.json SHA-256 | `ef77f128b04c4bb0413ea03d780cc47fd2514236fa8965138a11dcb891c75d70` |

[이전 PORT-018 패키지](../company-handoff-7691c0e/00_START_HERE.md)와 비교한 [60개 경로의 전후 해시](MANIFEST_DELTA.tsv), [동작 변경 목록](BEHAVIOR_CHANGES.json), [릴리스 검증 기록](RELEASE_EVIDENCE.json)을 제공한다. 독립적으로 확보한 기대 해시와 신뢰하는 원본 검증기로 다음을 실행한다. `PRIOR`와 `CURRENT`는 각 패키지 루트이고 `EVIDENCE`는 이 안내서가 있는 디렉터리다.

```sh
python3 -IB "$TRUSTED_PLUGIN" verify-evidence "$PRIOR" "$CURRENT" "$EVIDENCE" --sha256 "$EXPECTED_SHA256"
```

두 UI를 포함한 고정 소스 패키지의 무결성과 이전 버전 대비 증거를 로컬 검증했다. 실제 보드의 UART ADB 진입 명령, 커널 로그 권한, 회사 플러그인의 수신 결과는 현장에서 확인한다.
