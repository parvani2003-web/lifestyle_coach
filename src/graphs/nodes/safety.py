"""
Node for health and safety risk assessment.
"""

from typing import Dict, Any
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.state import LifestyleCoachState
from src.core.schemas import SafetyClassification
from src.services.openai_client import openai_client
from src.services.prompts.safety_prompts import (
    SAFETY_CHECK_SYSTEM_PROMPT,
    create_safety_check_prompt
)
from src.utils.logging_utils import setup_logger, log_node_entry, log_node_exit

logger = setup_logger(__name__)


def health_safety_check(state: LifestyleCoachState) -> Dict[str, Any]:
    """
    Analyze user inputs for health/medical risks.
    Classifies as 'wellness_ok' or 'medical_risk'.
    """
    log_node_entry(logger, "health_safety_check")
    
    user_inputs = state.get("user_inputs")
    if not user_inputs:
        logger.warning("No user inputs to check")
        return {}
    
    # Convert UserInputs to dict for prompt
    inputs_dict = user_inputs.dict() if hasattr(user_inputs, 'dict') else user_inputs
    
    # Create prompt
    user_prompt = create_safety_check_prompt(inputs_dict)
    
    # Call OpenAI
    logger.info("Calling OpenAI for safety classification")
    response = openai_client.generate_json_completion(
        system_prompt=SAFETY_CHECK_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        temperature=0.3  # Lower temperature for classification
    )
    
    # Parse response
    classification = SafetyClassification(
        classification=response.get("classification", "wellness_ok"),
        reasoning=response.get("reasoning", ""),
        concerns=response.get("concerns", [])
    )
    
    logger.info(f"Safety classification: {classification.classification}")
    if classification.concerns:
        logger.info(f"Concerns identified: {', '.join(classification.concerns)}")
    
    updates = {
        "safety_classification": classification,
        "messages": [{"role": "system", "content": f"Safety check: {classification.classification}"}]
    }
    
    log_node_exit(logger, "health_safety_check", updates)
    return updates
