"""
Meal planning subgraph.
Handles generation and regeneration of meal plans.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from langgraph.graph import StateGraph, END
from src.core.state import LifestyleCoachState
from src.graphs.nodes.meals import generate_meal_plan
from src.utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def create_meal_subgraph() -> StateGraph:
    """
    Create the meal planning subgraph.
    
    Flow:
    START -> generate_meal_plan -> END
    """
    workflow = StateGraph(LifestyleCoachState)
    
    # Add nodes
    workflow.add_node("generate_meals", generate_meal_plan)
    
    # Set entry point
    workflow.set_entry_point("generate_meals")
    
    # Add edges
    workflow.add_edge("generate_meals", END)
    
    logger.info("Meal subgraph created")
    return workflow


# Compile the subgraph
meal_subgraph = create_meal_subgraph().compile()
