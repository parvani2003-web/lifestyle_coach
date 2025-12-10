"""
Test main graph wiring and node connections.
"""

import pytest
from unittest.mock import Mock, patch
from src.core.schemas import UserInputs, SafetyClassification, Disclaimer
from src.graphs.nodes.inputs import gather_inputs
from src.graphs.nodes.safety import health_safety_check
from src.graphs.nodes.feedback import medical_disclaimer_logic


def test_gather_inputs_node():
    """Test the gather_inputs node."""
    user_inputs = UserInputs(
        num_days=7,
        workout_time_per_day="15 minutes",
        diet_type="Vegetarian"
    )
    
    state = {
        "user_inputs": user_inputs
    }
    
    result = gather_inputs(state)
    
    assert "user_inputs" in result
    assert "messages" in result
    assert result["user_inputs"] == user_inputs


def test_medical_disclaimer_logic_wellness():
    """Test disclaimer logic for wellness_ok classification."""
    state = {
        "safety_classification": SafetyClassification(
            classification="wellness_ok",
            reasoning="General fitness preferences",
            concerns=[]
        )
    }
    
    result = medical_disclaimer_logic(state)
    
    assert "disclaimer" in result
    assert result["disclaimer"].severity == "light"


def test_medical_disclaimer_logic_risk():
    """Test disclaimer logic for medical_risk classification."""
    state = {
        "safety_classification": SafetyClassification(
            classification="medical_risk",
            reasoning="Medical condition mentioned",
            concerns=["injury treatment"]
        )
    }
    
    result = medical_disclaimer_logic(state)
    
    assert "disclaimer" in result
    assert result["disclaimer"].severity == "strong"


def test_missing_inputs():
    """Test handling of missing inputs."""
    state = {}
    
    result = gather_inputs(state)
    
    assert "messages" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
