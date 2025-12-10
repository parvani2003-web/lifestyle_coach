"""
Node for generating workout sessions.
"""

from typing import Dict, Any, List
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import WorkoutPlan, WorkoutSession
from src.services.openai_client import openai_client
from src.services.prompts.workout_prompts import create_workout_session_prompt
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def generate_workout_sessions(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Generate detailed workout sessions for all days based on schedule structure.
    """
    log_node_entry(logger, "generate_workout_sessions")
    
    workout_profile = state.get("workout_profile")
    schedule_structure = state.get("schedule_structure")
    
    if not workout_profile or not schedule_structure:
        logger.error("Missing workout profile or schedule structure")
        return {}
    
    # Convert to dict
    workout_dict = workout_profile.dict() if hasattr(workout_profile, 'dict') else workout_profile
    workout_schedule = schedule_structure.workout_schedule
    
    sessions: List[WorkoutSession] = []
    
    logger.info(f"Generating {len(workout_schedule)} workout sessions")
    
    for day_sched in workout_schedule:
        day_dict = day_sched.dict() if hasattr(day_sched, 'dict') else day_sched
        
        logger.info(f"Generating Day {day_dict['day_number']} - {day_dict['session_type']}")
        
        # Create prompt for this day
        user_prompt = create_workout_session_prompt(day_dict, workout_dict)
        
        # Call OpenAI
        response = openai_client.generate_json_completion(
            system_prompt="You are an expert personal trainer. Create detailed, safe, and effective workout sessions.",
            user_prompt=user_prompt,
            temperature=0.7
        )
        
        # Parse session
        session = WorkoutSession(**response)
        sessions.append(session)
        
        logger.info(f"Generated session: {session.title}")
    
    workout_plan = WorkoutPlan(sessions=sessions)
    
    logger.info(f"Completed workout plan with {len(sessions)} sessions")
    
    updates = {
        "workout_plan": workout_plan,
        "messages": [{"role": "system", "content": f"Generated {len(sessions)} workout sessions"}]
    }
    
    log_node_exit(logger, "generate_workout_sessions", updates)
    return updates
