from modules.scheduler.campaign import Campaign

class CampaignManager:
    def __init__(self):
        self.campaigns = []

    def add_campaign(self, title, message, link, schedule_time):
        campaign = Campaign(title, message, link, schedule_time)
        self.campaigns.append(campaign)
        return campaign

    def get_active_campaigns(self):
        return [c for c in self.campaigns if c.active and not c.sent]

    def deactivate_campaign(self, campaign_id):
        for c in self.campaigns:
            if c.id == campaign_id:
                c.active = False
                return True
        return False

    def mark_as_sent(self, campaign_id):
        for c in self.campaigns:
            if c.id == campaign_id:
                c.sent = True
                return True
        return False