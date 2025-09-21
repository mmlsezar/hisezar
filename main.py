import asyncio
from datetime import datetime, timedelta

# اتصال به تلگرام
from core.client import client, start_bot

# فعال‌سازی هندلرهای پیام
import core.handlers
import modules.ads_panel

# زمان‌بندی تبلیغات
from modules.scheduler.sender import scheduler_loop
from modules.scheduler.manager import manager

# امنیت و سطح دسترسی
from security.auth import UserAuth
from security.roles import get_permissions
from security.audit import AuditLog

# داشبورد وب
from dashboard.app import app as dashboard_app
import threading

# افزودن مدیر اصلی
auth = UserAuth()
audit = AuditLog()
auth.add_user(user_id=123456789, password="adminpass", role="admin")

# هندلر ارسال تبلیغ با بررسی دسترسی
@client.on(events.NewMessage(pattern='/ارسال'))
async def send_ad(event):
    user_id = event.sender_id
    if not auth.authenticate(user_id, "adminpass"):
        await event.respond("❌ دسترسی غیرمجاز")
        audit.log(user_id, "ارسال تبلیغ", status="denied")
        return

    perms = get_permissions(auth.get_role(user_id))
    if not perms["can_send_ads"]:
        await event.respond("⛔️ شما اجازه ارسال تبلیغ ندارید.")
        audit.log(user_id, "ارسال تبلیغ", status="blocked")
        return

    await event.respond("📢 تبلیغ ارسال شد!")
    audit.log(user_id, "ارسال تبلیغ")

# اجرای داشبورد وب در رشته جداگانه
def run_dashboard():
    dashboard_app.run(debug=False, port=5000)

# اجرای ربات تلگرام
async def main():
    await start_bot()

    # افزودن کمپین تستی برای زمان‌بندی
    manager.add_campaign(
        title="تبلیغ تستی",
        message="عضو شوید و جایزه بگیرید!",
        link="https://t.me/example_channel",
        schedule_time=datetime.now() + timedelta(seconds=10)
    )

    # اجرای زمان‌بندی تبلیغات
    asyncio.create_task(scheduler_loop())

    # اجرای داشبورد وب
    threading.Thread(target=run_dashboard).start()

    print("🎯 ربات در حال اجراست...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())