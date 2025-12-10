"""
Node for generating meal plans.
"""

from typing import Dict, Any, List
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import DietPlan, DayMeals
from src.services.openai_client import openai_client
from src.services.prompts.meal_prompts import create_day_meals_prompt
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def generate_meal_plan(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Generate detailed meal plans (3 meals/day) for all days based on schedule structure.
    """
    log_node_entry(logger, "generate_meal_plan")
    
    diet_profile = state.get("diet_profile")
    schedule_structure = state.get("schedule_structure")
    
    if not diet_profile or not schedule_structure:
        logger.error("Missing diet profile or schedule structure")
        return {}
    
    # Convert to dict
    diet_dict = diet_profile.dict() if hasattr(diet_profile, 'dict') else diet_profile
    diet_schedule = schedule_structure.diet_schedule
    
    all_day_meals: List[DayMeals] = []
    
    logger.info(f"Generating meals for {len(diet_schedule)} days")
    
    for day_sched in diet_schedule:
        day_dict = day_sched.dict() if hasattr(day_sched, 'dict') else day_sched
        
        logger.info(f"Generating meals for Day {day_dict['day_number']}")
        
        # Create prompt for this day's meals
        user_prompt = create_day_meals_prompt(
            day_number=day_dict['day_number'],
            day_schedule=day_dict,
            diet_profile=diet_dict
        )
        
        # Call OpenAI
        response = openai_client.generate_json_completion(
            system_prompt="You are an expert nutritionist and chef. Create delicious, practical, and nutritious meal plans.",
            user_prompt=user_prompt,
            temperature=0.8,  # Higher temperature for variety
            max_tokens=3000  # More tokens for detailed recipes
        )
        
        # Parse day meals
        day_meals = DayMeals(**response)
        all_day_meals.append(day_meals)
        
        logger.info(f"Generated Day {day_dict['day_number']}: {day_meals.breakfast.name}, {day_meals.lunch.name}, {day_meals.dinner.name}")
    
    diet_plan = DietPlan(days=all_day_meals)
    
    logger.info(f"Completed diet plan with {len(all_day_meals)} days")
    
    updates = {
        "diet_plan": diet_plan,
        "messages": [{"role": "system", "content": f"Generated meal plan for {len(all_day_meals)} days"}]
    }
    
    log_node_exit(logger, "generate_meal_plan", updates)
    return updates
