"""
Node for enriching user inputs into structured profiles using AI.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import WorkoutProfile, DietProfile
from src.services.openai_client import openai_client
from src.services.prompts.profile_prompts import (
    ENRICH_PROFILE_SYSTEM_PROMPT,
    create_workout_profile_prompt
)
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def enrich_profile_with_ai(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Use AI to normalize and enrich user inputs into structured profiles.
    Creates both workout_profile and diet_profile.
    """
    log_node_entry(logger, "enrich_profile_with_ai")
    
    user_inputs = state.get("user_inputs")
    if not user_inputs:
        logger.error("No user inputs to enrich")
        return {}
    
    # Convert to dict for prompt
    inputs_dict = user_inputs.dict() if hasattr(user_inputs, 'dict') else user_inputs
    num_days = inputs_dict.get('num_days', 7)
    
    # Create prompt
    user_prompt = create_workout_profile_prompt(inputs_dict, num_days)
    
    # Call OpenAI
    logger.info("Calling OpenAI for profile enrichment")
    response = openai_client.generate_json_completion(
        system_prompt=ENRICH_PROFILE_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        temperature=0.5
    )
    
    # Parse profiles
    workout_profile = WorkoutProfile(**response['workout_profile'])
    diet_profile = DietProfile(**response['diet_profile'])
    
    logger.info(f"Enriched workout profile: {workout_profile.cleaned_goal}")
    logger.info(f"Enriched diet profile: {diet_profile.diet_type}, {len(diet_profile.cuisines)} cuisines")
    
    updates = {
        "workout_profile": workout_profile,
        "diet_profile": diet_profile,
        "messages": [{"role": "system", "content": "Profiles enriched with AI"}]
    }
    
    log_node_exit(logger, "enrich_profile_with_ai", updates)
    return updates
