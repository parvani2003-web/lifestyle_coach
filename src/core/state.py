"""
Application state for LangGraph.
This is the central state object that flows through the entire graph.
"""

from typing import TypedDict, Optional, Annotated
from langgraph.graph import add_messages
from .schemas import (
    UserInputs,
    WorkoutProfile,
    DietProfile,
    ScheduleStructure,
    WorkoutPlan,
    DietPlan,
    CompletePlan,
    SafetyClassification,
    Disclaimer,
    FeedbackAction,
)


class LifestyleCoachState(TypedDict):
    """
    Central state for the Lifestyle Coach LangGraph.
    This state flows through all nodes in the graph.
    """
    
    # ===== INPUT PHASE =====
    user_inputs: Optional[UserInputs]
    
    # ===== SAFETY PHASE =====
    safety_classification: Optional[SafetyClassification]
    disclaimer: Optional[Disclaimer]
    
    # ===== PROFILE ENRICHMENT PHASE =====
    workout_profile: Optional[WorkoutProfile]
    diet_profile: Optional[DietProfile]
    
    # ===== SCHEDULING PHASE =====
    schedule_structure: Optional[ScheduleStructure]
    
    # ===== CONTENT GENERATION PHASE =====
    workout_plan: Optional[WorkoutPlan]
    diet_plan: Optional[DietPlan]
    
    # ===== ORCHESTRATION PHASE =====
    complete_plan: Optional[CompletePlan]
    
    # ===== FEEDBACK PHASE =====
    feedback_action: Optional[FeedbackAction]
    
    # ===== UI STATE =====
    display_ready: bool
    plan_accepted: bool
    
    # ===== MESSAGES (for debugging/logging) =====
    messages: Annotated[list, add_messages]
