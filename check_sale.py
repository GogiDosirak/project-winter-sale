import os, requests

GAMES = {
    "774861": "Project Winter",
    "1966720": "Lethal Company",
}
WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

lines = []
for app_id, fallback_name in GAMES.items():
    url = f"https://store.steampowered.com/app/{app_id}"
    try:
        r = requests.get(
            "https://store.steampowered.com/api/appdetails",
            params={"appids": app_id, "cc": "kr", "l": "korean"},
            timeout=10,
        )
        data = r.json()[app_id]["data"]
        name = data.get("name", fallback_name)
        price = data.get("price_overview")

        if price and price["discount_percent"] > 0:
            lines.append(
                f"🎉 **{name}** 할인 중! **-{price['discount_percent']}%** "
                f"~~{price['initial_formatted']}~~ → **{price['final_formatted']}**\n<{url}>"
            )
        else:
            current = price["final_formatted"] if price else "가격 정보 없음"
            lines.append(f"😴 **{name}** 할인 없음 (현재 가격: {current})")
    except Exception as e:
        lines.append(f"⚠️ **{fallback_name}** 가격 조회 실패: {e}")

msg = "\n\n".join(lines)
print(msg)

res = requests.post(WEBHOOK_URL, json={"content": msg}, timeout=10)
res.raise_for_status()  # 전송 실패하면 Actions에서 빨간 X로 표시됨
