from telethon import events
from core.client import client
from core.logger import setup_logger

logger = setup_logger()

@client.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    sender = await event.get_sender()
    logger.info(f"📩 پیام از: {sender.username}")
    await event.respond("سلام! ربات پیشرفته فعال شد ✅")

@client.on(events.NewMessage)
async def echo_handler(event):
    text = event.message.message
    await event.respond(f"🔁 شما گفتید: {text}")