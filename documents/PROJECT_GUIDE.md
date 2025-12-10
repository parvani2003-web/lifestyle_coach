# 🏋️ Lifestyle Coach - Complete Project Guide

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Quick Start](#quick-start)
3. [Architecture](#architecture)
4. [File Structure](#file-structure)
5. [Workflow Details](#workflow-details)
6. [Development](#development)
7. [Testing](#testing)
8. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

The Lifestyle Coach is a constraint-based AI planner that generates personalized N-day workout and meal plans using **LangGraph** and **OpenAI GPT-4**.

### Key Features
- ✅ Constraint-based planning (time, equipment, allergies, etc.)
- ✅ AI-powered profile enrichment
- ✅ Safety-first approach with health risk detection
- ✅ Flexible N-day plans (7, 15, 30+ days)
- ✅ Selective regeneration (whole plan, single day, or specific meal)
- ✅ Beautiful Streamlit interface

---

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

```powershell
python run.py
```

This script will:
1. Check Python version
2. Install dependencies
3. Create .env file if missing
4. Start the app

### Option 2: Manual Setup

1. **Install dependencies**
```powershell
pip install -r requirements.txt
```

2. **Configure environment**
```powershell
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

3. **Run the app**
```powershell
streamlit run src/app/main_app.py
```

---

## 🏗️ Architecture

### Technology Stack
- **LangGraph**: Workflow orchestration
- **OpenAI GPT-4**: AI content generation
- **Streamlit**: User interface
- **Pydantic**: Data validation
- **Python 3.8+**: Core language

### System Flow

```
User Input (Streamlit)
    ↓
gather_inputs
    ↓
health_safety_check
    ↓
medical_disclaimer_logic
    ↓
enrich_profile_with_ai
    ↓
build_daily_schedule
    ↓
    ├→ generate_workout_sessions
    └→ generate_meal_plan
    ↓
orchestrate_plan
    ↓
Display (Streamlit)
    ↓
User Feedback → [Regenerate or Accept]
```

---

## 📁 File Structure

```
lifestyle_coach/
├── src/
│   ├── core/               # Core schemas and state
│   │   ├── schemas.py      # Pydantic models
│   │   ├── state.py        # LangGraph state
│   │   ├── config.py       # Configuration
│   │   └── constants.py    # App constants
│   │
│   ├── graphs/             # LangGraph workflows
│   │   ├── main_graph.py   # Main workflow
│   │   ├── workout_subgraph.py
│   │   ├── meal_subgraph.py
│   │   ├── routers.py      # Conditional routing
│   │   └── nodes/          # Individual graph nodes
│   │       ├── inputs.py
│   │       ├── safety.py
│   │       ├── profile.py
│   │       ├── schedule.py
│   │       ├── workouts.py
│   │       ├── meals.py
│   │       └── orchestration.py
│   │
│   ├── services/           # External services
│   │   ├── openai_client.py
│   │   └── prompts/        # AI prompts
│   │       ├── safety_prompts.py
│   │       ├── profile_prompts.py
│   │       ├── workout_prompts.py
│   │       └── meal_prompts.py
│   │
│   ├── app/                # Streamlit UI
│   │   ├── main_app.py     # Main application
│   │   └── ui/
│   │       ├── forms.py    # Input forms
│   │       ├── display.py  # Plan display
│   │       └── layout.py   # Page layout
│   │
│   ├── utils/              # Utilities
│   │   ├── id_utils.py
│   │   ├── logging_utils.py
│   │   └── time_utils.py
│   │
│   └── tests/              # Test suite
│       ├── test_state_shapes.py
│       ├── test_prompt_contracts.py
│       └── test_main_graph_wiring.py
│
├── requirements.txt        # Dependencies
├── .env.example           # Environment template
├── langgraph.json         # LangGraph config
├── run.py                 # Setup script
└── README.md              # Documentation
```

---

## 🔄 Workflow Details

### 1. Input Gathering (`gather_inputs`)
- Collects user constraints from Streamlit form
- Validates and structures inputs

### 2. Safety Check (`health_safety_check`)
- AI analyzes inputs for medical risks
- Classifies as `wellness_ok` or `medical_risk`

### 3. Disclaimer Logic (`medical_disclaimer_logic`)
- Generates appropriate disclaimer
- Light for wellness, strong for medical concerns

### 4. Profile Enrichment (`enrich_profile_with_ai`)
- AI normalizes messy inputs
- Creates structured `WorkoutProfile` and `DietProfile`
- Interprets constraints intelligently

### 5. Schedule Building (`build_daily_schedule`)
- Creates day-by-day skeleton
- Determines workout/rest days
- Distributes meals and calories

### 6. Content Generation
- **Workouts** (`generate_workout_sessions`):
  - Detailed exercises with reps/time
  - Respects equipment and constraints
- **Meals** (`generate_meal_plan`):
  - 3 recipes per day
  - Matches calorie targets
  - Respects diet type and allergies

### 7. Orchestration (`orchestrate_plan`)
- Combines workouts + meals + disclaimer
- Creates final `CompletePlan`

### 8. Display & Feedback
- Shows plan in Streamlit
- User can accept or regenerate

---

## 💻 Development

### Adding New Features

1. **New constraint type**:
   - Add field to `UserInputs` in `schemas.py`
   - Update form in `ui/forms.py`
   - Modify relevant prompts

2. **New node**:
   - Create in `graphs/nodes/`
   - Add to `main_graph.py`
   - Wire with appropriate edges

3. **Custom prompt**:
   - Add to `services/prompts/`
   - Follow existing format
   - Test JSON response structure

### Code Style
- Use type hints
- Document with docstrings
- Follow PEP 8
- Use Pydantic for validation

---

## 🧪 Testing

### Run All Tests
```powershell
pytest src/tests/ -v
```

### Run Specific Test
```powershell
pytest src/tests/test_state_shapes.py -v
```

### Test Coverage
```powershell
pytest --cov=src src/tests/
```

---

## 🐛 Troubleshooting

### OpenAI API Errors

**Problem**: `OPENAI_API_KEY not found`
**Solution**: Check `.env` file has valid API key

**Problem**: Rate limit errors
**Solution**: Reduce num_days or wait and retry

### Import Errors

**Problem**: `ModuleNotFoundError`
**Solution**: 
```powershell
pip install -r requirements.txt
```

### LangGraph Errors

**Problem**: `Import "langgraph.graph" could not be resolved`
**Solution**: This is a linting warning - the package will install correctly. Update your IDE's Python interpreter.

### Streamlit Issues

**Problem**: App won't start
**Solution**:
```powershell
# Clear cache
streamlit cache clear
# Restart
streamlit run src/app/main_app.py
```

---

## 📝 Environment Variables

Required in `.env`:
```
OPENAI_API_KEY=sk-...           # Required
OPENAI_MODEL=gpt-4-turbo-preview # Optional (default shown)
```

Optional (for LangSmith tracing):
```
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=...
LANGCHAIN_PROJECT=lifestyle-coach
```

---

## 🔐 Security Notes

- Never commit `.env` file
- Keep API keys secure
- Use environment variables in production
- Validate all user inputs

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request

---

## 📧 Support

For issues or questions:
1. Check troubleshooting section
2. Review existing issues
3. Create new issue with details

---

**Happy Planning! 🏋️🍽️**
