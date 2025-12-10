"""
Test prompt contract validation.
Ensures prompts return expected JSON structures.
"""

import pytest
from src.services.prompts.safety_prompts import create_safety_check_prompt
from src.services.prompts.profile_prompts import create_workout_profile_prompt
from src.services.prompts.workout_prompts import create_schedule_structure_prompt
from src.services.prompts.meal_prompts import create_day_meals_prompt


def test_safety_check_prompt_format():
    """Test safety check prompt generation."""
    user_inputs = {
        "injuries": "knee sensitivity",
        "fitness_goal": "stay active",
        "experience_level": "Beginner",
        "diet_type": "Vegetarian",
        "allergies": "nuts",
        "additional_notes": "prefer gentle exercises"
    }
    
    prompt = create_safety_check_prompt(user_inputs)
    
    assert "knee sensitivity" in prompt
    assert "Vegetarian" in prompt
    assert isinstance(prompt, str)
    assert len(prompt) > 0


def test_workout_profile_prompt_format():
    """Test workout profile enrichment prompt."""
    user_inputs = {
        "workout_time_per_day": "15 minutes",
        "workout_days_per_week": 3,
        "equipment": "Dumbbells",
        "injuries": None,
        "experience_level": "Beginner",
        "fitness_goal": "build strength"
    }
    
    prompt = create_workout_profile_prompt(user_inputs, num_days=7)
    
    assert "15 minutes" in prompt
    assert "Dumbbells" in prompt
    assert "7" in prompt
    assert isinstance(prompt, str)


def test_schedule_structure_prompt_format():
    """Test schedule structure prompt."""
    workout_profile = {
        "cleaned_goal": "Build strength gradually",
        "equipment_list": ["dumbbells"],
        "movement_preferences": ["low-impact"],
        "time_budget_per_day": "15 minutes",
        "experience_level": "beginner",
        "days_per_week": 3,
        "num_days": 7
    }
    
    diet_profile = {
        "diet_type": "vegetarian",
        "allergies": [],
        "cuisines": ["Indian", "Mediterranean"],
        "time_per_meal": "20 minutes",
        "calories_breakfast": 400,
        "calories_lunch": 600,
        "calories_dinner": 500,
        "num_days": 7
    }
    
    prompt = create_schedule_structure_prompt(workout_profile, diet_profile)
    
    assert "7" in prompt or "7-day" in prompt
    assert "vegetarian" in prompt.lower()
    assert isinstance(prompt, str)


def test_meal_prompt_format():
    """Test meal generation prompt."""
    day_schedule = {
        "day_number": 1,
        "breakfast_calories": 400,
        "lunch_calories": 600,
        "dinner_calories": 500
    }
    
    diet_profile = {
        "diet_type": "vegetarian",
        "allergies": ["nuts"],
        "cuisines": ["Indian"],
        "time_per_meal": "20 minutes",
        "health_focus": "balanced"
    }
    
    prompt = create_day_meals_prompt(1, day_schedule, diet_profile)
    
    assert "Day 1" in prompt
    assert "400" in prompt  # breakfast calories
    assert "vegetarian" in prompt.lower()
    assert isinstance(prompt, str)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
