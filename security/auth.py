import hashlib
from datetime import datetime

class UserAuth:
    def __init__(self):
        self.users = {}  # user_id: {password_hash, role}

    def add_user(self, user_id, password, role="user"):
        password_hash = self._hash(password)
        self.users[user_id] = {
            "password": password_hash,
            "role": role,
            "created_at": datetime.now()
        }

    def authenticate(self, user_id, password):
        user = self.users.get(user_id)
        if not user:
            return False
        return user["password"] == self._hash(password)

    def get_role(self, user_id):
        user = self.users.get(user_id)
        return user["role"] if user else "user"

    def _hash(self, password):
        return hashlib.sha256(password.encode()).hexdigest()