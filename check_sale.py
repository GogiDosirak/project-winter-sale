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

if price and price["discount_percent"] > 0:
    msg = (
        f"🎉 **{data['name']}** 할인 중! **-{price['discount_percent']}%**\n"
        f"~~{price['initial_formatted']}~~ → **{price['final_formatted']}**\n"
        f"https://store.steampowered.com/app/{APP_ID}"
    )
    requests.post(WEBHOOK_URL, json={"content": msg}, timeout=10)
    print("할인 알림 전송")
else:
    print("할인 없음")
