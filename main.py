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


def check_admin_mfa(user):
    if not user["role"] or not isinstance(user["role"], str):
        raise ValueError(f"Account {user["username"]}'s role is invalid.")

    if not isinstance(user["mfa_enabled"], bool):
        raise ValueError(f"Account {user["username"]}'s mfa_enabled status is invalid.")

    if user["role"] == "admin" and user["mfa_enabled"] == False:
        return False

    return True


def check_inactive(user):
    if not isinstance(user["active"], bool):
        raise ValueError(f"Account {user['username']}'s status is invalid.")

    if not user["active"]:
        return True

    return False

def print_audit(admins_without_mfa, inactive_users):
    print("Audit results:")
    print("Admins without MFA:")
    for user in admins_without_mfa:
        print(user["username"])
    print("Inactive users:")
    for user in inactive_users:
        print(user["username"])


def audit_users(users):
    try:
        admins_without_mfa = []
        inactive_users = []

        for user in users:
            if not check_admin_mfa(user):
                admins_without_mfa.append(user)
            if check_inactive(user):
                inactive_users.append(user)
        print_audit(admins_without_mfa, inactive_users)

    except Exception as error:
        print(f"Det uppstod ett fel: {error}")


if __name__ == "__main__":
    users = read_data("users.json")
    audit_users(users)
