from telethon import events, Button
from core.client import client
from core.logger import setup_logger
from modules.analytics.tracker import track_click, track_reject, track_info
from modules.analytics.database import db
from modules.analytics.recommender import recommend_ad
from modules.ai.generator import AdGenerator

logger = setup_logger()

# پیام تبلیغاتی و دکمه‌ها
async def send_ad_panel(event):
    await event.respond(
        "📢 تبلیغ ویژه برای شما:\nعضو شوید و جایزه بگیرید!",
        buttons=[
            [Button.url("🎯 عضویت در کانال", "https://t.me/example_channel")],
            [Button.inline("❌ رد کردن", b"reject"), Button.inline("ℹ️ اطلاعات بیشتر", b"info")]
        ]
    )
    logger.info(f"📤 تبلیغ ارسال شد به: {event.chat_id}")

# هندلر برای دستور ارسال تبلیغ
@client.on(events.NewMessage(pattern='/تبلیغ'))
async def ad_handler(event):
    await send_ad_panel(event)

# هندلر برای کلیک روی دکمه‌ها
@client.on(events.CallbackQuery)
async def callback_handler(event):
    user_id = event.sender_id
    if event.data == b"reject":
        track_reject(user_id)
        await event.answer("تبلیغ رد شد ✅", alert=True)
    elif event.data == b"info":
        track_info(user_id)
        await event.answer("این تبلیغ مربوط به کانال تخصصی آموزش هوش مصنوعی هست 🤖", alert=True)
        
@client.on(events.NewMessage(pattern='/تبلیغ_هوشمند'))
async def smart_ad_handler(event):
    user_id = event.sender_id
    user = db.get_user(user_id)
    prefs = recommend_ad(user)
    ad = AdGenerator(
        product="دوره آموزش هوش مصنوعی",
        tone_type=prefs["tone"],
        template_type=prefs["template"]
    )
    await event.respond(ad.generate())