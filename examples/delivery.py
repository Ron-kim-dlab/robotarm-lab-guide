"""B2 모의 배송. Python 3 표준 기능만 사용하며 장비와 네트워크를 열지 않습니다."""
DEST = {"green": "101동", "red": "102동"}
orders = {}


def request(ticket, color):
    if ticket in orders:
        return orders[ticket]["state"]
    if color not in DEST:
        return "wait"
    orders[ticket] = {"destination": DEST[color], "state": "planned"}
    return "planned"


def confirm(ticket, seen, human_ok):
    item = orders[ticket]
    if item["state"] != "arrived":
        item["state"] = "arrived" if human_ok and item["destination"] == seen else "review"
    return item["state"]


if __name__ == "__main__":
    assert request("A01", None) == "wait"
    for _ in range(2):
        request("A01", "green")
    assert len(orders) == 1
    print("예정", orders)
    assert confirm("A01", "102동", True) == "review"
    assert confirm("A01", "101동", False) == "review"
    print("확인 대기", orders)
    for _ in range(2):
        confirm("A01", "101동", True)
    assert sum(o["state"] == "arrived" for o in orders.values()) == 1
    print("도착 확인", orders)
