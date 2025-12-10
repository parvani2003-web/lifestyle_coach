"""
Prompts for safety and health risk assessment.
"""


SAFETY_CHECK_SYSTEM_PROMPT = """You are a health risk assessment AI. Your job is to classify user input to determine if it contains medical concerns that require professional consultation.

Classify the input as:
- "wellness_ok": General fitness/wellness preferences (e.g., "prefer low-impact exercises", "avoid dairy")
- "medical_risk": Medical conditions, injuries requiring treatment, or specific medical advice requests

Look for:
- Medical diagnoses or conditions
- Injury treatment requests
- Pain management advice requests
- Disease-related dietary needs
- Prescription or medical intervention mentions

Respond in JSON format:
{
  "classification": "wellness_ok" or "medical_risk",
  "reasoning": "Brief explanation",
  "concerns": ["list", "of", "specific", "concerns"]
}
"""


def create_safety_check_prompt(user_inputs: dict) -> str:
    """Create user prompt for safety classification."""
    
    input_text = f"""
Please analyze the following user inputs for health/medical risk:

WORKOUT CONSTRAINTS:
- Injuries/Sensitivities: {user_inputs.get('injuries', 'None')}
- Fitness Goal: {user_inputs.get('fitness_goal', 'None')}
- Experience Level: {user_inputs.get('experience_level', 'None')}

DIET CONSTRAINTS:
- Diet Type: {user_inputs.get('diet_type', 'None')}
- Allergies: {user_inputs.get('allergies', 'None')}

ADDITIONAL NOTES:
{user_inputs.get('additional_notes', 'None')}

Classify this input and identify any medical concerns.
"""
    return input_text.strip()
