class TransientError(Exception):
    pass


def call_with_retry(send, max_attempts=3):
    """Step 2 (mine, done): retry send() on TransientError, re-raise after max_attempts."""
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except TransientError:
            if attempt == max_attempts:
                raise
