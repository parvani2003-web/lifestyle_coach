"""
Application constants.
"""

# Diet types
DIET_TYPES = ["Vegetarian", "Non-Vegetarian", "Eggetarian", "Vegan"]

# Experience levels
EXPERIENCE_LEVELS = ["Beginner", "Intermediate", "Advanced"]

# Session types
SESSION_TYPES = {
    "workout": "Full Workout",
    "light": "Light Activity / Stretching",
    "rest": "Rest Day"
}

# Meal types
MEAL_TYPES = ["breakfast", "lunch", "dinner"]

# Common cuisines
CUISINES = [
    "Indian",
    "Italian",
    "Mediterranean",
    "Asian",
    "Mexican",
    "American",
    "Middle Eastern",
    "Continental"
]

# Common equipment
EQUIPMENT_OPTIONS = [
    "None (Bodyweight only)",
    "Dumbbells",
    "Resistance Bands",
    "Pull-up Bar",
    "Yoga Mat",
    "Kettlebell",
    "Jump Rope",
    "Foam Roller"
]

# Disclaimers
LIGHT_DISCLAIMER = """
⚠️ **General Wellness Disclaimer**: This plan provides general wellness guidance. 
Listen to your body and adjust as needed. If you experience pain or discomfort, stop and rest.
"""

STRONG_DISCLAIMER = """
⚠️ **IMPORTANT MEDICAL DISCLAIMER**: This plan is for general wellness purposes only 
and is NOT medical advice. We detected that your input may involve medical conditions or injuries. 

**Please consult with qualified healthcare professionals** (doctors, physiotherapists, 
registered dietitians) before starting any new fitness or nutrition program, especially 
if you have injuries, medical conditions, or specific health concerns.

The suggestions provided are general in nature and may not be appropriate for your 
specific medical situation. Your health and safety are paramount.
"""

# Feedback actions
FEEDBACK_ACTIONS = {
    "accept": "✅ Accept Plan",
    "regenerate_workout": "🔄 Regenerate All Workouts",
    "regenerate_diet": "🔄 Regenerate All Meals",
    "regenerate_day": "🔄 Regenerate Specific Day",
    "regenerate_meal": "🔄 Regenerate Specific Meal"
}
