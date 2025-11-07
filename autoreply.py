from telethon import TelegramClient, events
from datetime import datetime, timedelta
import asyncio  # ✅ добавь это

api_id = 37602574
api_hash = "83fc0363cb986a2655678aa8bf8820d1"

last_replied = {}

AUTO_REPLY_TEXT = (
    "👋 Assalomu alaykum, men hozir bandman bo'sh vaqt topib sizga albatta javob beraman.😊\n"

)

client = TelegramClient("smart_autoreply", api_id, api_hash)

# ✅ Добавь эти две строки, чтобы создать event loop вручную
try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

@client.on(events.NewMessage(incoming=True))
async def auto_reply(event):
    sender = await event.get_sender()
    if sender.bot:
        return

    user_id = sender.id
    now = datetime.now()

    if user_id in last_replied and now - last_replied[user_id] < timedelta(hours=1):
        return

    await event.respond(AUTO_REPLY_TEXT)
    last_replied[user_id] = now
    print(f"[{now.strftime('%H:%M:%S')}] Отправлен автоответ -> {sender.first_name}")

print("✅ Умный автоответчик запущен. Ожидаю входящих сообщений...")
client.start()
client.run_until_disconnected()