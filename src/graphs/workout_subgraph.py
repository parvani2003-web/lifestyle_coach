"""
Workout planning subgraph.
Handles generation and regeneration of workout sessions.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from langgraph.graph import StateGraph, END
from src.core.state import LifestyleCoachState
from src.graphs.nodes.workouts import generate_workout_sessions
from src.utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def create_workout_subgraph() -> StateGraph:
    """
    Create the workout planning subgraph.
    
    Flow:
    START -> generate_workout_sessions -> END
    """
    workflow = StateGraph(LifestyleCoachState)
    
    # Add nodes
    workflow.add_node("generate_sessions", generate_workout_sessions)
    
    # Set entry point
    workflow.set_entry_point("generate_sessions")
    
    # Add edges
    workflow.add_edge("generate_sessions", END)
    
    logger.info("Workout subgraph created")
    return workflow


# Compile the subgraph
workout_subgraph = create_workout_subgraph().compile()
