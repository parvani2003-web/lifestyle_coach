"""
Node for generating appropriate medical/wellness disclaimer.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import Disclaimer
from src.core.constants import LIGHT_DISCLAIMER, STRONG_DISCLAIMER
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def medical_disclaimer_logic(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Generate appropriate disclaimer based on safety classification.
    """
    log_node_entry(logger, "medical_disclaimer_logic")
    
    safety_classification = state.get("safety_classification")
    
    if not safety_classification:
        # Default to light disclaimer
        disclaimer = Disclaimer(text=LIGHT_DISCLAIMER, severity="light")
    elif safety_classification.classification == "medical_risk":
        disclaimer = Disclaimer(text=STRONG_DISCLAIMER, severity="strong")
    else:
        disclaimer = Disclaimer(text=LIGHT_DISCLAIMER, severity="light")
    
    logger.info(f"Generated {disclaimer.severity} disclaimer")
    
    updates = {
        "disclaimer": disclaimer,
        "messages": [{"role": "system", "content": f"Disclaimer set: {disclaimer.severity}"}]
    }
    
    log_node_exit(logger, "medical_disclaimer_logic", updates)
    return updates
