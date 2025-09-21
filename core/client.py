from telethon import TelegramClient
from config import api_id, api_hash, session_name
from core.logger import setup_logger

logger = setup_logger()

client = TelegramClient(session_name, api_id, api_hash)

async def start_bot():
    await client.start()
    logger.info("✅ ربات با موفقیت راه‌اندازی شد.")