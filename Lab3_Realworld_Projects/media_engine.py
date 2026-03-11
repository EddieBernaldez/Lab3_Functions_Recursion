# ============================================================
# media_engine.py
# Exercise 3: Streaming Media Analytics Engine
# CONTROL_NUM = 8 | FAVORITE_ARTIST = ARTHUR NERY (len=10)
# ============================================================

CONTROL_NUM = 8
FAVORITE_ARTIST = "ARTHUR NERY"


def monitor(func):
    """Decorator that logs processing start and completion."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper


def play_count_stream(limit: int):
    """
    Generator: yields squared even numbers up to (but not including) limit.
    Even numbers: 0, 2, 4, ... < limit
    Yields their squares: 0, 4, 16, ...
    """
    for n in range(limit):
        if n % 2 == 0:
            yield n * n


@monitor
def run_analytics(limit: int):
    """Aggregate total plays and number of records processed."""
    total_plays = 0
    records_processed = 0

    print(f"  [INFO] Stream Limit   : {limit}")
    print(f"  [INFO] Generating squared even numbers from 0 to {limit - 1}...")
    print()

    for play_count in play_count_stream(limit):
        print(f"  Play Count: {play_count}")
        total_plays += play_count
        records_processed += 1

    print()
    print(f"  [RESULT] Total Plays           : {total_plays}")
    print(f"  [RESULT] Records Processed     : {records_processed}")

    return total_plays, records_processed
