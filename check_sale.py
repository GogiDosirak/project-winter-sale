import os, requests

            lines.append(
                f"🎉 **리모 똥구녕 말랑보지** "
                f"~~{price['initial_formatted']}~~ → **{price['final_formatted']}**\n<{url}>"
            )
msg = "\n\n".join(lines)
print(msg)

res = requests.post(WEBHOOK_URL, json={"content": msg}, timeout=10)
res.raise_for_status()  # 전송 실패하면 Actions에서 빨간 X로 표시됨
