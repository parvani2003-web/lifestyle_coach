"""
Layout and page configuration for the Streamlit app.
"""

import streamlit as st
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from src.core.config import Config


def configure_page():
    """Configure the Streamlit page settings."""
    st.set_page_config(
        page_title=Config.APP_TITLE,
        page_icon=Config.APP_ICON,
        layout="wide",
        initial_sidebar_state="collapsed"
    )


def apply_custom_css():
    """Apply custom CSS styling."""
    st.markdown("""
        <style>
        /* Main container */
        .main > div {
            padding-top: 2rem;
        }
        
        /* Headers */
        h1 {
            color: #1f77b4;
        }
        
        h2, h3 {
            color: #2c3e50;
        }
        
        /* Buttons */
        .stButton > button {
            border-radius: 8px;
            font-weight: 600;
        }
        
        /* Expanders */
        .streamlit-expanderHeader {
            font-size: 1.1rem;
            font-weight: 600;
        }
        
        /* Info boxes */
        .stAlert {
            border-radius: 8px;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        
        .stTabs [data-baseweb="tab"] {
            border-radius: 8px 8px 0 0;
            padding: 10px 20px;
        }
        
        /* Input fields */
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stSelectbox > div > div > select {
            border-radius: 6px;
        }
        </style>
    """, unsafe_allow_html=True)


def render_header():
    """Render the app header."""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.title("🏋️ Constraint-Based Lifestyle Coach")
        st.markdown(
            "Your personalized workout and meal planner powered by AI",
            help="This app uses OpenAI's GPT-4 to generate customized plans based on your constraints"
        )


def render_footer():
    """Render the app footer."""
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666; padding: 20px;'>
            <p>Made with ❤️ using LangGraph and Streamlit</p>
            <p><small>⚠️ This app provides general wellness guidance only. Consult healthcare professionals for medical advice.</small></p>
        </div>
    """, unsafe_allow_html=True)


def show_loading_message(message: str = "Generating your personalized plan..."):
    """Show a loading spinner with message."""
    with st.spinner(message):
        st.empty()


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "plan_generated" not in st.session_state:
        st.session_state.plan_generated = False
    
    if "current_plan" not in st.session_state:
        st.session_state.current_plan = None
    
    if "user_inputs" not in st.session_state:
        st.session_state.user_inputs = None
    
    if "show_specific_regen" not in st.session_state:
        st.session_state.show_specific_regen = False
    
    if "num_days" not in st.session_state:
        st.session_state.num_days = 7
