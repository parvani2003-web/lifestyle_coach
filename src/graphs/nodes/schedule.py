"""
Node for building daily schedule structure.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import ScheduleStructure
from src.services.openai_client import openai_client
from src.services.prompts.workout_prompts import create_schedule_structure_prompt
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def build_daily_schedule(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Build skeleton schedule for N days (workout + diet structure).
    Determines which days are workout/rest, and meal calorie distribution.
    """
    log_node_entry(logger, "build_daily_schedule")
    
    workout_profile = state.get("workout_profile")
    diet_profile = state.get("diet_profile")
    user_inputs = state.get("user_inputs")
    
    if not workout_profile or not diet_profile:
        logger.error("Missing profiles for schedule building")
        return {}
    
    # Get num_days from user_inputs (this is the source of truth!)
    num_days = user_inputs.num_days if user_inputs else 7
    logger.info(f"Building schedule for {num_days} days (from user_inputs)")
    
    # Convert to dict for prompt
    workout_dict = workout_profile.dict() if hasattr(workout_profile, 'dict') else workout_profile
    diet_dict = diet_profile.dict() if hasattr(diet_profile, 'dict') else diet_profile
    
    # CRITICAL: Override num_days in profiles with actual user input
    # (enrich_profile_with_ai might have set a default)
    workout_dict['num_days'] = num_days
    diet_dict['num_days'] = num_days
    
    # Create prompt
    user_prompt = create_schedule_structure_prompt(workout_dict, diet_dict)
    
    # Call OpenAI
    logger.info(f"Calling OpenAI for {num_days}-day schedule structure")
    response = openai_client.generate_json_completion(
        system_prompt="You are a fitness and nutrition scheduling expert. Create structured day-by-day schedules.",
        user_prompt=user_prompt,
        temperature=0.6
    )
    
    # Parse schedule structure
    schedule_structure = ScheduleStructure(**response)
    
    # CRITICAL: Truncate to exact num_days (in case model returns more)
    if len(schedule_structure.workout_schedule) > num_days:
        logger.warning(f"Model returned {len(schedule_structure.workout_schedule)} workout days, truncating to {num_days}")
        schedule_structure.workout_schedule = schedule_structure.workout_schedule[:num_days]
    
    if len(schedule_structure.diet_schedule) > num_days:
        logger.warning(f"Model returned {len(schedule_structure.diet_schedule)} diet days, truncating to {num_days}")
        schedule_structure.diet_schedule = schedule_structure.diet_schedule[:num_days]
    
    # Validate we have exactly num_days
    actual_workout_days = len(schedule_structure.workout_schedule)
    actual_diet_days = len(schedule_structure.diet_schedule)
    
    if actual_workout_days != num_days:
        logger.error(f"Workout schedule mismatch: expected {num_days}, got {actual_workout_days}")
    
    if actual_diet_days != num_days:
        logger.error(f"Diet schedule mismatch: expected {num_days}, got {actual_diet_days}")
    
    logger.info(f"Built schedule structure: {actual_workout_days} workout days, {actual_diet_days} diet days")
    
    # Count workout days
    workout_days = sum(1 for day in schedule_structure.workout_schedule if day.session_type == "workout")
    logger.info(f"Schedule includes {workout_days} workout days out of {num_days} total days")
    
    updates = {
        "schedule_structure": schedule_structure,
        "messages": [{"role": "system", "content": f"Schedule built: {workout_days} workout days over {num_days} days"}]
    }
    
    log_node_exit(logger, "build_daily_schedule", updates)
    return updates
