def get_username(user):
    return user["profile"]["name"]


def get_discount(user):
    if user["is_premium"]:
        return 20

    return 0
# validator trigger
