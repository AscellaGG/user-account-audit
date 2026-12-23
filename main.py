import json


def read_data(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            users = json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"Datafilen hittades inte: {file}")
    except json.JSONDecodeError as error:
        raise ValueError(f"Datafilen innehåller ogiltig JSON: {error}")

    return users


def check_admin_mfa(users):
    print("Accounts that have admin but not MFA:")
    for user in users:
        if user["role"] == "admin" and user["mfa_enabled"] == False:
            print(user["username"])


def check_inactive(users):
    print("The following accounts are inactive:")
    for user in users:
        if not user["active"]:
            print(
                f"{user["username"]} - last logged in {user["last_login_days"]} days ago.")


def audit_users(users):

    check_admin_mfa(users)
    check_inactive(users)


users = read_data("users.json")
audit_users(users)
