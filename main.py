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
        if not user["role"] or not isinstance(user["role"], str):
            raise ValueError(f"Account {user["username"]}'s role is invalid.")

        if not isinstance(user["mfa_enabled"], bool):
            raise ValueError(f"Account {user["username"]}'s mfa_enabled status is invalid.")

        if user["role"] == "admin" and user["mfa_enabled"] == False:
            print(user["username"])


def check_inactive(users):
    print("The following accounts are inactive:")

    for user in users:
        if not isinstance(user["active"], bool):
            raise ValueError(f"Account {user['username']}'s status is invalid.")

        if not user["active"]:
            print(
                f"{user["username"]} - last logged in {user["last_login_days"]} days ago.")


def audit_users(users):
    try:
        check_admin_mfa(users)
        check_inactive(users)
    except Exception as error:
        print(f"Det uppstod ett fel: {error}")


users = read_data("users.json")
audit_users(users)
