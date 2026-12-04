users: dict[int, str] = {}


def create_user(user_id: int, name: str):
    users[user_id] = name
    return {"id": user_id, "name": name}


def get_user(user_id: int):
    return {"id": user_id, "name": users[user_id]}


def update_user(user_id: int, name: str):
    users[user_id] = name
    return {"id": user_id, "name": name}


def delete_user(user_id: int):
    del users[user_id]
    return {"message": "User deleted"}
