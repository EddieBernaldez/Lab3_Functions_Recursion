# ============================================================
# main.py
# Lab 3 Appendix — All Exercises
# SEED_NUM     = 8
# CONTROL_NUM  = max(1, 8) = 8
# FAVORITE_ARTIST = ARTHUR NERY (length = 10)
# ============================================================

from access_control import CONTROL_NUM, FAVORITE_ARTIST, compute_access_level, validate_access
from media_engine import run_analytics

# ------------------------------------------------------------
# SHARED CONSTANTS
# ------------------------------------------------------------
SEED_NUM = 8
ARTIST_LEN = len(FAVORITE_ARTIST)   # 10


# ============================================================
# EXERCISE 1 — Authorization Protocol
# ============================================================
def exercise_1():
    print("=" * 60)
    print("EXERCISE 1: Authorization Protocol")
    print("=" * 60)
    print(f"  CONTROL_NUM          : {CONTROL_NUM}")
    print(f"  FAVORITE_ARTIST      : {FAVORITE_ARTIST}")
    print(f"  FAVORITE_ARTIST Len  : {ARTIST_LEN}")
    print()

    access_level = compute_access_level(CONTROL_NUM)
    threshold    = CONTROL_NUM * 5

    print(f"  Computed Access Level: {access_level}   ({CONTROL_NUM} * 3 + {ARTIST_LEN})")
    print(f"  Threshold Applied    : {threshold}   ({CONTROL_NUM} * 5)")
    print()

    decision = validate_access(access_level)

    print()
    print(f"  *** Final Authorization Decision: {decision} ***")
    print()

    # Assessment Data Summary
    print("-" * 60)
    print("  ASSESSMENT DATA — Exercise 1")
    print("-" * 60)
    print(f"  {'Field':<35} {'Student Entry'}")
    print(f"  {'CONTROL_NUM Used':<35} {CONTROL_NUM}")
    print(f"  {'FAVORITE_ARTIST Length':<35} {ARTIST_LEN}")
    print(f"  {'Computed Access Level':<35} {access_level}")
    print(f"  {'Threshold Applied':<35} {threshold}")
    print(f"  {'Final Authorization Decision':<35} {decision}")
    print("=" * 60)
    print()


# ============================================================
# EXERCISE 2 — Recursive Signal Shutdown Simulation
# ============================================================

def audit_log_ex2(func):
    """Decorator for Exercise 2 — logs Authorization Started/Completed."""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper


@audit_log_ex2
def signal_shutdown(power: int, _call_count: int = 0) -> int:
    """
    Recursive signal shutdown.
    Prints current signal strength, decrements by 1.
    Base case: power == 0.
    Returns total recursive calls made.
    """
    print(f"  Signal Strength: {power}")

    if power == 0:
        return _call_count

    return signal_shutdown(power - 1, _call_count + 1)


def exercise_2():
    print("=" * 60)
    print("EXERCISE 2: Recursive Signal Shutdown Simulation")
    print("=" * 60)

    initial_power = CONTROL_NUM + ARTIST_LEN   # 8 + 10 = 18

    print(f"  CONTROL_NUM          : {CONTROL_NUM}")
    print(f"  FAVORITE_ARTIST Len  : {ARTIST_LEN}")
    print(f"  Initial Signal Power : {initial_power}   ({CONTROL_NUM} + {ARTIST_LEN})")
    print(f"  Base Case Condition  : power == 0")
    print()

    total_calls = signal_shutdown(initial_power)

    print()
    print(f"  *** Total Recursive Calls: {total_calls} ***")
    print()

    # Assessment Data Summary
    print("-" * 60)
    print("  ASSESSMENT DATA — Exercise 2")
    print("-" * 60)
    print(f"  {'Field':<35} {'Student Entry'}")
    print(f"  {'CONTROL_NUM Used':<35} {CONTROL_NUM}")
    print(f"  {'Initial Signal Strength':<35} {initial_power}")
    print(f"  {'Base Case Condition':<35} power == 0")
    print(f"  {'Total Recursive Calls':<35} {total_calls}")
    print("=" * 60)
    print()


# ============================================================
# EXERCISE 3 — Streaming Media Analytics Engine
# ============================================================

def exercise_3():
    print("=" * 60)
    print("EXERCISE 3: Streaming Media Analytics Engine")
    print("=" * 60)

    limit = CONTROL_NUM + ARTIST_LEN   # 8 + 10 = 18

    print(f"  CONTROL_NUM          : {CONTROL_NUM}")
    print(f"  FAVORITE_ARTIST      : {FAVORITE_ARTIST}")
    print(f"  FAVORITE_ARTIST Len  : {ARTIST_LEN}")
    print(f"  Computed Stream Limit: {limit}   ({CONTROL_NUM} + {ARTIST_LEN})")
    print()

    total_plays, records_processed = run_analytics(limit)

    print()
    # Assessment Data Summary
    print("-" * 60)
    print("  ASSESSMENT DATA — Exercise 3")
    print("-" * 60)
    print(f"  {'Field':<35} {'Student Entry'}")
    print(f"  {'CONTROL_NUM Used':<35} {CONTROL_NUM}")
    print(f"  {'FAVORITE_ARTIST Used':<35} {FAVORITE_ARTIST}")
    print(f"  {'Computed Stream Limit':<35} {limit}")
    print(f"  {'Total Plays':<35} {total_plays}")
    print(f"  {'Number of Records Processed':<35} {records_processed}")
    print("=" * 60)
    print()


# ============================================================
# MAIN WORKFLOW
# ============================================================
if __name__ == "__main__":
    print()
    print("############################################################")
    print("#   LAB 3 APPENDIX — REAL WORLD PROJECTS                  #")
    print(f"#   SEED_NUM: {SEED_NUM}  |  CONTROL_NUM: {CONTROL_NUM}  |  ARTIST: {FAVORITE_ARTIST}  #")
    print("############################################################")
    print()

    exercise_1()
    exercise_2()
    exercise_3()

    print("############################################################")
    print("#   ALL EXERCISES COMPLETED                                #")
    print("############################################################")
