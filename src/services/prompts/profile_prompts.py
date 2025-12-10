"""
Prompts for profile enrichment and normalization.
"""


ENRICH_PROFILE_SYSTEM_PROMPT = """You are an AI assistant that normalizes and enriches user fitness and diet inputs into structured profiles.

Your task is to:
1. Clean and normalize messy user input
2. Infer reasonable defaults where information is missing
3. Structure the data consistently
4. Apply safety considerations for injuries/sensitivities (without medical diagnosis)

Respond in JSON format with two profiles: workout_profile and diet_profile.
"""


def create_workout_profile_prompt(user_inputs: dict, num_days: int) -> str:
    """Create prompt for workout profile enrichment."""
    
    return f"""
Based on the following user inputs, create a structured workout profile:

USER INPUTS:
- Number of days: {num_days}
- Available time per day: {user_inputs.get('workout_time_per_day', 'Not specified')}
- Days per week: {user_inputs.get('workout_days_per_week', 'Not specified')}
- Equipment: {user_inputs.get('equipment', 'None')}
- Injuries/Sensitivities: {user_inputs.get('injuries', 'None')}
- Experience level: {user_inputs.get('experience_level', 'Not specified')}
- Fitness goal: {user_inputs.get('fitness_goal', 'General fitness')}
- Additional notes: {user_inputs.get('additional_notes', 'None')}

Create a JSON response with:
{{
  "workout_profile": {{
    "cleaned_goal": "normalized fitness goal",
    "equipment_list": ["list", "of", "equipment"],
    "movement_preferences": ["safe", "movement", "categories"],
    "time_budget_per_day": "normalized time string",
    "experience_level": "beginner/intermediate/advanced",
    "days_per_week": number,
    "num_days": {num_days}
  }},
  "diet_profile": {{
    "diet_type": "veg/non-veg/eggetarian/vegan",
    "allergies": ["list", "of", "allergies"],
    "cuisines": ["preferred", "cuisines"],
    "time_per_meal": "normalized time string",
    "calories_breakfast": number or 400,
    "calories_lunch": number or 600,
    "calories_dinner": number or 500,
    "health_focus": "optional soft constraints",
    "num_days": {num_days}
  }}
}}

DIET USER INPUTS:
- Diet type: {user_inputs.get('diet_type', 'Not specified')}
- Allergies: {user_inputs.get('allergies', 'None')}
- Cuisine preferences: {user_inputs.get('cuisine_preferences', 'Any')}
- Time per meal: {user_inputs.get('time_per_meal', 'Not specified')}
- Breakfast calories: {user_inputs.get('calories_breakfast', 'Not specified')}
- Lunch calories: {user_inputs.get('calories_lunch', 'Not specified')}
- Dinner calories: {user_inputs.get('calories_dinner', 'Not specified')}

If values are missing, use reasonable defaults.
For injuries/sensitivities, translate to safe movement preferences (e.g., "knee sensitivity" → "low-impact", "avoid jumping").
"""
