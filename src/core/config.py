"""
Configuration settings for the application.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration."""
    
    # OpenAI settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    # Default to gpt-3.5-turbo (most widely available, cheaper)
    # Other options: gpt-4o, gpt-4o-mini, gpt-4, gpt-4-turbo
    # Default to gpt-4o-mini (small, cheap, modern)
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
  
    # Model settings
    TEMPERATURE = 0.7
    MAX_TOKENS = 2000
    
    # LangSmith settings (optional)
    LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "false") == "true"
    LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY", "")
    LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "lifestyle-coach")
    
    # App settings
    APP_TITLE = "🏋️ Constraint-Based Lifestyle Coach"
    APP_ICON = "🏋️"
    
    # Default values
    DEFAULT_NUM_DAYS = 7
    DEFAULT_WORKOUT_TIME = "15-20 minutes"
    DEFAULT_MEAL_PREP_TIME = "15-20 minutes"
    
    @classmethod
    def validate(cls):
        """Validate required configuration."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not found. Please set it in your .env file or environment."
            )
        return True
