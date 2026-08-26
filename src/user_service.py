def calculate_discount(price, discount_percent):
    return price * discount_percent


def find_user(db, username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return db.execute(query)


def get_status(is_active):
    if is_active:
        return "active"
        print("unreachable")

    return "inactive"
