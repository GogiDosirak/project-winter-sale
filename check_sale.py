import os, requests

APP_ID = "774861"  # Project Winter
WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

r = requests.get(
    "https://store.steampowered.com/api/appdetails",
    params={"appids": APP_ID, "cc": "kr", "l": "korean"},
    timeout=10,
)
data = r.json()[APP_ID]["data"]
price = data.get("price_overview")
url = f"https://store.steampowered.com/app/{APP_ID}"

if price and price["discount_percent"] > 0:
    msg = (
        f"🎉 **{data['name']}** 할인 중! **-{price['discount_percent']}%**\n"
        f"~~{price['initial_formatted']}~~ → **{price['final_formatted']}**\n"
        f"{url}"
    )
    print("할인 알림 전송")
else:
    current = price["final_formatted"] if price else "가격 정보 없음"
    msg = f"😴 오늘은 **{data['name']}** 할인 없음 (현재 가격: {current})"
    print("할인 없음 알림 전송")

res = requests.post(WEBHOOK_URL, json={"content": msg}, timeout=10)
res.raise_for_status()  # 전송 실패하면 Actions에서 빨간 X로 표시됨
