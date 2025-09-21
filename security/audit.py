from datetime import datetime

class AuditLog:
    def __init__(self):
        self.logs = []

    def log(self, user_id, action, status="success"):
        self.logs.append({
            "user_id": user_id,
            "action": action,
            "status": status,
            "timestamp": datetime.now()
        })

    def get_logs(self):
        return self.logs[-50:]  # آخرین ۵۰ لاگ