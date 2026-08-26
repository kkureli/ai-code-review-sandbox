def find_user(db, username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return db.execute(query)


def get_status(is_active):
    if is_active:
        return "active"
        print("unreachable")
    return "inactive"


def find_max(values):
    max_val = values[0]
    for value in values:
        if value < max_val:
            max_val = value
    return max_val
