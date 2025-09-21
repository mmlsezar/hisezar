from modules.analytics.models import UserInteraction

class InteractionDB:
    def __init__(self):
        self.users = {}

    def get_user(self, user_id):
        if user_id not in self.users:
            self.users[user_id] = UserInteraction(user_id)
        return self.users[user_id]

    def all_users(self):
        return self.users.values()