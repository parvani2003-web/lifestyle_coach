"""
Node for gathering user inputs.
This is typically called from the Streamlit UI.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import UserInputs
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def gather_inputs(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Gather and validate user inputs from the state.
    
    This node expects inputs to already be in the state from the Streamlit UI.
    It validates and structures them.
    """
    log_node_entry(logger, "gather_inputs")
    
    # In a real scenario, this would be populated by the UI
    # For now, we assume user_inputs is already in state
    user_inputs = state.get("user_inputs")
    
    if not user_inputs:
        logger.warning("No user inputs found in state")
        # Return minimal update to continue flow
        return {
            "messages": [{"role": "system", "content": "Waiting for user inputs..."}]
        }
    
    logger.info(f"Gathered inputs for {user_inputs.num_days}-day plan")
    
    updates = {
        "user_inputs": user_inputs,
        "messages": [{"role": "system", "content": f"Inputs gathered for {user_inputs.num_days}-day plan"}]
    }
    
    log_node_exit(logger, "gather_inputs", updates)
    return updates
