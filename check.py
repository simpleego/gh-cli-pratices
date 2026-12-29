import csv
import sys

with open("orders.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

# 거리가 비어 있는 주문만 모은다
missing = [row["주문ID"] for row in rows if not row["거리"]]

if missing:
    print("거리가 빈 주문:", ", ".join(missing))
    sys.exit(1)   # 0이 아닌 값으로 끝나면 Actions가 실패로 처리한다

print(f"검사 통과: {len(rows)}건")
