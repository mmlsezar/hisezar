import uuid
from datetime import datetime

class Campaign:
    def __init__(self, title, message, link, schedule_time, active=True):
        self.id = str(uuid.uuid4())
        self.title = title
        self.message = message
        self.link = link
        self.schedule_time = schedule_time  # datetime object
        self.active = active
        self.created_at = datetime.now()
        self.sent = False

    def __repr__(self):
        return f"<Campaign {self.title} | Active: {self.active} | Sent: {self.sent}>"