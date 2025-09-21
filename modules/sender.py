import asyncio
from datetime import datetime
from telethon import Button
from core.client import client
from core.logger import setup_logger
from modules.scheduler.manager import CampaignManager

logger = setup_logger()
manager = CampaignManager()

async def send_campaign(campaign):
    try:
        await client.send_message(
            'me',  # برای تست، به خودت ارسال می‌شه
            f"📢 {campaign.title}\n\n{campaign.message}",
            buttons=[
                [Button.url("🎯 عضویت", campaign.link)],
                [Button.inline("❌ رد کردن", b"reject"), Button.inline("ℹ️ اطلاعات بیشتر", b"info")]
            ]
        )
        manager.mark_as_sent(campaign.id)
        logger.info(f"✅ کمپین ارسال شد: {campaign.title}")
    except Exception as e:
        logger.error(f"❌ خطا در ارسال کمپین: {e}")

async def scheduler_loop():
    while True:
        now = datetime.now()
        active_campaigns = manager.get_active_campaigns()
        for campaign in active_campaigns:
            if campaign.schedule_time <= now:
                await send_campaign(campaign)
        await asyncio.sleep(30)