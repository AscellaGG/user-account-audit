import io
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

import main


# 1. A normal admin account with MFA should pass the admin/MFA check.
def test_admin_with_mfa_passes():
    user = {
        "username": "test_admin_with_mfa",
        "active": True,
        "role": "admin",
        "mfa_enabled": True,
        "last_login_days": 3,
    }
    assert main.check_admin_mfa(user) is True


# 2. An active admin account without MFA should be flagged.
def test_admin_without_mfa_is_flagged():
    user = {
        "username": "test_admin_without_mfa",
        "active": True,
        "role": "admin",
        "mfa_enabled": False,
        "last_login_days": 1,
    }
    assert main.check_admin_mfa(user) is False


# 3. A regular user without MFA should not be flagged by the admin/MFA check.
def test_regular_user_without_mfa_is_not_flagged():
    user = {
        "username": "test_user_without_mfa",
        "active": True,
        "role": "user",
        "mfa_enabled": False,
        "last_login_days": 15,
    }
    assert main.check_admin_mfa(user) is True


# 4. An account with active=False should be identified as inactive.
def test_inactive_account_is_flagged():
    user = {
        "username": "test_inactive_user",
        "active": False,
        "role": "user",
        "mfa_enabled": True,
        "last_login_days": 120,
    }
    assert main.check_inactive(user) is True


# 5. An active account is not inactive under this rule, even with an old login.
def test_active_account_is_not_flagged_inactive():
    user = {
        "username": "test_active_user",
        "active": True,
        "role": "user",
        "mfa_enabled": True,
        "last_login_days": 120,
    }
    assert main.check_inactive(user) is False


# 6. Invalid MFA data should stop the admin/MFA check with a clear error.
def test_invalid_mfa_type_raises_value_error():
    user = {
        "username": "test_invalid_mfa",
        "active": True,
        "role": "admin",
        "mfa_enabled": "false",
        "last_login_days": 1,
    }
    try:
        main.check_admin_mfa(user)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for invalid mfa_enabled type")


# 7. A missing input file should be handled by read_data.
def test_missing_file_raises_file_not_found_error():
    with tempfile.TemporaryDirectory() as temp_dir:
        missing_file = Path(temp_dir) / "missing.json"
        try:
            main.read_data(missing_file)
        except FileNotFoundError:
            pass
        else:
            raise AssertionError("Expected FileNotFoundError for missing file")


# 8. Invalid JSON should be reported as a ValueError by read_data.
def test_invalid_json_raises_value_error():
    with tempfile.TemporaryDirectory() as temp_dir:
        invalid_file = Path(temp_dir) / "invalid.json"
        invalid_file.write_text("{not valid json", encoding="utf-8")
        try:
            main.read_data(invalid_file)
        except ValueError:
            pass
        else:
            raise AssertionError("Expected ValueError for invalid JSON")


# 9. Regression: the full audit should report the expected users in both groups.
def test_audit_reports_expected_users():
    users = [
        {
            "username": "test_admin_without_mfa",
            "active": True,
            "role": "admin",
            "mfa_enabled": False,
            "last_login_days": 1,
        },
        {
            "username": "test_inactive_user",
            "active": False,
            "role": "user",
            "mfa_enabled": True,
            "last_login_days": 120,
        },
        {
            "username": "test_inactive_admin",
            "active": False,
            "role": "admin",
            "mfa_enabled": False,
            "last_login_days": 210,
        },
        {
            "username": "test_normal_user",
            "active": True,
            "role": "user",
            "mfa_enabled": True,
            "last_login_days": 2,
        },
    ]
    output = io.StringIO()
    with redirect_stdout(output):
        main.audit_users(users)

    report = output.getvalue()
    assert "test_admin_without_mfa" in report
    assert "test_inactive_user" in report
    assert "test_inactive_admin" in report
    assert "test_normal_user" not in report


if __name__ == "__main__":
    tests = [
        test_admin_with_mfa_passes,
        test_admin_without_mfa_is_flagged,
        test_regular_user_without_mfa_is_not_flagged,
        test_inactive_account_is_flagged,
        test_active_account_is_not_flagged_inactive,
        test_invalid_mfa_type_raises_value_error,
        test_missing_file_raises_file_not_found_error,
        test_invalid_json_raises_value_error,
        test_audit_reports_expected_users,
    ]

    for test in tests:
        test()

    print(f"{len(tests)} tests passed.")
