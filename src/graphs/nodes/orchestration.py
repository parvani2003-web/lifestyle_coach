"""
Node for orchestrating the final plan.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import CompletePlan
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def orchestrate_plan(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Combine workout plan, diet plan, and disclaimer into a complete plan.
    """
    log_node_entry(logger, "orchestrate_plan")
    
    workout_plan = state.get("workout_plan")
    diet_plan = state.get("diet_plan")
    disclaimer = state.get("disclaimer")
    user_inputs = state.get("user_inputs")
    
    if not workout_plan or not diet_plan:
        logger.error("Missing workout or diet plan")
        return {}
    
    num_days = user_inputs.num_days if user_inputs else len(workout_plan.sessions)
    disclaimer_text = disclaimer.text if disclaimer else "This is general wellness guidance."
    
    # Create summary
    workout_days = sum(1 for s in workout_plan.sessions if "rest" not in s.title.lower())
    total_meals = len(diet_plan.days) * 3
    
    summary = f"""
🎯 Your {num_days}-Day Constraint-Based Lifestyle Plan

📊 Overview:
• Total Days: {num_days}
• Workout Days: {workout_days}
• Rest/Light Days: {num_days - workout_days}
• Total Meals: {total_meals} ({len(diet_plan.days)} days × 3 meals)

This plan has been personalized based on your constraints, preferences, and goals.
You can regenerate any part of the plan until you're satisfied!
"""
    
    complete_plan = CompletePlan(
        num_days=num_days,
        workout_plan=workout_plan,
        diet_plan=diet_plan,
        disclaimer=disclaimer_text,
        summary=summary
    )
    
    logger.info(f"Orchestrated complete {num_days}-day plan")
    
    updates = {
        "complete_plan": complete_plan,
        "display_ready": True,
        "messages": [{"role": "system", "content": "Complete plan ready for display"}]
    }
    
    log_node_exit(logger, "orchestrate_plan", updates)
    return updates
