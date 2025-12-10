"""
Main LangGraph workflow for the Lifestyle Coach.
Orchestrates the entire plan generation and regeneration process.
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from langgraph.graph import StateGraph, END
from src.core.state import LifestyleCoachState
from src.graphs.nodes.inputs import gather_inputs
from src.graphs.nodes.safety import health_safety_check
from src.graphs.nodes.feedback import medical_disclaimer_logic
from src.graphs.nodes.profile import enrich_profile_with_ai
from src.graphs.nodes.schedule import build_daily_schedule
from src.graphs.nodes.workouts import generate_workout_sessions
from src.graphs.nodes.meals import generate_meal_plan
from src.graphs.nodes.orchestration import orchestrate_plan
from src.graphs.nodes.handle_feedback import handle_feedback
from src.graphs.routers import should_end_or_continue, route_regeneration
from src.utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def create_main_graph() -> StateGraph:
    """
    Create the main LangGraph workflow.
    
    Flow:
    1. gather_inputs
    2. health_safety_check
    3. medical_disclaimer_logic
    4. enrich_profile_with_ai
    5. build_daily_schedule
    6. generate_workout_sessions
    7. generate_meal_plan
    8. orchestrate_plan
    9. handle_feedback (NEW - processes user feedback)
    10. Router decides: END or regenerate
    
    Regeneration loops:
    - regenerate_workout → generate_workout_sessions → orchestrate_plan
    - regenerate_diet → generate_meal_plan → orchestrate_plan
    - regenerate_day → build_daily_schedule → both generators
    - accept → END
    """
    workflow = StateGraph(LifestyleCoachState)
    
    # Add all nodes
    workflow.add_node("gather_inputs", gather_inputs)
    workflow.add_node("health_safety_check", health_safety_check)
    workflow.add_node("medical_disclaimer_logic", medical_disclaimer_logic)
    workflow.add_node("enrich_profile_with_ai", enrich_profile_with_ai)
    workflow.add_node("build_daily_schedule", build_daily_schedule)
    workflow.add_node("generate_workout_sessions", generate_workout_sessions)
    workflow.add_node("generate_meal_plan", generate_meal_plan)
    workflow.add_node("orchestrate_plan", orchestrate_plan)
    workflow.add_node("handle_feedback", handle_feedback)
    
    # Set entry point
    workflow.set_entry_point("gather_inputs")
    
    # Linear flow for initial generation
    workflow.add_edge("gather_inputs", "health_safety_check")
    workflow.add_edge("health_safety_check", "medical_disclaimer_logic")
    workflow.add_edge("medical_disclaimer_logic", "enrich_profile_with_ai")
    workflow.add_edge("enrich_profile_with_ai", "build_daily_schedule")
    workflow.add_edge("build_daily_schedule", "generate_workout_sessions")
    workflow.add_edge("generate_workout_sessions", "generate_meal_plan")
    workflow.add_edge("generate_meal_plan", "orchestrate_plan")
    
    # After orchestration, go to feedback handler
    workflow.add_edge("orchestrate_plan", "handle_feedback")
    
    # Conditional routing after feedback
    workflow.add_conditional_edges(
        "handle_feedback",
        should_end_or_continue,
        {
            "end": END,
            "continue": "route_regeneration_node"
        }
    )
    
    # Add a dummy node for regeneration routing
    # (LangGraph requires conditional edges to point to nodes, not other conditionals)
    def route_regen_passthrough(state):
        """Passthrough node for regeneration routing."""
        return {}
    
    workflow.add_node("route_regeneration_node", route_regen_passthrough)
    
    # Route to appropriate regeneration path
    workflow.add_conditional_edges(
        "route_regeneration_node",
        route_regeneration,
        {
            "workout": "generate_workout_sessions",
            "diet": "generate_meal_plan",
            "both": "build_daily_schedule",
            "display": "orchestrate_plan"
        }
    )
    
    logger.info("Main graph created with regeneration support")
    return workflow


# Compile the main graph
graph = create_main_graph().compile()


# Export for LangGraph deployment
__all__ = ["graph"]
