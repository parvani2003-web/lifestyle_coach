"""
Node for handling user feedback and regeneration requests.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def handle_feedback(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Process user feedback and prepare state for regeneration.
    
    This node:
    - Reads feedback_action from state
    - Sets plan_accepted flag if user accepts
    - Prepares state for regeneration loops
    - Does NOT modify the actual plans (that happens in generation nodes)
    """
    log_node_entry(logger, "handle_feedback")
    
    feedback = state.get("feedback_action")
    
    if not feedback:
        logger.info("No feedback action found, treating as first run")
        updates = {
            "messages": [{"role": "system", "content": "Initial plan generation complete"}]
        }
        log_node_exit(logger, "handle_feedback", updates)
        return updates
    
    action = feedback.action
    logger.info(f"Processing feedback action: {action}")
    
    # Handle acceptance
    if action == "accept":
        logger.info("User accepted the plan")
        updates = {
            "plan_accepted": True,
            "messages": [{"role": "system", "content": "Plan accepted by user"}]
        }
        log_node_exit(logger, "handle_feedback", updates)
        return updates
    
    # Handle regeneration requests
    if action == "regenerate_workout":
        logger.info("User requested workout regeneration")
        updates = {
            "messages": [{"role": "system", "content": "Regenerating workout sessions..."}]
        }
    
    elif action == "regenerate_diet":
        logger.info("User requested meal plan regeneration")
        updates = {
            "messages": [{"role": "system", "content": "Regenerating meal plan..."}]
        }
    
    elif action == "regenerate_day":
        day_num = feedback.day_number or 1
        logger.info(f"User requested regeneration for day {day_num}")
        updates = {
            "messages": [{"role": "system", "content": f"Regenerating day {day_num}..."}]
        }
    
    elif action == "regenerate_meal":
        day_num = feedback.day_number or 1
        meal_type = feedback.meal_type or "breakfast"
        logger.info(f"User requested regeneration for {meal_type} on day {day_num}")
        updates = {
            "messages": [{"role": "system", "content": f"Regenerating {meal_type} for day {day_num}..."}]
        }
    
    else:
        logger.warning(f"Unknown feedback action: {action}")
        updates = {
            "messages": [{"role": "system", "content": f"Unknown action: {action}"}]
        }
    
    log_node_exit(logger, "handle_feedback", updates)
    return updates
