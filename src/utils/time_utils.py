"""
Time and date utilities.
"""

from datetime import datetime, timedelta
from typing import List


def get_current_date() -> str:
    """Get current date in readable format."""
    return datetime.now().strftime("%B %d, %Y")


def get_date_range(num_days: int) -> List[str]:
    """Get a list of dates for N days starting from today."""
    dates = []
    start_date = datetime.now()
    for i in range(num_days):
        date = start_date + timedelta(days=i)
        dates.append(date.strftime("%A, %B %d"))
    return dates


def format_duration(minutes: int) -> str:
    """Format duration in minutes to readable string."""
    if minutes < 60:
        return f"{minutes} min"
    hours = minutes // 60
    mins = minutes % 60
    if mins == 0:
        return f"{hours} hr"
    return f"{hours} hr {mins} min"
