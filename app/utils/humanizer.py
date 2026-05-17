import random
from datetime import datetime, timedelta


def get_human_time(base_time: datetime):
    """
    Add random delay to make posting look human-like
    """

    # Random delay between -15 to +15 minutes
    offset_minutes = random.randint(-15, 15)

    # Random seconds
    offset_seconds = random.randint(5, 55)

    new_time = base_time + timedelta(
        minutes=offset_minutes,
        seconds=offset_seconds
    )

    return new_time