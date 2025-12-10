"""
Core schemas for the Lifestyle Coach application.
Defines all data models using Pydantic for type safety.
"""

from typing import Optional, List, Literal
from pydantic import BaseModel, Field


# ========== USER INPUT MODELS ==========

class UserInputs(BaseModel):
    """Raw user inputs from the Streamlit form."""
    
    # Plan duration
    num_days: int = Field(description="Number of days for the plan (e.g., 7, 15, 30)")
    
    # Workout constraints
    workout_time_per_day: Optional[str] = Field(None, description="Available time per workout (e.g., '15 min', '30 min')")
    workout_days_per_week: Optional[int] = Field(None, description="How many days per week to workout")
    equipment: Optional[str] = Field(None, description="Available equipment (e.g., 'dumbbells, mat', 'none')")
    injuries: Optional[str] = Field(None, description="Injuries or sensitivities (non-medical description)")
    experience_level: Optional[str] = Field(None, description="Fitness experience level (beginner/intermediate/advanced)")
    fitness_goal: Optional[str] = Field(None, description="High-level fitness goal")
    
    # Diet constraints
    diet_type: Optional[str] = Field(None, description="Diet type (veg/non-veg/eggetarian/vegan)")
    allergies: Optional[str] = Field(None, description="Food allergies or intolerances")
    cuisine_preferences: Optional[str] = Field(None, description="Preferred cuisines")
    time_per_meal: Optional[str] = Field(None, description="Available time to prepare meals")
    calories_breakfast: Optional[int] = Field(None, description="Target calories for breakfast")
    calories_lunch: Optional[int] = Field(None, description="Target calories for lunch")
    calories_dinner: Optional[int] = Field(None, description="Target calories for dinner")
    
    # Optional free-text
    additional_notes: Optional[str] = Field(None, description="Any additional preferences or constraints")


# ========== PROFILE MODELS ==========

class WorkoutProfile(BaseModel):
    """AI-enriched workout profile."""
    
    cleaned_goal: str = Field(description="Normalized fitness goal")
    equipment_list: List[str] = Field(default_factory=list, description="List of available equipment")
    movement_preferences: List[str] = Field(default_factory=list, description="Safe movement categories")
    time_budget_per_day: str = Field(description="Time available per workout")
    experience_level: str = Field(description="Fitness experience level")
    days_per_week: int = Field(description="Number of workout days per week")
    num_days: int = Field(description="Total plan duration in days")


class DietProfile(BaseModel):
    """AI-enriched diet profile."""
    
    diet_type: str = Field(description="Clean diet type (veg/non-veg/eggetarian/vegan)")
    allergies: List[str] = Field(default_factory=list, description="List of allergies")
    cuisines: List[str] = Field(default_factory=list, description="Preferred cuisines")
    time_per_meal: str = Field(description="Time available for meal prep")
    calories_breakfast: int = Field(description="Target calories for breakfast")
    calories_lunch: int = Field(description="Target calories for lunch")
    calories_dinner: int = Field(description="Target calories for dinner")
    health_focus: Optional[str] = Field(None, description="Soft health constraints")
    num_days: int = Field(description="Total plan duration in days")


# ========== SCHEDULE MODELS ==========

class WorkoutDaySchedule(BaseModel):
    """Schedule for a single workout day."""
    
    day_number: int
    session_type: str = Field(description="workout/rest/light")
    duration: Optional[str] = Field(None, description="Duration if workout day")
    category: Optional[str] = Field(None, description="Type of workout (e.g., 'low-impact full body')")


class DietDaySchedule(BaseModel):
    """Schedule for a single day's meals."""
    
    day_number: int
    breakfast_calories: int
    lunch_calories: int
    dinner_calories: int


class ScheduleStructure(BaseModel):
    """Complete schedule structure for N days."""
    
    workout_schedule: List[WorkoutDaySchedule]
    diet_schedule: List[DietDaySchedule]


# ========== CONTENT MODELS ==========

class Exercise(BaseModel):
    """A single exercise in a workout."""
    
    name: str
    reps_or_time: str = Field(description="e.g., '10 reps' or '30 seconds'")
    notes: Optional[str] = None


class WorkoutSession(BaseModel):
    """Complete workout session for one day."""
    
    day_number: int
    title: str
    exercises: List[Exercise]
    duration: str
    notes: Optional[str] = None


class Recipe(BaseModel):
    """A single meal recipe."""
    
    name: str
    ingredients: List[str]
    steps: List[str]
    estimated_calories: int
    cuisine: str
    prep_time: str


class DayMeals(BaseModel):
    """All meals for one day."""
    
    day_number: int
    breakfast: Recipe
    lunch: Recipe
    dinner: Recipe


# ========== PLAN MODELS ==========

class WorkoutPlan(BaseModel):
    """Complete N-day workout plan."""
    
    sessions: List[WorkoutSession]


class DietPlan(BaseModel):
    """Complete N-day diet plan."""
    
    days: List[DayMeals]


class CompletePlan(BaseModel):
    """Final orchestrated plan combining workouts and meals."""
    
    num_days: int
    workout_plan: WorkoutPlan
    diet_plan: DietPlan
    disclaimer: str
    summary: Optional[str] = None


# ========== SAFETY MODELS ==========

class SafetyClassification(BaseModel):
    """Health safety classification result."""
    
    classification: Literal["wellness_ok", "medical_risk"]
    reasoning: str
    concerns: List[str] = Field(default_factory=list)


class Disclaimer(BaseModel):
    """Disclaimer text based on safety classification."""
    
    text: str
    severity: Literal["light", "strong"]


# ========== FEEDBACK MODELS ==========

class FeedbackAction(BaseModel):
    """User feedback action for regeneration."""
    
    action: Literal["accept", "regenerate_workout", "regenerate_diet", "regenerate_day", "regenerate_meal"]
    day_number: Optional[int] = None
    meal_type: Optional[Literal["breakfast", "lunch", "dinner"]] = None
