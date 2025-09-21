def recommend_ad(user):
    if user.clicks > user.rejections:
        return {
            "template": "tech",
            "tone": "excited"
        }
    elif user.infos > 2:
        return {
            "template": "luxury",
            "tone": "mysterious"
        }
    else:
        return {
            "template": "basic",
            "tone": "casual"
        }