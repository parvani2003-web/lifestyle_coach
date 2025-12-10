"""
Test for main graph wiring and flow.
"""

import pytest
from src.core.schemas import UserInputs
from src.core.state import LifestyleCoachState


def test_user_inputs_creation():
    """Test creating UserInputs schema."""
    inputs = UserInputs(
        num_days=7,
        workout_time_per_day="15 minutes",
        workout_days_per_week=3,
        equipment="Dumbbells",
        experience_level="Beginner",
        diet_type="Vegetarian",
        calories_breakfast=400,
        calories_lunch=600,
        calories_dinner=500
    )
    
    assert inputs.num_days == 7
    assert inputs.workout_days_per_week == 3
    assert inputs.diet_type == "Vegetarian"


def test_state_initialization():
    """Test state initialization."""
    state = LifestyleCoachState(
        user_inputs=None,
        safety_classification=None,
        disclaimer=None,
        workout_profile=None,
        diet_profile=None,
        schedule_structure=None,
        workout_plan=None,
        diet_plan=None,
        complete_plan=None,
        feedback_action=None,
        display_ready=False,
        plan_accepted=False,
        messages=[]
    )
    
    assert state["display_ready"] is False
    assert state["plan_accepted"] is False
    assert state["messages"] == []


def test_optional_fields():
    """Test that optional fields work correctly."""
    inputs = UserInputs(
        num_days=14,
        # All other fields optional
    )
    
    assert inputs.num_days == 14
    assert inputs.injuries is None
    assert inputs.allergies is None
    assert inputs.additional_notes is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
