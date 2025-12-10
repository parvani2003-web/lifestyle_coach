"""
Prompts for meal plan generation.
"""


def create_meal_prompt(
    day_number: int,
    meal_type: str,
    target_calories: int,
    diet_profile: dict
) -> str:
    """Create prompt for generating a specific meal."""
    
    return f"""
Generate a {meal_type} recipe for Day {day_number}.

REQUIREMENTS:
- Meal type: {meal_type.capitalize()}
- Target calories: {target_calories} (aim within ±50 calories)
- Diet type: {diet_profile['diet_type']}
- Preparation time: {diet_profile['time_per_meal']}

CONSTRAINTS:
- Allergies to avoid: {', '.join(diet_profile['allergies']) or 'None'}
- Preferred cuisines: {', '.join(diet_profile['cuisines']) or 'Any'}
- Health focus: {diet_profile.get('health_focus', 'Balanced nutrition')}

Respond in JSON format:
{{
  "name": "Recipe name",
  "ingredients": [
    "Ingredient 1 with quantity",
    "Ingredient 2 with quantity",
    ...
  ],
  "steps": [
    "Step 1",
    "Step 2",
    ...
  ],
  "estimated_calories": {target_calories},
  "cuisine": "Cuisine type",
  "prep_time": "{diet_profile['time_per_meal']}"
}}

Guidelines:
- Make it practical and achievable within the time limit
- List ingredients with specific quantities
- Keep steps clear and concise (5-8 steps max)
- Respect diet type strictly (no meat for vegetarians, etc.)
- Avoid all listed allergies
- Try to match preferred cuisines when possible
- Aim for nutritional balance
- For {meal_type}: {"protein-rich if breakfast, substantial if lunch, lighter if dinner"}
"""


def create_day_meals_prompt(
    day_number: int,
    day_schedule: dict,
    diet_profile: dict
) -> str:
    """Create prompt for generating all meals for one day."""
    
    return f"""
Generate all three meals (breakfast, lunch, dinner) for Day {day_number}.

CALORIE TARGETS:
- Breakfast: {day_schedule['breakfast_calories']} calories
- Lunch: {day_schedule['lunch_calories']} calories
- Dinner: {day_schedule['dinner_calories']} calories

DIET PROFILE:
- Diet type: {diet_profile['diet_type']}
- Allergies: {', '.join(diet_profile['allergies']) or 'None'}
- Cuisines: {', '.join(diet_profile['cuisines']) or 'Any'}
- Time per meal: {diet_profile['time_per_meal']}
- Health focus: {diet_profile.get('health_focus', 'Balanced')}

Respond in JSON format:
{{
  "day_number": {day_number},
  "breakfast": {{
    "name": "Recipe name",
    "ingredients": ["ingredient 1", "ingredient 2", ...],
    "steps": ["step 1", "step 2", ...],
    "estimated_calories": {day_schedule['breakfast_calories']},
    "cuisine": "Cuisine type",
    "prep_time": "{diet_profile['time_per_meal']}"
  }},
  "lunch": {{
    "name": "Recipe name",
    "ingredients": ["ingredient 1", ...],
    "steps": ["step 1", ...],
    "estimated_calories": {day_schedule['lunch_calories']},
    "cuisine": "Cuisine type",
    "prep_time": "{diet_profile['time_per_meal']}"
  }},
  "dinner": {{
    "name": "Recipe name",
    "ingredients": ["ingredient 1", ...],
    "steps": ["step 1", ...],
    "estimated_calories": {day_schedule['dinner_calories']},
    "cuisine": "Cuisine type",
    "prep_time": "{diet_profile['time_per_meal']}"
  }}
}}

Guidelines:
- Create varied meals across the day
- Respect all dietary restrictions
- Aim for balanced nutrition throughout the day
- Keep prep times realistic
- Be specific with ingredients and quantities
"""
