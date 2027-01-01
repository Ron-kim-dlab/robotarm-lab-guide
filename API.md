# 팀 웹앱에서 실험실 API 사용하기

실험실이 설치된 RobotArm 폴더에서 아래 명령을 실행하세요. Python 3.12용 배포본 기준입니다.

~~~powershell
.\.venv\Scripts\python.exe -X utf8 robotarm_api.pyc
~~~

브라우저에서 [실습 화면](http://127.0.0.1:8765/)을 열거나 별도 창에서 `python examples/api_plan.py`를 실행하세요. 스크립트 경로는 내려받은 폴더에 맞춰요. 종료는 Ctrl+C입니다.

| 요청 | 입력 | 결과 |
|---|---|---|
| GET /api/v1/health | 없음 | ready, motor_control은 false |
| POST /api/v1/plan | JSON {"color":"green"} | planned, left, 101동 |
| POST /api/v1/detect | JPEG 또는 PNG 원본 바이트 | 사진 속 큐브 후보 또는 대기 |
| POST /api/v1/training | 실험실의 두 카메라 큐브 학습 JSON | 시연 수와 학습 횟수 요약 |
| POST /api/v1/result | application/x-ndjson 형식의 실행 기록 | 판정 요약과 중복 방지용 log_key |

기본 큐브용 API는 모터를 움직이거나 학습을 시작하지 않습니다. 물체 등록 화면의 임의 라벨을 색으로 보내지 마세요. `planned`는 예정, `camera_match`는 카메라 판정 일치입니다. 실제 도착은 사람이 확인해요. 팀 화면에서 같은 log_key가 다시 들어오면 이전 기록을 보여 주세요.

웹앱이 다른 포트에서 실행 중이면 서버 시작 명령에 `--origin http://localhost:5173`처럼 실제 주소를 추가하세요. 접속 오류가 나면 서버 창과 포트를 확인하고 [모의 배송](examples/delivery.py)으로 화면부터 시험하세요.
