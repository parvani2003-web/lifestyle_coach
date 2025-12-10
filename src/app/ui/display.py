"""
Display components for showing the generated plan.
"""

import streamlit as st
from typing import Optional
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.schemas import CompletePlan, FeedbackAction


def display_disclaimer(disclaimer_text: str):
    """Display the safety disclaimer."""
    st.warning(disclaimer_text)


def display_summary(summary: str):
    """Display the plan summary."""
    st.info(summary)


def display_workout_session(session, day_number: int):
    """Display a single workout session."""
    with st.expander(f"🏋️ **Day {day_number}: {session.title}**", expanded=True):
        st.write(f"**Duration:** {session.duration}")
        
        if session.exercises:
            st.write("**Exercises:**")
            for i, exercise in enumerate(session.exercises, 1):
                st.write(f"{i}. **{exercise.name}** - {exercise.reps_or_time}")
                if exercise.notes:
                    st.caption(f"   💡 {exercise.notes}")
        
        if session.notes:
            st.info(f"**Notes:** {session.notes}")


def display_meal(meal, meal_type: str):
    """Display a single meal."""
    st.write(f"### {meal_type.capitalize()}: {meal.name}")
    st.write(f"**Cuisine:** {meal.cuisine} | **Prep Time:** {meal.prep_time} | **Calories:** ~{meal.estimated_calories}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Ingredients:**")
        for ingredient in meal.ingredients:
            st.write(f"• {ingredient}")
    
    with col2:
        st.write("**Steps:**")
        for i, step in enumerate(meal.steps, 1):
            st.write(f"{i}. {step}")


def display_day_meals(day_meals):
    """Display all meals for one day."""
    with st.expander(f"🍽️ **Day {day_meals.day_number} Meals**", expanded=True):
        display_meal(day_meals.breakfast, "breakfast")
        st.markdown("---")
        display_meal(day_meals.lunch, "lunch")
        st.markdown("---")
        display_meal(day_meals.dinner, "dinner")


def display_complete_plan(plan: CompletePlan):
    """
    Display the complete generated plan.
    
    Args:
        plan: The CompletePlan object to display
    """
    st.success("✅ Your plan is ready!")
    
    # Display summary
    if plan.summary:
        display_summary(plan.summary)
    
    # Display disclaimer
    display_disclaimer(plan.disclaimer)
    
    st.markdown("---")
    st.header("📅 Your Plan")
    
    # Create tabs for each day
    tabs = st.tabs([f"Day {i+1}" for i in range(plan.num_days)])
    
    for i, tab in enumerate(tabs):
        with tab:
            day_number = i + 1
            
            # Find workout session for this day
            workout_session = next(
                (s for s in plan.workout_plan.sessions if s.day_number == day_number),
                None
            )
            
            # Find meals for this day
            day_meals = next(
                (d for d in plan.diet_plan.days if d.day_number == day_number),
                None
            )
            
            # Display workout
            if workout_session:
                display_workout_session(workout_session, day_number)
                st.markdown("---")
            
            # Display meals
            if day_meals:
                display_day_meals(day_meals)


def render_feedback_options() -> Optional[FeedbackAction]:
    """
    Render feedback/regeneration options.
    
    Returns:
        FeedbackAction if user wants to regenerate, None if accepted
    """
    st.markdown("---")
    st.header("🔄 What would you like to do?")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("✅ Accept Plan", type="primary", use_container_width=True):
            return FeedbackAction(action="accept")
    
    with col2:
        if st.button("🔄 Regenerate Workouts", use_container_width=True):
            return FeedbackAction(action="regenerate_workout")
    
    with col3:
        if st.button("🔄 Regenerate Meals", use_container_width=True):
            return FeedbackAction(action="regenerate_diet")
    
    with col4:
        if st.button("🔄 Regenerate Specific", use_container_width=True):
            st.session_state.show_specific_regen = True
            return None
    
    # Specific regeneration options
    if st.session_state.get("show_specific_regen", False):
        st.write("**Regenerate specific parts:**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            day_to_regen = st.number_input(
                "Day number",
                min_value=1,
                max_value=st.session_state.get("num_days", 7),
                value=1
            )
        
        with col2:
            regen_type = st.selectbox(
                "What to regenerate",
                options=["Entire Day", "Breakfast Only", "Lunch Only", "Dinner Only"]
            )
        
        if st.button("Apply Regeneration"):
            if regen_type == "Entire Day":
                return FeedbackAction(action="regenerate_day", day_number=day_to_regen)
            else:
                meal_type = regen_type.split()[0].lower()
                return FeedbackAction(
                    action="regenerate_meal",
                    day_number=day_to_regen,
                    meal_type=meal_type
                )
    
    return None
