# B조 프로젝트 가이드 | miniAuto와 SO-ARM101 Pro

**카카오모빌리티 AI 주니어랩 7기 · 4~7팀 · 문제 카드 B1~B10**

**첫 시험**  초록 큐브를 101동으로 보낼 때, 화면에서 ‘예정’과 ‘도착 확인’을 구분하고 같은 송장을 한 번만 셀 수 있을까요?

| 지금 할 일 | 시작할 곳 | 확인할 결과 |
|---|---|---|
| 장비 없이 첫 화면 만들기 | 5장 `demo.html` | 거리값이 없으면 출발을 막고, 같은 요청을 연속으로 눌러도 한 번만 세요. |
| 배송지와 도착 판정 시험하기 | 3장 시험 1~3 또는 시험 4의 로컬 API | 분류할 칸, 카메라 판정, 사람이 확인한 결과를 구분해요. |
| 로봇팔에 직접 가르치기 | 3장 ‘내 AI 가르치기’ | 우리 팀이 녹화한 시연과 모델의 예측을 비교해요. |
| miniAuto가 멈추는 거리 바꾸기 | 4장 M03 → M06 | 같은 코스에서 30cm와 35cm 설정의 실제 정지 거리를 비교해요. |

이 문서 한 개를 ChatGPT 프로젝트 소스에 넣어요. 아래 첫 질문을 복사하고 내 역할을 적어 보세요. 각 예제의 실행 위치와 필요한 파일을 확인하고, 원하는 코드 블록을 골라요. 이 문서를 올려도 노트북에 프로그램이 설치되거나 로봇에 코드가 전송되지는 않아요.

> 나는 B조의 [역할]이야. 우리 팀이 고른 카드는 [번호]야. 이 가이드에서 쓸 만한 기능 두 가지와 각 기능을 확인할 방법을 찾아 줘. 필요한 장비와 사람이 맡을 일도 알려 줘.

## 파일 준비

[로봇팔 실험실 v1.6.0](https://github.com/Ron-kim-dlab/robotarm-lab-release/releases/tag/v1.6.0)의 B.zip을 사용합니다. miniAuto와 시리얼 모니터는 런처의 조별 자료를 확인하세요. [모의 화면](examples/demo.html)은 다운로드해서 브라우저로 열 수 있습니다.

## 1. 프로젝트 진행

### 1-1. 문제를 먼저 골라요

- 2장에서 우리 조 카드 두 장을 골라 비교해요. 누가 언제 어디서 어떤 불편을 겪나요? 한 장을 고른 이유를 말하고 6장의 팀 기록에 적어요. 카드의 숫자는 상황을 이해하기 위한 예시예요.

### 1-2. 다섯 역할을 정해요

- 팀장은 목표와 진행 상황을 확인하고 막힌 팀원을 도와요.
- 부팀장은 기능, 동작 순서, 화면과 시험 결과를 기록하고 바뀐 결정을 공유해요.
- miniAuto 담당은 M 번호를 고르고 이동과 정지 조건을 시험해요.
- 짝 로봇 담당은 짝 로봇이 맡을 동작을 정하고 주의사항을 확인해요.
- 웹 화면 담당은 어떤 버튼을 누르면 화면이 어떻게 바뀌는지 만들어요.
- 모두 한 가지씩 직접 시험하고 작동 원리를 설명해요.

### 1-3. 웹 화면과 로봇이 주고받을 신호를 정해요

- 웹에서 [버튼]을 누르면 [요청 번호]와 [예상 목적지]를 표시해요. 버튼을 연속으로 눌러도 같은 주문은 한 번만 등록해요.
- 차량 담당이 miniAuto의 정차를 확인해요. 차량 연결 코드가 준비되기 전에는 사람이 누르는 ‘정차 확인’ 버튼으로 시험해요.
- 로봇팔 담당은 고정된 작업대에서 한 번 분류하고, 팔이 복귀한 뒤 팀원이 도착 칸을 확인해요. 짐을 차에 싣고 내리는 일은 사람이 맡아요.
- 웹 담당은 요청, 카메라 판정, 사람 확인, 인계 완료를 구분해요. **인계가 끝난 뒤에만 출발 안내**를 표시해요. 아래 웹 예제와 로컬 API는 실제 차량이나 팔에 이동 명령을 보내지 않아요.

### 1-4. 작게 시험해요

- 예를 들어 모의 거리 45cm와 20cm를 넣어 30cm 이내에서만 ‘가까움’이 뜨는지 봐요. 거리값이 없을 때는 출발을 막고 점검 안내를 띄워요. 연결 코드가 준비됐는지 멘토와 확인해요.
- ChatGPT에서는 계획과 질문을 정리해요. 실제 파일은 노트북의 Codex에서 열어요. 실행 파일, 보드 코드, USB 연결은 멘토와 준비해요.

**Codex에 보낼 말의 예시**

> “M03을 참고해서 차는 멈춘 채 거리값을 확인하고 싶어. 우선 실제 차 없이 45cm, 20cm, 값 없음 순서로 화면이 어떻게 바뀌는지 시험해 줘. 업로드는 하지 마.”

### 1-5. 발표를 준비해요

- 어떤 사람을 도왔나요? 한 가지 동작을 시연하고, 실제 결과와 처음 생각이 달랐던 점을 설명해요. 사람이 한 일, 모의로 보여 준 일, 로봇이 실제로 한 일을 구분해요.

## 2. 우리 조 문제 카드 10장

카드 속 숫자는 상황을 떠올리기 위한 예시예요. 먼저 당사자의 말을 읽고, 로봇이 도울 수 있는 순간을 찾아요. 뒤의 시연 아이디어는 팀이 바꿔도 돼요.

### B1 · 짐 싣느라 택시가 오래 서 있어요

**짐 많은 승객 · 택시 승강장**

기차역 택시 승강장에는 큰 여행 가방을 두세 개씩 가진 승객이 많아요. 승객은 무거운 가방을 하나씩 들어 트렁크에 넣느라 낑낑대요. 기사님이 내려서 도와주는 동안 택시 한 대가 3~4분씩 서 있어요. 그 사이 뒤에 선 택시들과 기다리는 사람들의 줄이 점점 길어져요. 짐이 많은 가족 한 팀 때문에 승강장 전체가 멈추기도 해요.

> “빨리 실어야 하는데, 뒤에서 기다리는 사람들 눈치가 보여서 더 허둥대요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B2 · 섞인 택배를 나누기 힘들어요

**택배 기사 · 아파트 단지**

택배 기사님은 하루에 300개가 넘는 상자를 날라요. 트럭 짐칸에는 101동부터 110동까지의 택배가 뒤섞여 실려 있어요. 동 앞에 차를 세울 때마다 그 동의 상자를 찾느라 다른 상자들을 이리저리 옮겨요. 상자 하나를 빠뜨려서 다른 동에 갔다가 다시 돌아오기도 해요. 이렇게 상자를 고르는 데만 하루에 한 시간 넘게 걸려요.

> “상자를 나르는 시간보다 찾는 시간이 더 길 때도 있어요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B3 · 집에 없을 때 택배가 없어져요

**택배 받는 사람 · 집 앞**

맞벌이 부부는 아침 8시에 나가서 밤 8시에 집에 돌아와요. 낮에 온 택배는 하루 종일 현관문 앞에 놓여 있어요. 소나기가 오면 상자가 젖고, 여름에는 상자 속 음식이 상하기도 해요. 지난달에는 운동화가 든 상자가 아예 사라졌어요. 택배가 오는 날이면 일하면서도 계속 신경이 쓰여요.

> “문 앞에 택배가 잘 있을까, 하루 종일 걱정돼요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B4 · 가까운데도 배달이 늦어요

**손님 · 동네 편의점**

편의점은 걸어서 5분 거리지만, 비 오는 밤이라 배달을 시켰어요. 그런데 배달 기사님이 다른 곳을 들렀다 오느라 40분이 지나도 오지 않아요. 편의점 직원은 계산대를 비울 수 없어서 직접 갖다줄 수도 없어요. 아이스크림은 녹고, 손님은 기다리다 결국 주문을 취소해요. 편의점도 손님도 모두 손해를 봐요.

> “5분 거리인데, 40분째 기다리고 있어요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B5 · 버스에 두고 내린 물건을 못 찾아요

**승객 · 버스 종점**

학생이 버스에서 졸다가 급하게 내리면서 필통을 두고 내렸어요. 하루가 끝나면 기사님이 버스 안에 남은 물건을 모아 종점 사무실에 맡겨요. 사무실에는 우산, 지갑, 휴대폰, 인형이 상자에 뒤섞여 쌓여 있어요. 주인이 전화를 해도 직원이 상자를 하나하나 뒤져야 해요. 찾는 데 며칠이 걸리고, 끝내 주인을 못 찾는 물건도 많아요.

> “파란색 필통이요, 혹시 있나요? 벌써 세 번째 전화예요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B6 · 충전기가 너무 무거워요

**어르신 운전자 · 전기차 충전소**

일흔 살 할아버지는 얼마 전 전기차를 샀어요. 그런데 빠른 충전기의 케이블은 팔뚝만큼 굵고 아주 무거워요. 손잡이를 들어 차의 충전구에 맞춰 꽂는 데 한참이 걸려요. 겨울에는 케이블이 딱딱하게 굳어서 더 힘들어요. 충전기 앞에서 10분 넘게 씨름하다가 결국 지나가는 사람에게 부탁하기도 해요.

> “충전하러 갈 때마다 팔이 아플 걱정부터 해요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B7 · 무거운 가방을 내리기 힘들어요

**여행객 · 공항 짐 찾는 곳**

비행기에서 내린 여행객들이 짐 찾는 곳의 돌아가는 벨트 앞에 모여요. 내 가방이 다가오면 재빨리 잡아서 들어 내려야 해요. 20kg이 넘는 가방은 키가 작은 사람이나 어르신에게 너무 무거워요. 놓치면 가방이 한 바퀴를 다 돌 때까지 또 기다려야 해요. 그 사이 미리 불러 둔 택시 시간도 지나 버려요.

> “잡았는데 너무 무거워서 놓쳤어요. 한 바퀴 돌아오려면 한참 걸려요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B8 · 짐 싣느라 픽업존이 막혀요

**마트 손님 · 마트 픽업존**

마트 픽업존은 미리 주문한 물건을 차에 바로 싣고 가는 곳이에요. 주말에는 생수, 쌀, 세제처럼 무거운 짐을 한가득 싣는 손님이 많아요. 손님이 짐을 하나씩 트렁크로 옮기는 동안 차가 5분 넘게 서 있어요. 픽업존은 세 칸뿐이라 뒤에 온 차들은 도로까지 줄을 서요. 경적 소리가 울리면 손님은 마음이 더 급해져요.

> “빨리 실으려고 서두르다가 달걀을 떨어뜨렸어요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B9 · 섞인 재활용을 다시 나눠야 해요

**수거 기사 · 재활용 센터**

수거 기사님이 아파트에서 모아 온 재활용 자루에는 캔과 플라스틱병, 유리병이 뒤섞여 있어요. 재활용 센터에서는 이것들을 종류별로 다시 나눠야 새로 쓸 수 있어요. 기사님과 직원들은 움직이는 벨트 앞에 서서 하루 종일 손으로 골라내요. 날카로운 캔에 손을 베이기도 하고, 냄새도 심해요. 미처 다 나누지 못한 재활용품은 그냥 쓰레기로 버려지기도 해요.

> “하루 종일 고르다 보면 손목이 너무 아파요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

### B10 · 택시에서 내린 뒤 짐을 들기 힘들어요

**어르신 · 병원 앞**

할머니는 일주일에 두 번, 택시를 타고 큰 병원에 가요. 갈 때마다 약 봉투와 갈아입을 옷이 든 무거운 가방을 챙겨요. 병원 앞에 내리면 트렁크에서 가방을 꺼내는 것부터 힘들어요. 짐을 내리는 동안 뒤차들은 경적을 울리고, 기사님도 마음이 급해져요. 가방을 들고 병원 입구까지 걷는 짧은 길도 할머니에게는 멀게 느껴져요.

> “가방이 무거워서, 입구까지 가는 동안 두 번은 쉬어요.”

① 누가 불편할까?   ② 언제 · 어디서?   ③ 얼마나 자주, 얼마나 불편할까?   ④ 우리 로봇(miniAuto + 로봇팔)이 도울 수 있을까?

## 3. SO-ARM101 Pro로 큐브 분류하기

사람이 리더 팔을 움직이면 팔로워 팔이 관절 각도를 따라가요. 시연을 녹화하고 모델을 학습하는 일은 별도 단계예요. 이번 프로젝트에서는 가벼운 큐브로 짐을 대신해요. miniAuto가 멈췄는지 확인한 뒤 누가 큐브를 놓고 누가 도착을 확인할지 정해요.

| 방법 | 기준 | 확인할 점 |
|---|---|---|
| 리더 조종 | 사람이 리더를 움직여요. | 팔로워의 집게가 블록을 놓았나요? |
| 규칙 분류 | 고정 카메라 원본에서 초록은 왼쪽, 빨강은 오른쪽이에요. | 색을 못 읽으면 보류했나요? |
| 내 AI 가르치기 | 두 카메라와 관절 기록으로 학생이 직접 모델을 학습시켜요. | 녹화에 쓰지 않은 위치에서도 집고 놓았나요? |

### 실험실 열기

1. 선생님이나 멘토가 준비한 Windows용 `RobotArm` 폴더를 찾아요. 이미 학생용 프로그램이 있다면 이 폴더에서 시작해요. 처음 설치하는 PC는 멘토가 설치판 한 가지로 `00_install.cmd`와 `01_check.cmd`를 완료한 뒤 진행해요.
2. 학생용 ZIP의 내용을 준비된 폴더에 넣을 때는 멘토와 함께 확인해요. `로봇팔_실험실_v1.6.0.exe`와 `RobotArm_support`, `robotarm_project.pyc`, `robotarm_api.pyc`, `robotarm_api.html`이 같은 위치에 있어야 해요. 폴더가 한 겹 더 생기지 않게 해요.
3. 실행 파일을 열면 **리더로 조작하기**, **규칙으로 분류하기**, **내 AI 가르치기**가 보여요. 설치 폴더 오류가 나면 멘토와 `.venv` 또는 CUDA용 `.venv-cuda`의 Python 설치 상태를 확인해요. 학생용 ZIP만으로는 이 환경이 설치되지 않아요.
4. 모터 없이 시작할 때는 아래 **시험 1~3**의 Python 예제나 **시험 4**의 웹 화면을 사용해요. 학습까지 끝냈다면 **예측 비교**에서 팔을 움직이지 않고 시연을 볼 수 있어요.

**실물 사용 전**  선생님이 이 세트의 두 팔 고정, 보정, 초기 자세, 카메라와 도착 칸, 전원 차단 위치를 확인해요. 세트 이름은 실제 장비와 등록 자료를 연결해요. 다른 팀의 보정값이나 포트 번호를 복사하지 않아요. 장비 등록 안내가 뜨면 멘토에게 알려 주세요.

**구동 중**  팔로워와 집게에 손을 대지 않아요. 카메라나 통신이 다시 연결되면 동작이 이어질 수 있어요. 평소에는 물건을 내려놓고 ‘메인으로’ 또는 ‘복귀 후 종료’를 선택한 뒤 복귀가 끝날 때까지 기다려요. 예상과 다르게 움직이면 즉시 긴급 중지나 Esc를 사용하고 멘토에게 알려요. 멈춘 뒤 팔이 내려올 수 있어요.

### 리더로 조작하기

손으로 움직일 팔이 리더, 따라 움직이는 팔이 팔로워예요. 두 팔의 포트와 손목 카메라 화면을 확인해요. 작업 공간을 비우고 화면에서 시작을 승인해요. 먼저 물건을 잡지 않은 상태로 리더를 움직여 팔로워가 같은 방향으로 움직이는지 봐요. 다음에는 리더로 큐브 한 개를 집어 정한 칸에 내려놓아요. 이 단계만으로 학습용 시연이 저장되지는 않아요.

### 규칙으로 분류하기

고정 카메라가 큐브의 위치와 색을 찾고, 미리 기록한 집기 동작과 도착 칸을 이용해요. 선생님과 처음 기준 경로를 시험할 때는 큐브를 치워요. 화면에서 준비가 끝났다고 나오면 출발 영역에 큐브 한 개를 안내선과 나란히 놓아요. 화면을 반전해도 왼쪽과 오른쪽은 **고정 카메라 원본 기준**이에요.

초록과 빨강을 한 번씩 시험해요. 색을 못 읽으면 조명과 가림을 확인하고, 잘못 집으면 출발 위치와 방향부터 확인해요. 대각선으로 놓인 큐브는 집게에 걸릴 수 있으니 반듯한 큐브로 먼저 성공 여부를 확인해요.

### 내 AI 가르치기

고정 카메라는 작업대 전체를 보고 손목 카메라는 집게 끝과 큐브가 어떻게 맞물리는지 보여 줘요. 프로그램은 두 영상과 관절의 움직임을 함께 기록해요. 이 실습에서는 학생이 직접 시연을 고르고 학습을 시작해요.

1. **새 실습**을 눌러 우리 팀 기록을 구분해요. 이어서 할 때는 **내 실습**에서 시작 시각을 골라요. 고정 카메라와 손목 카메라가 서로 바뀌지 않았는지 확인해요.
2. **시연 녹화**에서 두 팔을 연결해요. ‘3초 후 연동 및 녹화’를 누르고 ‘녹화 중’이 보이면 리더로 접근 → 집기 → 들기 → 목표 칸에 놓기 → 처음 자세로 돌아오기를 보여 줘요. 팔이 낮고 안정적일 때 Space로 마쳐요.
3. 재생해서 온전히 옮긴 시연만 **성공 · 학습 후보**로 선택해요. 떨어뜨리거나 손으로 도운 장면은 제외해요. 처음에는 색마다 한 번씩 연습하고, 다음 목표는 초록 10회와 빨강 10회예요. 카메라, 시작 자세, 도착 칸은 유지하고 출발 위치만 조금씩 바꿔요. 비교용 위치 한 곳은 녹화에서 빼 두세요.
4. **자료 만들기**에서 자동으로 잘라 낸 대기 구간을 살펴봐요. 집거나 놓는 장면이 남았으면 ‘선택한 시연을 LeRobot 데이터셋으로 변환’을 눌러요. 완료 후 실습 메인으로 돌아와요.
5. **직접 학습**에서 학습 자료의 시각과 색별 개수를 확인해요. 첫 실험은 두 모델 각각 400회로 시작해요. ‘학습 시작’을 누르고 결과를 기다려요. 새 시연을 추가하면 자료를 다시 만들고 다시 학습해야 반영돼요.
6. **예측 비교**에서 ‘내 모델’의 학습 시각을 확인하고 시연을 선택해요. 3D 화면에서 접근 방향과 집게를 여는 시점을 비교해요. 관절 오차가 작아도 처음 보는 위치에서 집기에 성공한다는 뜻은 아니에요.
7. **AI로 분류**에서 같은 모델을 고르고 ‘카메라 연결’로 두 화면을 확인해요. 한 개를 놓고 ‘색깔별 분류’를 누른 뒤 경로와 도착 칸을 확인해요. 모두 손을 치운 뒤 화면에서 한 번 실행을 승인해요. 멘토의 장비 등록이 끝나지 않았다면 예측 비교까지만 진행해요.

**우리 모델이 맡는 일**  영상과 관절을 함께 보는 모델과 관절 움직임을 보는 모델의 예측을 평균 내요. 실제 분류에는 위치 보정과 저장한 도착 칸도 쓰여요. 초록은 왼쪽이라는 규칙과 팀이 붙인 ‘101동’이라는 이름은 사람이 정해요.

**비교 실험**  같은 출발 위치에서 규칙 분류와 AI 분류를 각각 시험해요. ‘집었는지’, ‘정한 칸에 놓았는지’, ‘사람이 도왔는지’를 따로 기록해요. 학습 중이라면 녹화한 시연을 보여 주고 직접 조종한 장면이라고 밝혀요.

### 카드별로 두 칸에 의미 붙이기

색은 물건에 붙인 약속이에요. 예를 들어 B9에서는 사람이 재질을 정해 색을 붙여요. QR을 쓰려면 별도 판독 과정이 필요해요. 큐브 색상 판정만으로 재질이나 QR을 읽을 수는 없어요.

| 카드와 문제 | 초록 왼쪽 / 빨강 오른쪽 | 팀이 구현할 기능과 성공 기준 |
| --- | --- | --- |
| B1 택시 짐 싣기 | 앞차 짐 / 다음 차 짐 | 정차 확인 뒤 해당 차의 짐만 처리한다. 차 한 대당 대기 시간을 잰다. |
| B2 동별 택배 | 101동 / 102동 | 송장 번호를 선택해 예상 동과 도착 칸을 비교한다. 같은 송장은 한 번만 센다. |
| B3 부재중 택배 | 일반 보관 / 실내 보관 | 비가 오는 상황을 버튼으로 입력한다. 필요한 보관 칸과 색이 다르면 재확인을 띄운다. |
| B4 편의점 배달 | 일반 / 냉장 주문 | 주문 시각을 기록한다. 냉장 주문이 먼저 준비됐는지 비교한다. |
| B5 버스 분실물 | 우산 / 필통 | 접수 번호와 보관 칸을 등록한다. 번호로 찾은 칸이 실제 칸과 같은지 확인한다. |
| B6 충전기 보조 | 대기대 / 전달대 | 정차 신호에 맞춰 손잡이 모형을 옮긴다. 전기 연결 없이 전달 위치만 확인한다. |
| B7 공항 수하물 | 이용자 짐 / 다른 짐 | 선택한 짐표와 색이 맞을 때만 수령 안내를 띄운다. 잘못된 안내 횟수를 센다. |
| B8 마트 픽업 | 일반 / 파손 주의 | 주문별 두 종류의 수량을 대조한다. 모두 확인될 때만 픽업 준비를 표시한다. |
| B9 재활용 | 플라스틱 / 캔 | 색으로 재질을 대신 표시한다. 실제 재질 판별은 별도 과제다. 올바른 칸에 간 비율을 잰다. |
| B10 병원 앞 짐 운반 | 입구 / 안내 데스크 | 목적지와 차량 대기를 표시한다. 팔이 복귀하고 인계를 확인한 뒤 출발 안내를 띄운다. |

### 시험 1 · B2 배송지를 미리 표시하기

아래 블록은 Python 3에서 따로 실행해요. 초록은 101동, 빨강은 102동을 표시해요. 색을 모르면 기다려요. 예상 목적지만 표시하고 도착 횟수를 늘리지 않아요.

~~~python
destinations = {"green": ("왼쪽", "101동"), "red": ("오른쪽", "102동")}
for color in ["green", "red", None]:
    side, label = destinations.get(color, ("대기", "색 확인 필요"))
    print(side, label)
assert None not in destinations
~~~

### 시험 2 · 로봇팔 실험실의 기록 읽기

모터 없이 분류 계획과 예시 판정을 만들어 봐요. 설치한 `RobotArm` 폴더에서 PowerShell을 열고 아래 명령을 실행해요. 배포본은 설치된 RobotArm의 Python 3.12 환경에서 실행해요.

~~~powershell
.\.venv\Scripts\python.exe -X utf8 robotarm_project.pyc --demo
~~~

| 결과 | 화면에 표시할 내용 |
|---|---|
| planned | 예상 분류 위치 |
| wait | 색 확인 대기 |
| camera_match | 실습 기록의 카메라 판정 일치, 사람 확인 대기 |
| review | 누락 또는 불일치, 재확인 |

실물 화면을 보지 않고도 기록의 의미를 연습할 수 있어요. 모의 결과는 실물 성과에서 빼요. 저장 사진 분석 옵션은 OpenCV, NumPy와 실험실의 RobotArm_support 또는 app 폴더가 필요해요. 사진 속 픽셀을 모터 각도로 보내지 않아요.

[장비 없는 분류 연습](examples/delivery.py)으로 색과 목적지, 중복 송장, 도착 확인을 시험할 수 있어요.

실제 파일은 아래 옵션으로 한 번에 하나씩 읽어요. 예시 경로는 우리 팀이 직접 고른 파일명으로 바꿔요. 같은 노트북에서 마지막으로 저장된 파일이 다른 팀 것일 수도 있어요.

~~~powershell
.\.venv\Scripts\python.exe -X utf8 robotarm_project.pyc --image "작업대.png"
.\.venv\Scripts\python.exe -X utf8 robotarm_project.pyc --log ".local\08_8_sort\우리팀기록.jsonl"
~~~

### 시험 3 · 중복 접수 방지와 사람 확인

위 파일과 같은 폴더에 새 파일 **count_demo.py**를 만들어요. 아래는 모의 기록이에요. 카메라와 사람이 모두 확인한 건만 접수 번호별로 한 번 세어요. 한 건이 두 번 들어와도 결과는 1건이에요.

~~~python
from robotarm_project import plan, summarize

labels = {"green": "플라스틱", "red": "캔"}
print(plan("green", labels))
def fake_run(color, state):
    return summarize([
        {"event": "start", "practice": False},
        {"event": "torque_off"},
        {"event": "sort_check", "key": color, "state": state},
        {"event": "done"}
    ], labels)

records = {}
for ticket, color, status, human_ok in [
    ("R1", "green", "match", True), ("R1", "green", "match", True),
    ("R2", "red", "empty", True), ("R3", "red", "match", False)
]:
    result = fake_run(color, status)
    records[ticket] = result["state"] == "camera_match" and human_ok
assert sum(records.values()) == 1
print("모의 확인 완료", sum(records.values()), "건")
~~~

> B9에서 사람이 색을 붙인 큐브 두 종류를 분류할 거야. miniAuto가 정지했다는 확인과 사람의 인계 버튼이 모두 있어야 처리해 줘. 카메라가 판정한 건과 사람이 직접 확인한 건을 화면에서 따로 보여 줘. 모터 없이 먼저 시험해 줘.

### 시험 4 · 팀 웹앱에서 로컬 API 호출하기

**가장 빠른 확인 방법**  설치된 `RobotArm` 폴더에서 PowerShell을 열고 다음 명령을 실행해요. 아래 예시는 기본 설치 환경을 사용해요. 멘토가 CUDA 전용 환경을 준비한 경우에는 환경 이름을 `.venv-cuda`로 바꿔요.

~~~powershell
.\.venv\Scripts\python.exe -X utf8 robotarm_api.pyc
~~~

PowerShell을 열어 둔 채 브라우저에서 [이 컴퓨터의 실습 화면](http://127.0.0.1:8765/)을 열어요. `robotarm_api.html`을 직접 더블클릭하면 서버에 연결되지 않아요. B2에서 초록을 누르면 ‘왼쪽 101동’, B9에서 초록을 누르면 ‘왼쪽 플라스틱’이 나오는지 봐요. 끝낼 때 PowerShell에서 Ctrl+C를 눌러요.

이 서버는 **같은 컴퓨터에서** 팀이 선택한 파일을 분석해요. 카메라를 실시간으로 켜거나 모터를 움직이거나 학습을 시작하는 기능은 없어요. 웹에서 ‘예정’이 떴다고 실제 로봇이 움직인 것으로 처리하지 마세요.

| 요청 | 무엇을 보낼까요? | 어떤 값을 쓸까요? |
|---|---|---|
| `GET /api/v1/health` | 본문 없음 | `ready`는 서버 응답, `motor_control: false`는 모터 제어 기능이 없다는 뜻이에요. |
| `POST /api/v1/plan` | JSON에 `color`와 선택 사항인 `labels` | `planned`이면 `side`와 `label`을 보여 줘요. 색을 모르면 `wait`예요. |
| `POST /api/v1/detect` | 상단 사진 한 장을 `image/png` 또는 `image/jpeg`로 전송 | `color`와 `center_px`를 읽어요. 한 개를 찾지 못하면 `wait`와 `note`를 확인해요. |
| `POST /api/v1/training` | 학생 모델의 `run.json`을 `application/json`으로 전송 | `green`, `red`는 시연 수, `steps_per_branch`는 두 모델 각각의 학습 횟수예요. |
| `POST /api/v1/result` | 한 번의 AI 분류 기록을 `application/x-ndjson`으로 전송 | `camera_match`는 카메라 판정 일치, `review`는 확인 보류예요. `log_key`로 같은 파일을 구별해요. |

**내 웹앱에 붙이기**  예제 화면만 쓸 때는 이 단계를 건너뛰어요. 팀 웹앱이 `http://localhost:5173`에서 실행 중이라면 기존 API 서버를 Ctrl+C로 종료한 뒤 다음 명령으로 다시 시작해요. 주소는 팀 웹앱의 실제 주소와 포트에 맞춰요. 다른 PC의 서버나 ChatGPT 대화창에서는 이 주소로 실습 PC에 접속할 수 없어요.

~~~powershell
.\.venv\Scripts\python.exe -X utf8 robotarm_api.pyc --origin http://localhost:5173
~~~

아래 블록 전체를 `arm-demo.html`로 저장하고 팀 웹앱 서버에서 열어요. B9에서는 플라스틱과 캔으로 표시해요. B2는 `labels`를 `{green:"101동", red:"102동"}`으로 바꿔요. 사진과 결과 API의 기본 이름은 배송용이므로 화면에서는 응답의 `color`를 팀 이름표에 대입해요.

~~~html
<!doctype html>
<html lang="ko">
<meta charset="utf-8">
<title>우리 팀 분류 기록</title>
<button id="check">서버 확인</button>
<button id="green">초록 계획</button>
<button id="red">빨강 계획</button>
<button id="empty">큐브 없음</button>
<p><label>작업대 사진 <input id="detect" type="file" accept="image/png,image/jpeg"></label></p>
<p><label>학습 기록 <input id="training" type="file" accept=".json"></label></p>
<p><label>분류 기록 <input id="result" type="file" accept=".jsonl"></label></p>
<output id="message" aria-live="polite">서버 확인을 누르세요.</output>
<script>
const base = "http://127.0.0.1:8765/api/v1/"
const labels = {green:"플라스틱", red:"캔"}
const el = id => document.getElementById(id)
const runs = new Map()
async function show(name, body, type = "application/json") {
  const out = el("message")
  out.textContent = "확인 중"
  try {
    const options = body === undefined ? {} : {
      method:"POST", headers:{"Content-Type":type}, body
    }
    const res = await fetch(base + name, options)
    const r = await res.json()
    if (!res.ok) throw new Error(r.message)
    const target = labels[r.color] || "확인 필요"
    if (name === "health") out.textContent = "서버 연결됨 · 모터 구동 없음"
    else if (r.state === "wait") out.textContent = r.note || "색 확인 대기"
    else if (name === "training") {
      out.textContent = "초록 " + r.green + "개, 빨강 " + r.red +
        "개, 모델별 " + r.steps_per_branch + "회 학습"
    } else if (name === "result") {
      runs.set(r.log_key, r.state)
      const count = [...runs.values()].filter(s => s === "camera_match").length
      const status = r.state === "camera_match" ? "카메라 일치" : "확인 보류"
      out.textContent = target + " / " + status + " / 카메라 일치 누계 " + count + "건"
    } else {
      const side = r.side === "left" ? "왼쪽" : "오른쪽"
      const xy = r.center_px ? " / 중심 " + r.center_px.join(", ") + " px" : ""
      out.textContent = side + " " + target + " 예정" + xy
    }
  } catch (e) {
    out.textContent = "서버와 파일을 확인해요. " + e.message
  }
}
el("check").onclick = () => show("health")
for (const id of ["green","red","empty"]) {
  const color = id === "empty" ? null : id
  el(id).onclick = () => show("plan", JSON.stringify({color,labels}))
}
for (const name of ["detect","training","result"]) {
  el(name).onchange = () => {
    const file = el(name).files[0]
    if (!file) return
    const types = {detect:file.type, training:"application/json",
                   result:"application/x-ndjson"}
    el(name).value = ""
    return show(name, file, types[name])
  }
}
</script>
</html>
~~~

**어떤 파일을 선택하나요?**

- **사진**은 출발 영역이 보이는 JPG나 PNG 한 장이에요. `center_px`는 원본의 왼쪽 위를 기준으로 오른쪽, 아래쪽 순서로 잰 픽셀이에요. 이 값만으로 집게를 이동할 수 없어요.
- **학습 기록**은 `.local/09_projects/<실습 시각>/models/<학습 시각>/run.json`이에요. 저장된 횟수만 보여 줘요. 진행률과 성공률은 여기서 알 수 없어요.
- **분류 기록**은 `.local/08_8_sort`의 해당 실습 시각에 저장된 `.jsonl` 한 개예요. 실물 도착은 사람이 별도로 확인해요. 원본 기록은 팀 PC에 두고, 질문할 때는 필요한 값만 골라 써요.

**통과 기준**  초록과 빨강의 목적지가 달라야 해요. 큐브 없음은 대기, 판정이 빠진 기록은 확인 보류예요. 같은 파일을 두 번 열어도 이 페이지의 카메라 일치 건수는 늘지 않아요. 페이지를 새로 열면 누계는 초기화돼요. 같은 송장으로 다시 시도한 경우에는 파일이 달라지므로 시험 3처럼 접수 번호와 사람 확인까지 따로 관리해요.

파일은 `FormData`로 감싸지 않고 요청 본문에 그대로 보내요. 한 요청은 16 MiB 이하, 사진은 1,200만 화소 이하예요. 오류가 나면 400은 입력 내용, 403은 웹앱 주소, 404는 경로와 요청 방식, 413은 크기, 415는 파일 형식, 503은 설치 환경을 확인해요.

> AI에게 요청하기 — “B2 송장 화면에 이 가이드의 로컬 API를 붙여 줘. 분류 예정, 카메라 일치, 사람 확인을 구분하고, 송장 번호별 최종 완료는 한 번만 세어 줘. 처음엔 모터 없이 초록, 빨강, 큐브 없음, 중복 기록으로 확인해 줘.”

## 4. miniAuto 기능과 Arduino 예제

### 41쪽 | miniAuto 카메라에 색 인식 프로그램 올리기

Codex에서 **이 컴퓨터**를 선택해요. 차량 전원을 끄고 차체 USB와 카메라와 차체를 잇는 선을 분리한 다음 카메라만 USB-C로 연결해요. 새로 나타난 COM 번호를 확인하고 시리얼 모니터를 닫아요. 아래 [포트]만 실제 번호로 바꿔요.

> miniAuto의 색 인식 프로그램을 찾아서 [포트]의 ESP32-S3 카메라에 올려 줘.

**Codex 실행 지침** 학생이 폴더 이름을 말하지 않아도 아래 순서대로 진행해 줘. 수업 중에는 다운로드, 설치, 업데이트, `01_prepare.cmd` 실행을 하지 마.

1. **설치된 도구 찾기** — 이 컴퓨터에서 `%USERPROFILE%\S3camp`, `C:\S3camp`, `D:\S3camp`, 현재 프로젝트의 `S3camp`와 멘토가 알려 준 위치를 확인해. 캠프용 `camera.cmd`, `ColorDetection\ColorDetection.ino`, `runtime\data\packages\esp32\hardware\esp32\2.0.17\boards.txt`가 함께 있는 폴더를 우선해. 실행 도구 `arduino-cli.exe`는 같은 폴더, `%USERPROFILE%\arduino-cli`, PATH 순으로 확인해.
2. **호환성 확인** — 준비된 캠프 폴더에서 `.\camera.cmd check`로 색 인식 코드가 컴파일되는지 확인해. `[READY]`는 컴파일 성공이야. 캠프 폴더가 없으면 기존 Arduino CLI와 로컬 보드 패키지에서 esp32 2.0.17, OPI PSRAM, Huge APP, ColorDetection 전체 소스를 확인해. 같은 설정으로 추가 설치 없이 컴파일할 수 있을 때만 사용해. 버전이나 경로가 불분명하거나 검사에 실패하면 멈추고 확인한 경로와 첫 오류를 알려 줘. 쓰기 권한 오류가 나면 재설치하지 말고 멘토와 함께 해당 캠프 폴더의 빌드 권한부터 확인해.
3. **카메라만 선택** — `.\camera.cmd ports` 또는 기존 CLI의 `board list`로 새로 연결한 카메라와 요청한 번호를 대조해. ‘18번 포트’는 COM18을 뜻해. 포트가 없거나 어느 장치인지 모르면 학생과 다시 확인해. 차체 Uno나 짝 로봇에는 올리지 마.
4. **전송 결과 확인** — 기존 카메라 프로그램이 색 인식용으로 바뀐다고 안내해. 캠프 폴더에서는 `.\camera.cmd upload COM18`의 COM18을 확인한 번호로 바꾸고 학생이 직접 전송을 승인하게 해. 기존 CLI를 쓸 때도 같은 승인 후 같은 설정으로 전송해. `[UPLOADED]` 또는 CLI 전송 성공을 확인한 뒤에만 완료라고 알려 줘. 실제 색 인식은 차체에 다시 연결한 뒤 따로 확인해.

이 컴퓨터에 접근할 수 없으면 확인한 것처럼 말하지 말고 작업 위치를 안내해. 이 절차는 색 인식 전용이야. 얼굴 감지, 앱 영상, 차체 제어는 별도 프로그램을 사용해.

**캠프 차량과 수업 조건**

캠프 차량에는 집게가 없어요. 물건을 싣고 내릴 사람이 필요해요. 아래 M 번호는 노트북의 예제 번호예요. 예제 하나가 동작해도 여러 기능이 한꺼번에 작동하는지는 따로 확인해야 해요.

### 앱 조종과 코드 실습을 전환하기

| 하고 싶은 일 | 준비할 프로그램 | 확인할 점 |
|---|---|---|
| 휴대폰으로 조종하기 | Uno의 `app_control_v322`와 Wonderbot | 우리 팀 차량의 배터리 표시와 조명 반응을 확인해요. |
| 직접 만든 코드 시험하기 | Uno의 `student_project/student_project.ino` | M 예제 한 개를 복사해 바꾸고, 앱 조종으로 돌아갈 때 앱 코드를 다시 올려요. |
| 빨간 공 찾기 | ESP32-S3의 `ColorDetection`과 Uno의 M09 또는 M10 | M09로 좌우 위치를 확인한 뒤 M10을 시험해요. |
| 얼굴 유무 확인하기 | ESP32-S3의 `FaceDetection`과 Uno의 M21 | 동의한 사람과 함께 켜짐과 꺼짐만 확인해요. |

Wonderbot에서 **Robot → miniAuto → 블루투스 아이콘**을 눌러 차량 라벨과 일치하는 이름을 골라요. 예를 들어 4팀의 모듈을 팀 번호로 설정했다면 `miniAuto04`예요. 기본 이름 `Hiwonder`만 보이면 임의로 연결하지 말고 멘토와 차량을 확인해요. 휴대폰 설정에서 미리 페어링할 필요는 없어요. 움직이기 전에 조명 색을 바꿔 우리 차량만 반응하는지 확인해요.

USB를 연결하기 전에 차량 전원을 끄고 멘토와 블루투스 모듈을 분리해요. SerialMonitor.exe에서 USB 연결 전후의 COM 목록을 비교해요. 필요하면 F5를 눌러요. 번호 확인만 할 때는 ‘연결’을 누르지 않아요. 연결했다면 업로드 전에 ‘연결 해제’를 눌러요.

실물 시험은 멘토와 함께해요. 차체를 고정하고 바퀴를 띄워 먼저 정지를 확인해요. 센서 케이블을 바꾸기 전에는 전원을 끄고 USB를 뽑아요.

**센서를 바꿀 때**  거리와 정지 실습은 초음파만, 빨간 공 실습은 색상 카메라만 연결해요. 영상 전송용 펌웨어와 색을 찾는 `ColorDetection`은 용도가 달라요. 선을 바꿀 때는 차량을 멈추고 배터리를 끈 뒤 USB를 모두 빼고 멘토와 확인해요. M22는 멘토와 정차한 상태에서만 두 센서를 점검하는 별도 예제예요.

**시리얼 모니터에서 읽기**  포트 번호만 찾을 때와 센서 값을 볼 때를 구분해요. M03이나 M09를 올린 다음에는 `SerialMonitor.exe`에서 해당 COM 포트와 115200 baud를 선택하고 ‘연결’을 눌러요. 약 2초 뒤에 RX에서 보드가 보낸 값을 확인해요. TX는 내가 보낸 명령이에요. 기본 줄바꿈은 CRLF로 두고, 필요하면 닫기 전에 Ctrl+S로 기록을 저장해요. 다음 업로드 전에는 연결을 해제해요. 앱 조종 코드의 통신 속도는 9600 baud예요.

**앱 조종으로 돌아가기**  학생 코드를 저장하고 앱 연결을 끊어요. 멘토와 배터리를 끄고 USB를 뺀 뒤 블루투스 모듈의 방향을 확인하고 분리해요. `app_control_v322`의 네 파일을 함께 두고 FastLED와 Servo 라이브러리를 확인해요. Uno를 USB Type-B로 연결해 보드와 포트를 고르고, 멘토 확인 후 앱 코드를 올려요. 업로드 성공을 확인한 뒤 시리얼 모니터를 닫고 전원이 꺼진 상태에서 USB를 뽑아요. 모듈을 원래 방향으로 끼운 후 차량을 켜고 Wonderbot에서 다시 연결해요.

### 예제 고르기

각 C++ 블록은 해당 폴더와 같은 이름의 .ino 파일 한 개예요. 한 번에 하나의 스케치만 열어요. M 번호는 캠프 폴더와 같은 번호예요. 예시가 없는 번호는 건너뛰어요. 서로 다른 파일을 그대로 이어 붙이면 setup과 loop가 겹쳐요.

| 기능 | 할 수 있는 일 | 준비할 것 |
|---|---|---|
| M01 | 버튼과 센서 확인하기 | 본체 |
| M02 | 불빛과 소리로 알리기 | 본체 |
| M03 | 앞 물체까지 거리 재기 | 초음파 |
| M04 | 조금 앞으로 가기 | 본체 |
| M05 | 옆으로 가거나 제자리에서 돌기 | 본체 |
| M06 | 상자 앞에서 멈추기 | 초음파 |
| M07 | 바닥의 선 읽기 | 바닥 센서 |
| M08 | 검은 선 따라가기 | 바닥 센서 |
| M12 | 선 위의 상자 앞에서 멈추기 | 바닥 센서와 초음파 |
| M13 | 첫 번째 정지선에서 멈추기 | 바닥 센서 |
| M14 | 몇 번째 정류장인지 세기 | 바닥 센서 |
| M15 | 도착하면 불빛과 소리 내기 | 바닥 센서 |
| M09 | 빨간 물체의 위치 읽기 | 색상 카메라 |
| M10 | 빨간 공 쪽으로 돌기 | 색상 카메라 |
| M20 | 빨간 공 따라가기 | 색상 카메라 |
| M19 | 색깔 신호등에 반응하기 | 색상 카메라 |
| M21 | 얼굴이 보이면 불 켜기 | 얼굴 감지 카메라 |
| M22 | 카메라와 초음파 함께 점검하기 | 색상 카메라 + 초음파, 정차 전용 |

### 노트북에서 확인할 것

- 대상은 **Arduino Uno**예요. M02·M15·M21은 Adafruit NeoPixel도 필요해요. 현재 캠프 M 예제 중 시리얼 출력을 쓰는 코드는 115200 baud예요. 예제의 Serial.begin 값을 확인해요.
- 코드에서 A3는 본체 KEY1 버튼을 읽는 아날로그 핀이에요. A3라고 적힌 버튼을 찾을 필요는 없어요. 거리 계산에서 30cm는 300mm예요.
- M07에서 흰 종이와 검은 선의 값이 같으면 차를 땅에 놓고 센서 높이와 재질을 확인해요. 멘토와 함께 감도를 조금씩 조절하고 같은 위치에서 두 값을 다시 비교해요. 공중에서 본 값만으로 선이라고 판단하지 않아요.
- ESP32-S3에는 색상 실습용 ColorDetection 또는 얼굴 감지용 FaceDetection 폴더를 보조 파일과 함께 따로 준비해요. USB-C로 연결하는 카메라와 USB Type-B로 연결하는 Uno는 서로 다른 보드예요. M21은 얼굴이 보이는지만 확인해요. QR 판독을 miniAuto의 기본 기능으로 가정하지 않아요.
- `app_control_v322`에 `app_control_v322.ino`, `RangeDisplay.h`, `Ultrasound.cpp`, `Ultrasound.h`가 있어야 해요. 카메라 펌웨어는 `ESP32-S3` 폴더를 멘토와 확인해요.
- 예제 원본은 유지하고 수정은 student_project/student_project.ino에서 해요. 멈춤 조건을 유지하고, 전송 전에는 파일과 포트를 멘토와 확인해요. 새 조합은 개별 예제와 별도로 시험해요.

### 첫 변경 예시 · M06

1. M03으로 차를 세운 채 상자를 20cm → 40cm → 20cm로 옮겨 거리값이 따라오는지 확인해요.
2. 멘토와 M06의 기본값 `stopMM = 300`으로 먼저 시험해요. 차가 멈춘 뒤 차체 앞쪽과 상자 사이의 거리를 재요.
3. 다음 요청으로 학생용 사본만 바꾸고, 멘토와 함께 같은 출발선에서 다시 측정해요. 350mm는 판단 기준이에요. 실제 정지 거리가 정확히 5cm 늘어나는지는 두 기록으로 확인해요.

> M06_Stop을 읽고 기존 작업을 보존하면서 학생용 사본에서 stopMM만 300에서 350으로 바꿔 줘. 거리 읽기 실패, KEY1 재입력, 1.5초 제한은 유지해 줘. 바뀐 줄과 Uno 컴파일 결과를 보여 주고 업로드는 기다려 줘.

### M01 · 버튼과 센서 확인하기

차를 움직이기 전에 본체 버튼을 눌러 보세요. 버튼 값이 바뀌는지, 연결한 센서가 응답하는지 확인할 수 있어요.

원본 경로  `examples/M01_Check/M01_Check.ino`

~~~cpp
#include <Wire.h>
void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  Serial.print("A3=");
  Serial.print(analogRead(A3));
  Serial.print("   I2C:");
  const byte ids[] = {0x77, 0x78, 0x52, 0x53};
  for (byte id : ids) {
    Wire.beginTransmission(id);
    if (Wire.endTransmission() == 0) {
      Serial.print(" 0x");
      Serial.print(id, HEX);
    }
  }
  Serial.println();
  delay(250);
}
~~~

### M02 · 불빛과 소리로 알리기

본체의 KEY1 버튼을 누르면 초록불이 켜지고 짧은 소리가 나요. 버튼에서 손을 떼면 불이 꺼져요.

원본 경로  `examples/M02_Signal/M02_Signal.ino`

~~~cpp
#include <Adafruit_NeoPixel.h>
Adafruit_NeoPixel led(1, 2, NEO_GRB + NEO_KHZ800);
bool previous = false;
void setup() {
  led.begin();
  led.clear();
  led.show();
}
void loop() {
  bool pressed = analogRead(A3) < 50;
  if (pressed && !previous) {
    tone(3, 880, 120);
    led.setPixelColor(0, led.Color(0, 36, 0));
    led.show();
  }
  if (!pressed && previous) {
    led.clear();
    led.show();
  }
  previous = pressed;
  delay(40);
}
~~~

### M03 · 앞 물체까지 거리 재기

초음파가 물체에 부딪혀 돌아오는 시간으로 거리를 재요. 차를 세우고 상자를 20cm → 40cm → 20cm로 옮겨요. 숫자가 커졌다가 작아지나요? 값이 따라오지 않으면 출발하지 말고 선생님께 알려요.

원본 경로  `examples/M03_Range/M03_Range.ino`

~~~cpp
#include <Wire.h>
int distanceMM() {
  Wire.beginTransmission(0x77);
  Wire.write((byte)0);
  if (Wire.endTransmission() != 0) return -1;
  if (Wire.requestFrom(0x77, 2) != 2) return -1;
  uint16_t mm = Wire.read();
  mm |= uint16_t(Wire.read()) << 8;
  return (mm > 0 && mm <= 3000) ? int(mm) : -1;
}
void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  int d = distanceMM();
  Serial.print(d);
  if (d < 0) Serial.println("  CHECK");
  else if (d <= 300) Serial.println(" mm  NEAR");
  else Serial.println(" mm  FAR");
  delay(100);
}
~~~

### M04 · 조금 앞으로 가기

버튼을 눌렀다 놓으면 잠깐 앞으로 간 뒤 멈춰요. 같은 시간 동안 움직여도 바닥이나 배터리 상태에 따라 이동 거리가 달라져요.

원본 경로  `examples/M04_FirstDrive/M04_FirstDrive.ino`

~~~cpp
const byte pwm[] = {10, 9, 6, 11}, dir[] = {12, 8, 7, 13};
void drive(int a, int b, int c, int d) {
  int power[] = {a, b, c, d};
  for (byte i = 0; i < 4; i++) {
    pinMode(dir[i], OUTPUT);
    digitalWrite(dir[i], (i == 0 || i == 3) ^ (power[i] < 0));
    analogWrite(pwm[i], min(110, abs(power[i])));
  }
}
void halt() { drive(0, 0, 0, 0); }
void waitKey() {
  while (analogRead(A3) < 50) delay(10);
  while (analogRead(A3) >= 50) delay(10);
  delay(30);
  while (analogRead(A3) < 50) delay(10);
  delay(300);
}
void setup() { halt(); }
void loop() {
  waitKey();
  const int p = 80;
  drive(p, p, p, p);
  delay(300);
  halt();
}
~~~

### M05 · 옆으로 가거나 제자리에서 돌기

바퀴에 달린 작은 롤러 덕분에 차 앞쪽이 향한 방향을 유지하며 옆으로 갈 수 있어요. 제자리에서 방향만 바꿀 수도 있어요.

원본 경로  `examples/M05_SideTurn/M05_SideTurn.ino`

~~~cpp
const byte pwm[] = {10, 9, 6, 11}, dir[] = {12, 8, 7, 13};
void drive(int a, int b, int c, int d) {
  int power[] = {a, b, c, d};
  for (byte i = 0; i < 4; i++) {
    pinMode(dir[i], OUTPUT);
    digitalWrite(dir[i], (i == 0 || i == 3) ^ (power[i] < 0));
    analogWrite(pwm[i], min(110, abs(power[i])));
  }
}
void halt() { drive(0, 0, 0, 0); }
void waitKey() {
  while (analogRead(A3) < 50) delay(10);
  while (analogRead(A3) >= 50) delay(10);
  delay(30);
  while (analogRead(A3) < 50) delay(10);
  delay(300);
}
void setup() { halt(); }
void loop() {
  waitKey();
  const int p = 85;
  const char mode = 'L';
  if (mode == 'L') drive(p, -p, p, -p);
  if (mode == 'R') drive(-p, p, -p, p);
  if (mode == 'T') drive(p, -p, -p, p);
  delay(250);
  halt();
}
~~~

### M06 · 상자 앞에서 멈추기

M03에서 거리가 잘 바뀔 때만 출발해요. 차는 상자가 30cm 안에 들어오거나 거리를 읽지 못하면 멈춰요. 주행 시간이 끝나도 멈춰요.

원본 경로  `examples/M06_Stop/M06_Stop.ino`

~~~cpp
#include <Wire.h>
const byte pwm[] = {10, 9, 6, 11}, dir[] = {12, 8, 7, 13};
void drive(int a, int b, int c, int d) {
  int power[] = {a, b, c, d};
  for (byte i = 0; i < 4; i++) {
    pinMode(dir[i], OUTPUT);
    digitalWrite(dir[i], (i == 0 || i == 3) ^ (power[i] < 0));
    analogWrite(pwm[i], min(110, abs(power[i])));
  }
}
void halt() { drive(0, 0, 0, 0); }
void waitKey() {
  while (analogRead(A3) < 50) delay(10);
  while (analogRead(A3) >= 50) delay(10);
  delay(30);
  while (analogRead(A3) < 50) delay(10);
  delay(300);
}
int distanceMM() {
  Wire.beginTransmission(0x77);
  Wire.write((byte)0);
  if (Wire.endTransmission() != 0) return -1;
  if (Wire.requestFrom(0x77, 2) != 2) return -1;
  uint16_t mm = Wire.read();
  mm |= uint16_t(Wire.read()) << 8;
  return (mm > 0 && mm <= 3000) ? int(mm) : -1;
}
void setup() {
  halt();
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  waitKey();
  const int stopMM = 300;
  unsigned long start = millis();
  while (millis() - start < 1500) {
    int d = distanceMM();
    if (d < 0 || d <= stopMM || analogRead(A3) < 50) break;
    drive(80, 80, 80, 80);
    delay(40);
  }
  halt();
}
~~~

### M07 · 바닥의 선 읽기

차를 세우고 흰 바닥, 가운데 검은 선, 넓은 검정 띠 위에 차례로 놓아 보세요. 센서 네 개 중 어느 곳의 값이 달라지는지 찾아요.

원본 경로  `examples/M07_LineRead/M07_LineRead.ino`

~~~cpp
#include <Wire.h>
int lineBits() {
  Wire.beginTransmission(0x78);
  Wire.write(1);
  if (Wire.endTransmission() != 0) return -1;
  if (Wire.requestFrom(0x78, 1) != 1) return -1;
  return Wire.read() & 15;
}
void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  int v = lineBits();
  if (v < 0) Serial.println("CHECK");
  else {
    for (int i = 3; i >= 0; --i) Serial.print(bitRead(v, i));
    Serial.print("   ");
    switch ((v >> 1) & 3) {
      case 3: Serial.println("GO"); break;
      case 1: Serial.println("LEFT"); break;
      case 2: Serial.println("RIGHT"); break;
      default: Serial.println("STOP");
    }
  }
  delay(150);
}
~~~

### M08 · 검은 선 따라가기

검은 선이 가운데에서 벗어나면 양쪽 바퀴의 속도를 조절해 방향을 고쳐요. 가운데 센서 둘 다 선을 놓치면 멈춰요.

원본 경로  `examples/M08_LineDrive/M08_LineDrive.ino`

~~~cpp
#include <Wire.h>
const byte pwm[] = {10, 9, 6, 11}, dir[] = {12, 8, 7, 13};
void drive(int a, int b, int c, int d) {
  int power[] = {a, b, c, d};
  for (byte i = 0; i < 4; i++) {
    pinMode(dir[i], OUTPUT);
    digitalWrite(dir[i], (i == 0 || i == 3) ^ (power[i] < 0));
    analogWrite(pwm[i], min(110, abs(power[i])));
  }
}
void halt() { drive(0, 0, 0, 0); }
void waitKey() {
  while (analogRead(A3) < 50) delay(10);
  while (analogRead(A3) >= 50) delay(10);
  delay(30);
  while (analogRead(A3) < 50) delay(10);
  delay(300);
}
int lineBits() {
  Wire.beginTransmission(0x78);
  Wire.write(1);
  if (Wire.endTransmission() != 0) return -1;
  if (Wire.requestFrom(0x78, 1) != 1) return -1;
  return Wire.read() & 15;
}
void setup() {
  halt();
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  waitKey();
  unsigned long start = millis();
  while (millis() - start < 1800) {
    int v = lineBits();
    if (v < 0 || analogRead(A3) < 50) break;
    int mid = (v >> 1) & 3;
    if (mid == 0) break;
    if (mid == 3) drive(80, 80, 80, 80);
    if (mid == 1) drive(95, 55, 55, 95);
    if (mid == 2) drive(55, 95, 95, 55);
    delay(20);
  }
  halt();
}
~~~

### M09 · 빨간 물체의 위치 읽기

차가 멈춘 상태에서 빨간 공을 단색 배경 앞에서 좌우로 옮겨요. 시리얼 모니터에서 `LOW X`는 95 미만, `CENTER`는 95~145, `HIGH X`는 145 초과예요. 실제 어느 쪽에서 값이 커지는지 먼저 확인해요. `NO TARGET`은 물체를 못 찾은 상태, `I2C ERROR`는 센서 통신 오류예요.

원본 경로  `examples/M09_RedRead/M09_RedRead.ino`

~~~cpp
#include <Wire.h>
const byte CAM = 0x52;
int redX() {
  Wire.beginTransmission(CAM);
  Wire.write((byte)0);
  if (Wire.endTransmission() != 0) return -2;
  delay(3);
  if (Wire.requestFrom(int(CAM), 4) != 4) return -2;
  int x = Wire.read(), y = Wire.read();
  int w = Wire.read(), h = Wire.read();
  if (w < 8 || h < 8 || x >= 240 || y >= 240) return -1;
  return x;
}
void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  int x = redX();
  Serial.print(x);
  if (x == -2) Serial.println("  I2C ERROR");
  else if (x < 0) Serial.println("  NO TARGET");
  else if (x < 95) Serial.println("  LOW X");
  else if (x > 145) Serial.println("  HIGH X");
  else Serial.println("  CENTER");
  delay(120);
}
~~~

### M10 · 빨간 공 쪽으로 돌기

M09로 위치가 바뀌는지 확인한 뒤 KEY1을 눌렀다 떼면 빨간 공 쪽으로 짧게 회전해요. 가운데에 들어오거나 공이 사라지거나 센서 오류가 나면 멈춰요. KEY1을 다시 눌러도 멈춰요. 한 번의 시험은 약 1.2초까지예요. 공이 다시 보여도 저절로 출발하지 않아요. 다시 시험하려면 KEY1을 새로 눌렀다 떼세요.

원본 경로  `examples/M10_RedTurn/M10_RedTurn.ino`

~~~cpp
#include <Wire.h>
const byte CAM = 0x52;
const int signLeft = 1;
const byte pwm[] = {10, 9, 6, 11}, dir[] = {12, 8, 7, 13};
void drive(int a, int b, int c, int d) {
  int power[] = {a, b, c, d};
  for (byte i = 0; i < 4; i++) {
    pinMode(dir[i], OUTPUT);
    digitalWrite(dir[i], (i == 0 || i == 3) ^ (power[i] < 0));
    analogWrite(pwm[i], min(110, abs(power[i])));
  }
}
void halt() { drive(0, 0, 0, 0); }
void waitKey() {
  while (analogRead(A3) < 50) delay(10);
  while (analogRead(A3) >= 50) delay(10);
  delay(30);
  while (analogRead(A3) < 50) delay(10);
  delay(300);
}
int redX() {
  Wire.beginTransmission(CAM);
  Wire.write((byte)0);
  if (Wire.endTransmission() != 0) return -2;
  delay(3);
  if (Wire.requestFrom(int(CAM), 4) != 4) return -2;
  int x = Wire.read(), y = Wire.read();
  int w = Wire.read(), h = Wire.read();
  if (w < 8 || h < 8 || x >= 240 || y >= 240) return -1;
  return x;
}
void setup() {
  halt();
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  waitKey();
  unsigned long start = millis();
  while (millis() - start < 1200) {
    int x = redX();
    if (x < 0 || analogRead(A3) < 50) break;
    if (x >= 95 && x <= 145) break;
    int p = (x < 95 ? 80 : -80) * signLeft;
    drive(p, -p, -p, p);
    delay(60);
    halt();
    delay(80);
  }
  halt();
}
~~~

### M12 · 선 위의 상자 앞에서 멈추기

M08처럼 선을 따라가면서 M06처럼 앞도 살펴요. 선 위에 놓인 상자에 가까워지면 멈춰요. 상자를 치워도 저절로 다시 출발하지 않아요.

원본 경로  `examples/M12_Delivery/M12_Delivery.ino`

~~~cpp
#include <Wire.h>
const byte pwm[] = {10, 9, 6, 11}, dir[] = {12, 8, 7, 13};
void drive(int a, int b, int c, int d) {
  int power[] = {a, b, c, d};
  for (byte i = 0; i < 4; i++) {
    pinMode(dir[i], OUTPUT);
    digitalWrite(dir[i], (i == 0 || i == 3) ^ (power[i] < 0));
    analogWrite(pwm[i], min(110, abs(power[i])));
  }
}
void halt() { drive(0, 0, 0, 0); }
void waitKey() {
  while (analogRead(A3) < 50) delay(10);
  while (analogRead(A3) >= 50) delay(10);
  delay(30);
  while (analogRead(A3) < 50) delay(10);
  delay(300);
}
int distanceMM() {
  Wire.beginTransmission(0x77);
  Wire.write((byte)0);
  if (Wire.endTransmission() != 0) return -1;
  if (Wire.requestFrom(0x77, 2) != 2) return -1;
  uint16_t mm = Wire.read();
  mm |= uint16_t(Wire.read()) << 8;
  return (mm > 0 && mm <= 3000) ? int(mm) : -1;
}
int lineBits() {
  Wire.beginTransmission(0x78);
  Wire.write(1);
  if (Wire.endTransmission() != 0) return -1;
  if (Wire.requestFrom(0x78, 1) != 1) return -1;
  return Wire.read() & 15;
}
void setup() {
  halt();
  Wire.begin();
  Wire.setWireTimeout(25000, true);
}
void loop() {
  waitKey();
  unsigned long start = millis();
  while (millis() - start < 2000) {
    int d = distanceMM();
    if (d < 0 || d <= 300) break;
    int v = lineBits();
    if (v < 0 || analogRead(A3) < 50) break;
    int mid = (v >> 1) & 3;
    if (mid == 0) break;
    if (mid == 3) drive(80, 80, 80, 80);
    if (mid == 1) drive(95, 55, 55, 95);
    if (mid == 2) drive(55, 95, 95, 55);
    delay(40);
  }
  halt();
}
~~~

### M13 · 첫 번째 정지선에서 멈추기

일반 선에서 시작해 센서 네 개가 넓은 검정 띠를 연속으로 읽으면 첫 번째 정지선에서 멈춰요. 시리얼 모니터에서 `ARRIVED`는 도착, `LOST`는 선 이탈이에요. 학생용 M13에는 LED 표시가 없어요.

원본 경로  `examples/M13_StopLine/M13_StopLine.ino`

~~~cpp
#include <Wire.h>
const byte goal = 1;
const byte pwm[] = {10,9,6,11}, dirPin[] = {12,8,7,13};
void drive(int a, int b, int c, int d) {
  int power[] = {a,b,c,d};
  for (int i=0; i<4; i++) {
    pinMode(dirPin[i], OUTPUT);
    digitalWrite(dirPin[i], (i==0 || i==3) ^ (power[i]<0));
    analogWrite(pwm[i], min(100, abs(power[i])));
  }
}
void halt() { drive(0,0,0,0); }
bool keyDown() { return analogRead(A3)<50; }
void waitKey() {
  while (keyDown()) delay(10);
  while (!keyDown()) delay(10);
  delay(30);
  while (keyDown()) delay(10);
  delay(250);
}
void bus() {
  Wire.begin();
  Wire.setWireTimeout(25000,true);
  Serial.begin(115200);
}
int lineBits() {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(0x78);
  Wire.write(1);
  if (Wire.endTransmission() || Wire.getWireTimeoutFlag()) return -1;
  if (Wire.requestFrom(0x78,1)!=1 || Wire.getWireTimeoutFlag()) return -1;
  return Wire.read() & 15;
}
void setup() {
  halt();
  bus();
  Serial.println(F("READY"));
}
void loop() {
  waitKey();
  byte seen=0, bar=0, road=0;
  bool armed=false;
  unsigned long start=millis();
  while (millis()-start < 3000UL) {
    int v=lineBits();
    int m=(v>>1)&3;
    if (keyDown()) { halt(); Serial.println(F("STOP")); return; }
    if (v<0 || !m) {
      halt();
      Serial.println(v<0 ? F("I2C ERROR") : F("LOST"));
      return;
    }
    if (v==15) {
      road=0;
      if (++bar>12) { halt(); Serial.println(F("WIDE")); return; }
      if (armed && bar>=2) {
        armed=false;
        Serial.println(++seen);
        if (seen==goal) {
          halt();
          Serial.println(F("ARRIVED"));
          return;
        }
      }
    } else {
      bar=0;
      if (!armed && ++road>=3) armed=true;
    }
    if (m==3) drive(75,75,75,75);
    if (m==1) drive(95,55,55,95);
    if (m==2) drive(55,95,95,55);
    delay(20);
  }
  halt();
  Serial.println(F("TIMEOUT"));
}
~~~

### M14 · 몇 번째 정류장인지 세기

첫 번째 가로선을 지나 두 번째에서 멈춰요. 두 띠 사이에는 일반 선이 있어야 해요. 시리얼 모니터에 `1`, `2`, `ARRIVED`가 차례로 나오는지 확인해요. 학생용 M14에는 LED 표시가 없어요.

원본 경로  `examples/M14_Station/M14_Station.ino`

~~~cpp
#include <Wire.h>
const byte goal = 2;
const byte pwm[] = {10,9,6,11}, dirPin[] = {12,8,7,13};
void drive(int a, int b, int c, int d) {
  int power[] = {a,b,c,d};
  for (int i=0; i<4; i++) {
    pinMode(dirPin[i], OUTPUT);
    digitalWrite(dirPin[i], (i==0 || i==3) ^ (power[i]<0));
    analogWrite(pwm[i], min(100, abs(power[i])));
  }
}
void halt() { drive(0,0,0,0); }
bool keyDown() { return analogRead(A3)<50; }
void waitKey() {
  while (keyDown()) delay(10);
  while (!keyDown()) delay(10);
  delay(30);
  while (keyDown()) delay(10);
  delay(250);
}
void bus() {
  Wire.begin();
  Wire.setWireTimeout(25000,true);
  Serial.begin(115200);
}
int lineBits() {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(0x78);
  Wire.write(1);
  if (Wire.endTransmission() || Wire.getWireTimeoutFlag()) return -1;
  if (Wire.requestFrom(0x78,1)!=1 || Wire.getWireTimeoutFlag()) return -1;
  return Wire.read() & 15;
}
void setup() {
  halt();
  bus();
  Serial.println(F("READY"));
}
void loop() {
  waitKey();
  byte seen=0, bar=0, road=0;
  bool armed=false;
  unsigned long start=millis();
  while (millis()-start < 3000UL) {
    int v=lineBits();
    int m=(v>>1)&3;
    if (keyDown()) { halt(); Serial.println(F("STOP")); return; }
    if (v<0 || !m) {
      halt();
      Serial.println(v<0 ? F("I2C ERROR") : F("LOST"));
      return;
    }
    if (v==15) {
      road=0;
      if (++bar>12) { halt(); Serial.println(F("WIDE")); return; }
      if (armed && bar>=2) {
        armed=false;
        Serial.println(++seen);
        if (seen==goal) {
          halt();
          Serial.println(F("ARRIVED"));
          return;
        }
      }
    } else {
      bar=0;
      if (!armed && ++road>=3) armed=true;
    }
    if (m==3) drive(75,75,75,75);
    if (m==1) drive(95,55,55,95);
    if (m==2) drive(55,95,95,55);
    delay(20);
  }
  halt();
  Serial.println(F("TIMEOUT"));
}
~~~

### M15 · 도착하면 불빛과 소리 내기

첫 번째 정지선에 도착하면 초록불이 켜지고 소리가 한 번 나요. 선을 놓치면 멈추고 시리얼 모니터에 `LOST`가 표시돼요. 학생용 M15에는 선 이탈을 알리는 빨간불이 없어요.

원본 경로  `examples/M15_Arrival/M15_Arrival.ino`

~~~cpp
#include <Wire.h>
#include <Adafruit_NeoPixel.h>
Adafruit_NeoPixel led(1,2,NEO_GRB + NEO_KHZ800);
void green(bool on) {
  led.setPixelColor(0,led.Color(0,on ? 36 : 0,0));
  led.show();
}
const byte goal = 1;
const byte pwm[] = {10,9,6,11}, dirPin[] = {12,8,7,13};
void drive(int a, int b, int c, int d) {
  int power[] = {a,b,c,d};
  for (int i=0; i<4; i++) {
    pinMode(dirPin[i], OUTPUT);
    digitalWrite(dirPin[i], (i==0 || i==3) ^ (power[i]<0));
    analogWrite(pwm[i], min(100, abs(power[i])));
  }
}
void halt() { drive(0,0,0,0); }
bool keyDown() { return analogRead(A3)<50; }
void waitKey() {
  while (keyDown()) delay(10);
  while (!keyDown()) delay(10);
  delay(30);
  while (keyDown()) delay(10);
  delay(250);
}
void bus() {
  Wire.begin();
  Wire.setWireTimeout(25000,true);
  Serial.begin(115200);
}
int lineBits() {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(0x78);
  Wire.write(1);
  if (Wire.endTransmission() || Wire.getWireTimeoutFlag()) return -1;
  if (Wire.requestFrom(0x78,1)!=1 || Wire.getWireTimeoutFlag()) return -1;
  return Wire.read() & 15;
}
void setup() {
  halt();
  bus();
  led.begin(); green(false);
  Serial.println(F("READY"));
}
void loop() {
  waitKey();
  green(false);
  byte seen=0, bar=0, road=0;
  bool armed=false;
  unsigned long start=millis();
  while (millis()-start < 3000UL) {
    int v=lineBits();
    int m=(v>>1)&3;
    if (keyDown()) { halt(); Serial.println(F("STOP")); return; }
    if (v<0 || !m) {
      halt();
      Serial.println(v<0 ? F("I2C ERROR") : F("LOST"));
      return;
    }
    if (v==15) {
      road=0;
      if (++bar>12) { halt(); Serial.println(F("WIDE")); return; }
      if (armed && bar>=2) {
        armed=false;
        Serial.println(++seen);
        if (seen==goal) {
          halt();
          Serial.println(F("ARRIVED"));
          green(true); tone(3,880,120);
          return;
        }
      }
    } else {
      bar=0;
      if (!armed && ++road>=3) armed=true;
    }
    if (m==3) drive(75,75,75,75);
    if (m==1) drive(95,55,55,95);
    if (m==2) drive(55,95,95,55);
    delay(20);
  }
  halt();
  Serial.println(F("TIMEOUT"));
}
~~~

### M19 · 색깔 신호등에 반응하기

초록 카드만 연속으로 보이면 짧게 출발해요. 빨강이 보이거나 초록이 사라지면 멈춰요. 두 색이 함께 보이면 빨강이 우선이에요.

원본 경로  `examples/M19_Light/M19_Light.ino`

~~~cpp
#include <Wire.h>
const byte pwm[] = {10,9,6,11}, dirPin[] = {12,8,7,13};
void drive(int a, int b, int c, int d) {
  int power[] = {a,b,c,d};
  for (int i=0; i<4; i++) {
    pinMode(dirPin[i], OUTPUT);
    digitalWrite(dirPin[i], (i==0 || i==3) ^ (power[i]<0));
    analogWrite(pwm[i], min(100, abs(power[i])));
  }
}
void halt() { drive(0,0,0,0); }
bool keyDown() { return analogRead(A3)<50; }
void waitKey() {
  while (keyDown()) delay(10);
  while (!keyDown()) delay(10);
  delay(30);
  while (keyDown()) delay(10);
  delay(250);
}
void bus() {
  Wire.begin();
  Wire.setWireTimeout(25000,true);
  Serial.begin(115200);
}
bool readBox(byte reg, byte *b) {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(0x52);
  Wire.write(reg);
  if (Wire.endTransmission() || Wire.getWireTimeoutFlag()) return false;
  delay(3);
  if (Wire.requestFrom(0x52,4)!=4 || Wire.getWireTimeoutFlag()) return false;
  for (byte i=0;i<4;i++) b[i]=Wire.read();
  return true;
}
bool visible(byte *b) {
  return b[0]<240 && b[1]<240 && b[2]>=8 && b[3]>=8;
}
void setup() { halt(); bus(); }
void loop() {
  waitKey();
  unsigned long start=millis();
  byte ok=0;
  while (millis()-start<1200) {
    byte r[4],g[4];
    if (!readBox(0,r) || !readBox(1,g)) {
      halt(); Serial.println(F("I2C ERROR")); return;
    }
    if (keyDown() || visible(r) || !visible(g)) {
      halt();
      Serial.println(keyDown() ? "STOP" : visible(r) ? "RED" : "NO GREEN");
      return;
    }
    if (++ok>=2) { drive(70,70,70,70); Serial.println(F("GO")); }
    delay(40);
  }
  halt(); Serial.println(F("TIMEOUT"));
}
~~~

### M20 · 빨간 공 따라가기

기본 예제는 공이 옆에 있으면 돌고 가운데에 있으면 잠깐 전진해요. 화면에서 공의 폭이 60픽셀 이상이거나 공이 사라지면 멈춰요. 크기로 거리를 짐작해요.

원본 경로  `examples/M20_Follow/M20_Follow.ino`

~~~cpp
#include <Wire.h>
const byte pwm[] = {10,9,6,11}, dirPin[] = {12,8,7,13};
void drive(int a, int b, int c, int d) {
  int power[] = {a,b,c,d};
  for (int i=0; i<4; i++) {
    pinMode(dirPin[i], OUTPUT);
    digitalWrite(dirPin[i], (i==0 || i==3) ^ (power[i]<0));
    analogWrite(pwm[i], min(100, abs(power[i])));
  }
}
void halt() { drive(0,0,0,0); }
bool keyDown() { return analogRead(A3)<50; }
void waitKey() {
  while (keyDown()) delay(10);
  while (!keyDown()) delay(10);
  delay(30);
  while (keyDown()) delay(10);
  delay(250);
}
void bus() {
  Wire.begin();
  Wire.setWireTimeout(25000,true);
  Serial.begin(115200);
}
bool readBox(byte reg, byte *b) {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(0x52);
  Wire.write(reg);
  if (Wire.endTransmission() || Wire.getWireTimeoutFlag()) return false;
  delay(3);
  if (Wire.requestFrom(0x52,4)!=4 || Wire.getWireTimeoutFlag()) return false;
  for (byte i=0;i<4;i++) b[i]=Wire.read();
  return true;
}
bool visible(byte *b) {
  return b[0]<240 && b[1]<240 && b[2]>=8 && b[3]>=8;
}
void setup() { halt(); bus(); }
const int signLeft=1, nearWidth=60;
void loop() {
  waitKey();
  unsigned long start=millis();
  while (millis()-start<1500) {
    byte red[4];
    if (!readBox(0,red)) { Serial.println(F("I2C ERROR")); return; }
    if (keyDown() || !visible(red)) { Serial.println(F("STOP")); return; }
    int x=red[0];
    Serial.print(x); Serial.print(' '); Serial.println(red[2]);
    if (red[2]>=nearWidth) { Serial.println(F("NEAR")); return; }
    if (x>=95 && x<=145) drive(70,70,70,70);
    else {
      int p=(x<95 ? 80 : -80)*signLeft;
      drive(p,-p,-p,p);
    }
    delay(60);
    halt();
    delay(80);
  }
  Serial.println(F("TIMEOUT"));
}
~~~

### M21 · 얼굴이 보이면 불 켜기

동의한 사람의 얼굴 정면에 카메라를 맞춰요. 얼굴이 보이면 초록불이 켜지고, 벗어나면 꺼져요. 불이 안 켜지면 렌즈 높이와 각도를 바꿔 봐요. 누구인지는 구별하지 않아요.

원본 경로  `examples/M21_Face/M21_Face.ino`

~~~cpp
#include <Wire.h>
#include <Adafruit_NeoPixel.h>
Adafruit_NeoPixel led(1,2,NEO_GRB + NEO_KHZ800);
void green(bool on) {
  led.setPixelColor(0,led.Color(0,on ? 36 : 0,0));
  led.show();
}
void bus() {
  Wire.begin();
  Wire.setWireTimeout(25000,true);
  Serial.begin(115200);
}
bool readBox(byte reg, byte *b) {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(0x52);
  Wire.write(reg);
  if (Wire.endTransmission() || Wire.getWireTimeoutFlag()) return false;
  delay(3);
  if (Wire.requestFrom(0x52,4)!=4 || Wire.getWireTimeoutFlag()) return false;
  for (byte i=0;i<4;i++) b[i]=Wire.read();
  return true;
}
void setup() {
  const byte pins[]={10,9,6,11};
  for (byte pin:pins) { pinMode(pin,OUTPUT); digitalWrite(pin,LOW); }
  led.begin(); green(false); bus();
}
void loop() {
  byte face[4];
  if (!readBox(1,face)) {
    green(false);
    Serial.println(F("I2C ERROR"));
  } else {
    bool found=face[0]!=0 || face[1]!=0;
    green(found);
    Serial.println(found ? F("FACE") : F("NONE"));
  }
  delay(150);
}
~~~

### M22 · 카메라와 초음파 함께 점검하기

M22는 색상 감지용 카메라와 초음파 센서를 함께 써요. 차를 세우고 빨간 물체의 위치와 상자까지의 거리를 따로 읽어 봐요. 번갈아 읽을 때도 두 값이 잘 나오나요?

원본 경로  `examples/M22_DualCheck/M22_DualCheck.ino`

**멘토와 정차 상태에서만 점검해요.** 시리얼 모니터에서 대문자 한 글자를 입력하고 Enter를 눌러요. U는 거리, C는 색, B는 두 센서를 차례로 읽기, S는 점검 중지예요. 100회 측정하면 `DONE`과 오류 횟수가 나오고 대기 상태로 돌아가요.

~~~cpp
#include <Wire.h>
const byte SONAR = 0x77;
const byte CAMERA = 0x52;
char mode = 'S';
unsigned long samples = 0, sonarErrors = 0, cameraErrors = 0;
unsigned long lastSample = 0;
byte readZero(byte addr, byte *data, byte count) {
  Wire.clearWireTimeoutFlag();
  Wire.beginTransmission(addr);
  Wire.write((byte)0);
  byte rc = Wire.endTransmission();
  if (Wire.getWireTimeoutFlag()) return 6;
  if (rc) return rc;
  if (addr == CAMERA) delay(3);
  byte got = Wire.requestFrom(addr, count);
  if (Wire.getWireTimeoutFlag()) return 6;
  if (got != count) return 7;
  for (byte i = 0; i < count; ++i) data[i] = Wire.read();
  return 0;
}
void setup() {
  const byte pins[] = {10, 9, 6, 11};
  for (byte p : pins) {
    digitalWrite(p, LOW);
    pinMode(p, OUTPUT);
  }
  Serial.begin(115200);
  Wire.begin();
  Wire.setClock(100000);
  Wire.setWireTimeout(25000, true);
  Serial.println(F("UNO: U=range C=red B=both S=pause, 100 samples/run"));
}
void loop() {
  while (Serial.available()) {
    char cmd = Serial.read();
    if (cmd == 'U' || cmd == 'C' || cmd == 'B' || cmd == 'S') {
      mode = cmd;
      samples = sonarErrors = cameraErrors = 0;
      Serial.print(F("mode=")); Serial.println(mode);
    }
  }
  if (mode == 'S' || millis() - lastSample < 150) return;
  lastSample = millis();
  ++samples;
  Serial.print(mode); Serial.print(' '); Serial.print(samples);
  byte data[4];
  if (mode != 'C') {
    byte rc = readZero(SONAR, data, 2);
    Serial.print(F("  mm="));
    if (rc) {
      ++sonarErrors;
      Serial.print(F("ERR")); Serial.print(rc);
    } else {
      uint16_t mm = data[0] | (uint16_t(data[1]) << 8);
      Serial.print(mm);
      if (mm == 0 || mm > 3000) Serial.print('?');
    }
  }
  if (mode == 'B') delay(5);
  if (mode != 'U') {
    byte rc = readZero(CAMERA, data, 4);
    Serial.print(F("  red="));
    if (rc) {
      ++cameraErrors;
      Serial.print(F("ERR")); Serial.print(rc);
    } else if (!data[2] || !data[3]) {
      Serial.print(F("NONE"));
    } else {
      Serial.print(F("x")); Serial.print(data[0]);
      Serial.print(F(",y")); Serial.print(data[1]);
      Serial.print(F(",w")); Serial.print(data[2]);
      Serial.print(F(",h")); Serial.print(data[3]);
    }
  }
  Serial.println();
  if (samples >= 100) {
    Serial.print(F("DONE ")); Serial.print(mode);
    if (mode != 'C') { Serial.print(F("  U_ERR=")); Serial.print(sonarErrors); }
    if (mode != 'U') { Serial.print(F("  C_ERR=")); Serial.print(cameraErrors); }
    Serial.println();
    mode = 'S';
  }
}
~~~

## 5. 웹 화면 예제 · 버튼과 거리값

이 블록만 UTF-8로 **demo.html**에 저장하고 브라우저에서 열어요. 인터넷이나 로봇 없이 화면만 바뀌어요. 선택한 거리는 사람이 넣은 모의 값이에요. 실제 USB 통신과 모터 제어는 포함하지 않아요.

| 해 볼 일 | 예상 결과 |
|---|---|
| 값 없음에서 출발 요청 | 출발 금지, 승인 횟수 유지 |
| 45cm 선택 후 연속 클릭 | 한 번만 승인하고 1초 후 정지 |
| 30cm 또는 20cm 선택 | 가까움 표시, 출발 차단 |
| 모의 이동 중 정지 클릭 | 즉시 직접 정지 표시 |

~~~html
<!doctype html>
<html lang="ko">
<meta charset="utf-8">
<title>출발 조건 테스트</title>
<label>앞 물체와의 거리
<select id="distance">
  <option value="">값 없음</option>
  <option value="45">45cm</option>
  <option value="30">30cm</option>
  <option value="20">20cm</option>
</select></label>
<button id="go">출발 요청</button>
<button id="stop">정지</button>
<p id="msg" aria-live="polite">모의 실행 · 대기</p>
<script>
const pick = id => document.getElementById(id);
let count = 0, timer = null;
function stopNow(reason) {
  clearTimeout(timer);
  timer = null;
  pick("go").disabled = false;
  pick("msg").textContent = reason + " / 승인 " + count + "회";
}
function check() {
  const cm = Number(pick("distance").value);
  if (!Number.isFinite(cm) || cm <= 0) return "값 없음 · 출발 금지";
  if (cm <= 30) return "가까움 · 정지";
  return "";
}
pick("distance").onchange = () => stopNow(check() || "거리 확인 · 대기");
pick("stop").onclick = () => stopNow("직접 정지");
pick("go").onclick = () => {
  if (timer !== null) return;
  const reason = check();
  if (reason) return stopNow(reason);
  count += 1;
  pick("go").disabled = true;
  pick("msg").textContent = "모의 이동 중";
  timer = setTimeout(() => stopNow("시간 종료 · 정지"), 1000);
};
</script>
</html>
~~~

> 이 화면에서 우리 팀의 버튼 이름과 상태 문구를 바꿔 줘. 아직 실제 장비를 연결하지 말고, 거리값이 없을 때와 버튼을 연속으로 누를 때를 시험해 줘.

실제로 연결할 때는 멘토가 준비한 수업용 연결 코드부터 확인해요. 시리얼 모니터가 포트를 사용 중이면 연결을 해제해요. 웹 요청을 보낸 순간, 보드가 응답한 순간, 실제로 멈춘 순간을 구분해요.

## 6. 팀 기록과 발표

팀이 합의한 내용을 부팀장이 정리해요. 아래 양식을 채팅에 복사해서 날짜와 내 역할을 채워요. 같은 프로젝트에서 다시 질문할 때 가장 최근에 합의한 내용을 알려 줘요. 실명, 연락처, 암호, API 키는 기록하지 않아요.

~~~text
우리 팀 기록 | B조 · miniAuto와 로봇팔
최종 수정일과 버전  [   ]      팀 번호  [   ]
빈칸은 아직 정하지 않은 내용이에요.

팀이 함께 결정한 내용
선택한 카드 번호와 제목  [   ]
불편을 겪는 사람과 상황  [   ]
우리가 바꾸려는 점 한 가지  [   ]
성공했다고 판단할 기준  [   ]
사람이 직접 하는 일  [   ]
miniAuto의 기능 번호와 동작  [   ]
로봇팔 실습 방법  [리더 조종 / 규칙 분류 / 내 AI 가르치기]
내 실습 시각과 모델 시각  [   ]    성공 시연  초록 [   ]개 / 빨강 [   ]개
학습 횟수와 비교용 출발 위치  [   ]    웹앱에 쓸 API  [   ]
웹 버튼과 표시할 문구  [   ]
시작 조건 / 멈출 조건 / 값이 없을 때 할 일  [   ]
멘토에게 확인할 점  [   ]

내가 할 일
내 역할  [   ]
오늘 직접 할 일 두 가지  [   ]
다른 담당자에게 전달할 정보  [   ]

시험할 때마다 한 줄씩 추가해요
날짜 | 모의 또는 실물 | 접수 번호 | 시험 조건 | 예정 칸 | 카메라 판정 | 사람 확인과 실제 도착 칸 | 다음에 바꿀 점
[   ]

발표에서 보여 줄 장면  [   ]
아직 구현하지 못한 부분  [   ]
~~~

### 발표 전 세 문장

1. [누구]가 [상황]에서 겪는 [불편]을 줄이고 싶었어요.
2. [사람의 행동]을 확인한 뒤 [로봇의 동작]이 일어나고 [화면 표시]가 바뀌어요.
3. [조건]에서 [횟수]번 시험했더니 [결과]였어요. 아직 확인하지 못한 점은 [내용]이에요.

### 자료 범위와 참고 원본

- 두 교구 폴더의 코딩① 시간표, miniAuto 통합 운영 가이드, 팀별 블루투스 설정 안내, SO-ARM101 Pro 실습 가이드의 ‘05-A’ 탭을 반영했어요. 수업 자료의 별도 시연과 학생용 코드가 다를 때에는 위에서 받은 학생용 ZIP을 기준으로 설명했어요.
- 로봇팔 실험실 v1.6.0 ZIP에서 `로봇팔_실험실_시작하기.txt`와 `로봇팔_AI_프로젝트_가이드.md`를 찾아요. 연동 예제는 `robotarm_project.pyc`, `robotarm_api.pyc`, `robotarm_api.html`이에요. 먼저 [학생용 첫 실습](GUIDE.md)의 모의 예제를 사용해요.

예제의 출력은 시험할 때 비교할 기준이에요. 실제로 관찰한 결과는 팀 기록에 따로 적어요.
