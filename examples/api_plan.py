"""같은 PC에서 실행 중인 실험실 API에 분류 계획을 요청합니다."""
import json
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:8765/api/v1/"


def query(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=4) as reply:
        return json.load(reply)


if __name__ == "__main__":
    health = query("health")
    if health.get("motor_control") is not False:
        raise SystemExit("실습용 API 주소를 확인하세요.")
    for color in ("green", "red", None):
        print(query("plan", {"color": color}))
