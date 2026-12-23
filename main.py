import json


def read_data(file):
    with open(file, "r", encoding="utf-8") as f:
        users = json.load(f)
    print(users[0])


read_data("users.json")
