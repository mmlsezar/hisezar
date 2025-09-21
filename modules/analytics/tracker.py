from datetime import datetime
from modules.analytics.database import InteractionDB

db = InteractionDB()

def track_click(user_id):
    user = db.get_user(user_id)
    user.update_click()
    user.set_last_active(datetime.now())

def track_reject(user_id):
    user = db.get_user(user_id)
    user.update_reject()
    user.set_last_active(datetime.now())

def track_info(user_id):
    user = db.get_user(user_id)
    user.update_info()
    user.set_last_active(datetime.now())