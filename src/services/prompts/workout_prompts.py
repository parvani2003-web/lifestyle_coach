"""
Prompts for workout plan generation.
"""


def create_schedule_structure_prompt(workout_profile: dict, diet_profile: dict) -> str:
    """Create prompt for building day-by-day schedule structure."""
    
    return f"""
Create a {workout_profile['num_days']}-day schedule structure for workouts and meals.

WORKOUT PROFILE:
- Goal: {workout_profile['cleaned_goal']}
- Days per week: {workout_profile['days_per_week']}
- Time per day: {workout_profile['time_budget_per_day']}
- Equipment: {', '.join(workout_profile['equipment_list']) or 'None'}
- Movement preferences: {', '.join(workout_profile['movement_preferences'])}
- Experience: {workout_profile['experience_level']}

DIET PROFILE:
- Diet type: {diet_profile['diet_type']}
- Breakfast calories: {diet_profile['calories_breakfast']}
- Lunch calories: {diet_profile['calories_lunch']}
- Dinner calories: {diet_profile['calories_dinner']}

Create a JSON response with:
{{
  "workout_schedule": [
    {{
      "day_number": 1,
      "session_type": "workout/rest/light",
      "duration": "15 min" or null,
      "category": "low-impact full body" or null
    }},
    ...
  ],
  "diet_schedule": [
    {{
      "day_number": 1,
      "breakfast_calories": {diet_profile['calories_breakfast']},
      "lunch_calories": {diet_profile['calories_lunch']},
      "dinner_calories": {diet_profile['calories_dinner']}
    }},
    ...
  ]
}}

For workout schedule:
- Spread {workout_profile['days_per_week']} workout days across {workout_profile['num_days']} days
- Include rest days and optional light activity days
- Vary workout categories (full body, upper body, lower body, cardio, mobility)
- Respect time budget and movement preferences

For diet schedule:
- All {diet_profile['num_days']} days should have breakfast, lunch, and dinner
- Use the specified calorie targets
"""


def create_workout_session_prompt(
    day_schedule: dict,
    workout_profile: dict
) -> str:
    """Create prompt for generating a specific workout session."""
    
    return f"""
Generate a detailed workout session for Day {day_schedule['day_number']}.

SESSION REQUIREMENTS:
- Type: {day_schedule['session_type']}
- Duration: {day_schedule.get('duration', 'flexible')}
- Category: {day_schedule.get('category', 'general')}

PROFILE CONSTRAINTS:
- Equipment: {', '.join(workout_profile['equipment_list']) or 'Bodyweight only'}
- Movement preferences: {', '.join(workout_profile['movement_preferences'])}
- Experience level: {workout_profile['experience_level']}
- Goal: {workout_profile['cleaned_goal']}

Respond in JSON format:
{{
  "day_number": {day_schedule['day_number']},
  "title": "Engaging workout title",
  "exercises": [
    {{
      "name": "Exercise name",
      "reps_or_time": "10 reps" or "30 seconds",
      "notes": "Optional form cues or modifications"
    }},
    ...
  ],
  "duration": "{day_schedule.get('duration', '15-20 min')}",
  "notes": "Overall session notes, rest guidance, safety reminders"
}}

Guidelines:
- For 'workout' sessions: 5-8 exercises with proper warm-up and cool-down
- For 'light' sessions: Gentle stretching or mobility work
- For 'rest' days: Just return title "Rest Day" with notes about recovery
- Include beginner modifications if experience_level is beginner
- Respect movement preferences (e.g., no high-impact if low-impact preferred)
- Be specific with reps/time
"""
