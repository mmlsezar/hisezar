class UserInteraction:
    def __init__(self, user_id):
        self.user_id = user_id
        self.clicks = 0
        selfrejections = 0
        self.infos = 0
        self.last_active = None
        self.preferences = {}

    def update_click(self):
        self.clicks += 1

    def update_reject(self):
        self.rejections += 1

    def update_info(self):
        self.infos += 1

    def set_last_active(self, timestamp):
        self.last_active = timestamp

    def set_preference(self, key, value):
        self.preferences[key] = value