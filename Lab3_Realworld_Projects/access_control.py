# ============================================================
# access_control.py
# Exercise 1: Authorization Protocol
# CONTROL_NUM = 8 | FAVORITE_ARTIST = ARTHUR NERY (len=10)
# ============================================================

CONTROL_NUM = 8
FAVORITE_ARTIST = "ARTHUR NERY"


def audit_log(func):
    """Decorator that logs authorization start and completion."""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper


def compute_access_level(control: int) -> int:
    """Compute access level using: control * 3 + len(FAVORITE_ARTIST)."""
    return control * 3 + len(FAVORITE_ARTIST)


@audit_log
def validate_access(level: int) -> str:
    """
    Compare access level against threshold = CONTROL_NUM * 5.
    Returns 'ACCESS GRANTED' or 'ACCESS DENIED'.
    """
    threshold = CONTROL_NUM * 5
    print(f"  [INFO] Access Level   : {level}")
    print(f"  [INFO] Threshold      : {threshold}")

    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"
