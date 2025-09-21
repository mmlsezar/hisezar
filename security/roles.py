ROLES = {
    "admin": {
        "can_send_ads": True,
        "can_create_campaign": True,
        "can_view_logs": True,
        "can_manage_users": True
    },
    "moderator": {
        "can_send_ads": True,
        "can_create_campaign": False,
        "can_view_logs": True,
        "can_manage_users": False
    },
    "user": {
        "can_send_ads": False,
        "can_create_campaign": False,
        "can_view_logs": False,
        "can_manage_users": False
    }
}

def get_permissions(role):
    return ROLES.get(role, ROLES["user"])