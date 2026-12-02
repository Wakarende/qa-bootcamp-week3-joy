def is_notified(user):

    # Check if settings exists
    if not user.get("settings"):
        return False

    # Return notifications, or False when it's missing.
    return user["settings"].get("notifications", False)


# User 1
user_with_notification = {
    "id": 1,
    "username": "User1",
    "settings": {"notifications": True},
}

# User 2
user_with_no_settings = {
    "id": 2,
    "username": "User2",
}

# User 3
user_with_no_notifications = {
    "id": 3,
    "username": "User3",
    "settings": {},
}

print("User1 | expected: True  | actual:", is_notified(user_with_notification))
print("User2 | expected: False | actual:", is_notified(user_with_no_settings))
print("User3 | expected: False | actual:", is_notified(user_with_no_notifications))