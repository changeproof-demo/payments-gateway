"""Retry merchant webhooks with exponential backoff (CPS-8)."""
import time


def deliver_with_backoff(send, payload, attempts=5, base_delay=0.5):
    for attempt in range(attempts):
        if send(payload):
            return True
        time.sleep(base_delay * 2 ** attempt)
    return False
