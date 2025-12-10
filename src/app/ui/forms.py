"""
Streamlit form components for user input.
"""

import streamlit as st
from typing import Dict, Any, Optional
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.schemas import UserInputs
from src.core.constants import DIET_TYPES, EXPERIENCE_LEVELS, EQUIPMENT_OPTIONS


def render_plan_duration_section() -> int:
    """Render the plan duration input."""
    st.subheader("📅 Plan Duration")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        preset = st.selectbox(
            "Select duration",
            options=["7 days", "15 days", "30 days", "Custom"],
            index=0
        )
    
    with col2:
        if preset == "Custom":
            num_days = st.number_input(
                "Number of days",
                min_value=1,
                max_value=90,
                value=7,
                step=1
            )
        else:
            num_days = int(preset.split()[0])
            st.info(f"{num_days} days selected")
    
    return num_days


def render_workout_constraints() -> Dict[str, Any]:
    """Render workout constraints form."""
    st.subheader("🏋️ Workout Constraints")
    
    col1, col2 = st.columns(2)
    
    with col1:
        workout_time = st.selectbox(
            "Time available per workout",
            options=["15 minutes", "20 minutes", "30 minutes", "45 minutes", "60 minutes", "Custom"],
            index=0
        )
        if workout_time == "Custom":
            workout_time = st.text_input("Enter custom time (e.g., '25 minutes')")
        
        days_per_week = st.slider(
            "Workout days per week",
            min_value=1,
            max_value=7,
            value=3,
            help="How many days per week do you want to workout?"
        )
        
        experience_level = st.selectbox(
            "Experience level",
            options=EXPERIENCE_LEVELS,
            index=0
        )
    
    with col2:
        equipment = st.multiselect(
            "Available equipment",
            options=EQUIPMENT_OPTIONS,
            default=["None (Bodyweight only)"],
            help="Select all equipment you have access to"
        )
        equipment_str = ", ".join(equipment) if equipment else "None"
        
        injuries = st.text_area(
            "Injuries or sensitivities (optional)",
            placeholder="E.g., knee sensitivity, lower back tightness",
            help="Describe any physical limitations (not medical diagnoses)",
            height=80
        )
        
        fitness_goal = st.text_input(
            "Fitness goal (optional)",
            placeholder="E.g., improve flexibility, build strength, stay active"
        )
    
    return {
        "workout_time_per_day": workout_time,
        "workout_days_per_week": days_per_week,
        "equipment": equipment_str,
        "injuries": injuries if injuries else None,
        "experience_level": experience_level,
        "fitness_goal": fitness_goal if fitness_goal else None
    }


def render_diet_constraints() -> Dict[str, Any]:
    """Render diet constraints form."""
    st.subheader("🍽️ Diet Constraints")
    
    col1, col2 = st.columns(2)
    
    with col1:
        diet_type = st.selectbox(
            "Diet type",
            options=DIET_TYPES,
            index=0
        )
        
        allergies = st.text_input(
            "Allergies or intolerances (optional)",
            placeholder="E.g., dairy, nuts, gluten"
        )
        
        cuisine_prefs = st.text_input(
            "Cuisine preferences (optional)",
            placeholder="E.g., Indian, Mediterranean, Italian"
        )
        
        time_per_meal = st.selectbox(
            "Time available for meal prep",
            options=["15 minutes", "20 minutes", "30 minutes", "45 minutes", "60+ minutes"],
            index=1
        )
    
    with col2:
        st.write("**Calorie targets per meal**")
        
        calories_breakfast = st.number_input(
            "Breakfast (calories)",
            min_value=200,
            max_value=1000,
            value=400,
            step=50
        )
        
        calories_lunch = st.number_input(
            "Lunch (calories)",
            min_value=200,
            max_value=1500,
            value=600,
            step=50
        )
        
        calories_dinner = st.number_input(
            "Dinner (calories)",
            min_value=200,
            max_value=1500,
            value=500,
            step=50
        )
    
    return {
        "diet_type": diet_type,
        "allergies": allergies if allergies else None,
        "cuisine_preferences": cuisine_prefs if cuisine_prefs else None,
        "time_per_meal": time_per_meal,
        "calories_breakfast": calories_breakfast,
        "calories_lunch": calories_lunch,
        "calories_dinner": calories_dinner
    }


def render_additional_notes() -> Optional[str]:
    """Render additional notes section."""
    st.subheader("📝 Additional Notes")
    
    notes = st.text_area(
        "Any additional preferences or constraints",
        placeholder="E.g., I prefer morning workouts, lighter dinners, avoid fried foods...",
        height=100
    )
    
    return notes if notes else None


def render_input_form() -> Optional[UserInputs]:
    """
    Render the complete input form and return UserInputs if submitted.
    
    Returns:
        UserInputs object if form is submitted, None otherwise
    """
    st.title("🏋️ Constraint-Based Lifestyle Coach")
    st.markdown("Create your personalized workout and meal plan!")
    
    st.markdown("---")
    
    # Plan duration
    num_days = render_plan_duration_section()
    
    st.markdown("---")
    
    # Workout constraints
    workout_data = render_workout_constraints()
    
    st.markdown("---")
    
    # Diet constraints
    diet_data = render_diet_constraints()
    
    st.markdown("---")
    
    # Additional notes
    additional_notes = render_additional_notes()
    
    st.markdown("---")
    
    # Generate button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        generate_clicked = st.button(
            "🚀 Generate My Plan",
            type="primary",
            use_container_width=True
        )
    
    if generate_clicked:
        # Create UserInputs object
        user_inputs = UserInputs(
            num_days=num_days,
            **workout_data,
            **diet_data,
            additional_notes=additional_notes
        )
        return user_inputs
    
    return None
