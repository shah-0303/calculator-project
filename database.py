# database.py

users = {
    "admin": "1234"
}


def login(username, password):
    return users.get(username) == password