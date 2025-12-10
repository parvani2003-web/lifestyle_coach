"""
Main Streamlit application for the Lifestyle Coach.
"""

import streamlit as st
from typing import Optional
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.schemas import UserInputs, CompletePlan, FeedbackAction
from src.core.config import Config
from src.graphs.main_graph import graph
from src.app.ui.layout import (
    configure_page,
    apply_custom_css,
    initialize_session_state,
    render_footer
)
from src.app.ui.forms import render_input_form
from src.app.ui.display import display_complete_plan, render_feedback_options
from src.utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def run_graph_with_inputs(user_inputs: UserInputs) -> Optional[CompletePlan]:
    """
    Run the LangGraph workflow with user inputs.
    
    Args:
        user_inputs: The user's input data
        
    Returns:
        CompletePlan if successful, None otherwise
    """
    try:
        # Prepare initial state
        initial_state = {
            "user_inputs": user_inputs,
            "display_ready": False,
            "plan_accepted": False,
            "messages": []
        }
        
        logger.info(f"Starting graph execution for {user_inputs.num_days}-day plan")
        
        # Run the graph
        result = graph.invoke(initial_state)
        
        logger.info("Graph execution completed")
        
        # Extract the complete plan
        complete_plan = result.get("complete_plan")
        
        if complete_plan:
            logger.info("Successfully generated complete plan")
            return complete_plan
        else:
            logger.error("No complete plan in graph result")
            return None
            
    except Exception as e:
        logger.error(f"Error running graph: {str(e)}")
        st.error(f"An error occurred while generating your plan: {str(e)}")
        return None


def run_graph_with_feedback(
    current_plan: CompletePlan,
    user_inputs: UserInputs,
    feedback: FeedbackAction
) -> Optional[CompletePlan]:
    """
    Re-run the graph with feedback for regeneration.
    
    Args:
        current_plan: The current complete plan
        user_inputs: Original user inputs
        feedback: User's feedback action
        
    Returns:
        Updated CompletePlan if successful, None otherwise
    """
    try:
        # Build state with existing data + feedback
        state = {
            "user_inputs": user_inputs,
            "feedback_action": feedback,
            "display_ready": False,
            "plan_accepted": False,
            "messages": []
        }
        
        # If we have a current plan, extract profiles and schedules to avoid re-running early nodes
        if current_plan:
            # We need to re-extract profiles from the previous run
            # For now, we'll let the graph re-run from the beginning
            # TODO: Optimize by storing intermediate state
            logger.info(f"Re-running graph with feedback: {feedback.action}")
        
        logger.info(f"Starting graph with feedback: {feedback.action}")
        
        # Run the graph - it will use the feedback_action to route correctly
        result = graph.invoke(state)
        
        logger.info("Graph execution with feedback completed")
        
        # Extract the updated plan
        complete_plan = result.get("complete_plan")
        
        if complete_plan:
            logger.info("Successfully regenerated plan")
            return complete_plan
        else:
            logger.error("No complete plan in graph result after regeneration")
            return None
            
    except Exception as e:
        logger.error(f"Error running graph with feedback: {str(e)}")
        st.error(f"An error occurred while regenerating: {str(e)}")
        return None


def main():
    """Main application entry point."""
    
    # Configure page
    configure_page()
    apply_custom_css()
    initialize_session_state()
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        st.error(f"⚠️ Configuration Error: {str(e)}")
        st.info("Please set your OPENAI_API_KEY in the .env file")
        st.stop()
    
    # Check if we have a generated plan
    if st.session_state.plan_generated and st.session_state.current_plan:
        # Display existing plan
        display_complete_plan(st.session_state.current_plan)
        
        # Get feedback
        feedback = render_feedback_options()
        
        if feedback:
            if feedback.action == "accept":
                st.success("🎉 Plan accepted! Enjoy your personalized lifestyle plan!")
                st.balloons()
                
                # Add option to start over
                if st.button("🔄 Create New Plan"):
                    st.session_state.plan_generated = False
                    st.session_state.current_plan = None
                    st.session_state.user_inputs = None
                    st.rerun()
            else:
                # Handle regeneration using the graph
                st.info(f"🔄 Regenerating based on your feedback...")
                
                with st.spinner("Regenerating your plan... This may take a moment."):
                    # Re-run graph with feedback
                    updated_plan = run_graph_with_feedback(
                        st.session_state.current_plan,
                        st.session_state.user_inputs,
                        feedback
                    )
                    
                    if updated_plan:
                        # Update session state with new plan
                        st.session_state.current_plan = updated_plan
                        st.success("✅ Plan regenerated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to regenerate plan. Please try again.")
        
        render_footer()
        
    else:
        # Show input form
        user_inputs = render_input_form()
        
        if user_inputs:
            # Store in session state
            st.session_state.user_inputs = user_inputs
            st.session_state.num_days = user_inputs.num_days
            
            # Show loading message
            with st.spinner("🔮 Generating your personalized plan... This may take a minute."):
                # Run the graph
                complete_plan = run_graph_with_inputs(user_inputs)
                
                if complete_plan:
                    # Store in session state
                    st.session_state.current_plan = complete_plan
                    st.session_state.plan_generated = True
                    
                    # Rerun to display the plan
                    st.rerun()
                else:
                    st.error("Failed to generate plan. Please try again.")
        
        render_footer()


if __name__ == "__main__":
    main()
