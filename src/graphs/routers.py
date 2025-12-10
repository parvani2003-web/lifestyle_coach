"""
Router functions for conditional graph navigation.
"""

from typing import Literal
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def should_end_or_continue(state: LifestyleCoachState) -> Literal["end", "continue"]:
    """
    Router to determine if we should end or continue based on feedback.
    
    Returns:
        "end" - if plan is accepted or no feedback (first run)
        "continue" - if there's a regeneration request
    """
    feedback = state.get("feedback_action")
    plan_accepted = state.get("plan_accepted", False)
    
    # If plan is accepted, end
    if plan_accepted or (feedback and feedback.action == "accept"):
        logger.info("Plan accepted, ending flow")
        return "end"
    
    # If no feedback, this is first run - end to show to user
    if not feedback:
        logger.info("No feedback (first run), ending to display plan")
        return "end"
    
    # If there's feedback and it's not accept, continue to regeneration
    logger.info(f"Continuing to process feedback: {feedback.action}")
    return "continue"


def route_regeneration(state: LifestyleCoachState) -> Literal["workout", "diet", "both", "display"]:
    """
    Router to determine which subgraph to regenerate.
    """
    feedback = state.get("feedback_action")
    
    if not feedback:
        logger.info("No feedback, proceeding to display")
        return "display"
    
    action = feedback.action
    
    if action == "regenerate_workout":
        logger.info("Routing to workout regeneration")
        return "workout"
    elif action == "regenerate_diet":
        logger.info("Routing to diet regeneration")
        return "diet"
    elif action == "regenerate_day":
        logger.info("Routing to regenerate specific day (both workout and meals)")
        return "both"
    elif action == "regenerate_meal":
        logger.info("Routing to meal regeneration")
        return "diet"
    else:
        logger.info("No regeneration needed, proceeding to display")
        return "display"
