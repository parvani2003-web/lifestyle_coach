"""
ID generation utilities.
"""

import uuid
from datetime import datetime


def generate_plan_id() -> str:
    """Generate a unique plan ID."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    short_uuid = str(uuid.uuid4())[:8]
    return f"plan_{timestamp}_{short_uuid}"


def generate_session_id(day_number: int) -> str:
    """Generate a unique workout session ID."""
    return f"workout_day_{day_number}_{uuid.uuid4().hex[:6]}"


def generate_meal_id(day_number: int, meal_type: str) -> str:
    """Generate a unique meal ID."""
    return f"{meal_type}_day_{day_number}_{uuid.uuid4().hex[:6]}"
