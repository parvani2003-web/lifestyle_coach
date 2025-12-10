# 📖 Quick Reference Guide

## 🚀 Quick Commands

```powershell
# Start the app (easiest)
start.bat

# Or
python run.py

# Or manually
streamlit run src/app/main_app.py

# Run tests
pytest src/tests/ -v

# Install dependencies
pip install -r requirements.txt
```

---

## 📂 Important Files

| File | What It Does |
|------|--------------|
| `src/app/main_app.py` | 🎨 Main Streamlit app |
| `src/graphs/main_graph.py` | 🔄 LangGraph workflow |
| `src/core/schemas.py` | 📋 All data models |
| `src/services/openai_client.py` | 🤖 AI client |
| `.env` | 🔑 Your API keys (CREATE THIS!) |
| `requirements.txt` | 📦 Dependencies |

---

## ⚙️ Environment Setup

Create `.env` file:
```bash
OPENAI_API_KEY=sk-proj-your-key-here
OPENAI_MODEL=gpt-4-turbo-preview  # or gpt-3.5-turbo
```

Get API key: https://platform.openai.com/api-keys

---

## 🎯 Core Schemas

```python
# User inputs
UserInputs(
    num_days=7,                    # Required
    workout_time_per_day="15 min", # Optional
    diet_type="Vegetarian",        # Optional
    # ... all other fields optional
)

# Profiles (AI-generated)
WorkoutProfile(
    cleaned_goal="...",
    equipment_list=["..."],
    movement_preferences=["..."],
    days_per_week=3,
    num_days=7
)

DietProfile(
    diet_type="vegetarian",
    allergies=["..."],
    cuisines=["..."],
    calories_breakfast=400,
    num_days=7
)

# Final output
CompletePlan(
    num_days=7,
    workout_plan=WorkoutPlan(...),
    diet_plan=DietPlan(...),
    disclaimer="...",
    summary="..."
)
```

---

## 🔄 Graph Flow

```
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
generate_workout_sessions + generate_meal_plan
    ↓
orchestrate_plan
    ↓
END
```

---

## 🎨 UI Components

```python
# Forms (ui/forms.py)
render_input_form()              # Main input form
render_plan_duration_section()   # Days selector
render_workout_constraints()     # Workout inputs
render_diet_constraints()        # Diet inputs

# Display (ui/display.py)
display_complete_plan(plan)      # Show the plan
display_workout_session(session) # Show one workout
display_day_meals(day_meals)     # Show one day's meals
render_feedback_options()        # Accept/regenerate buttons

# Layout (ui/layout.py)
configure_page()                 # Page config
apply_custom_css()              # Styling
initialize_session_state()       # Session setup
```

---

## 🤖 OpenAI Client Usage

```python
from src.services.openai_client import openai_client

# Text completion
response = openai_client.generate_completion(
    system_prompt="You are a...",
    user_prompt="Generate...",
    temperature=0.7
)

# JSON completion
response = openai_client.generate_json_completion(
    system_prompt="You are a...",
    user_prompt="Generate JSON...",
    temperature=0.7
)
# Returns: dict
```

---

## 📝 Prompt Structure

```python
# System prompt (who the AI is)
SYSTEM_PROMPT = """
You are an expert [role].
Your task is to [task].
Respond in JSON format: {...}
"""

# User prompt (specific request)
def create_prompt(data):
    return f"""
    Based on: {data}
    Generate: [specific output]
    Format: [structure]
    """
```

---

## 🧪 Testing

```python
# Test schemas
def test_user_inputs_creation():
    inputs = UserInputs(num_days=7)
    assert inputs.num_days == 7

# Test nodes
def test_gather_inputs_node():
    state = {"user_inputs": UserInputs(...)}
    result = gather_inputs(state)
    assert "user_inputs" in result

# Run tests
pytest src/tests/ -v
```

---

## 🐛 Common Issues

| Issue | Solution |
|-------|----------|
| No OpenAI key | Add to `.env` file |
| Import errors | `pip install -r requirements.txt` |
| Port in use | Kill Streamlit: `Ctrl+C` |
| Rate limit | Wait or upgrade OpenAI plan |
| Model not found | Check API key access to model |

---

## 💡 Pro Tips

1. **Start with 7 days** for testing
2. **Use GPT-3.5** to save costs during development
3. **Check logs** in terminal for debugging
4. **Save good plans** (copy/paste for now)
5. **Experiment** with different constraints

---

## 🔧 Customization

### Change default calories
Edit `src/core/constants.py`:
```python
DEFAULT_BREAKFAST_CALORIES = 400
DEFAULT_LUNCH_CALORIES = 600
DEFAULT_DINNER_CALORIES = 500
```

### Add new diet type
Edit `src/core/constants.py`:
```python
DIET_TYPES = ["Vegetarian", "Non-Vegetarian", "Eggetarian", "Vegan", "Pescatarian"]
```

### Modify temperature
Edit `src/core/config.py`:
```python
TEMPERATURE = 0.7  # Higher = more creative
```

### Change model
Edit `.env`:
```
OPENAI_MODEL=gpt-4o  # Latest model
```

---

## 📊 Cost Estimation

| Plan | Model | ~Cost |
|------|-------|-------|
| 7-day | GPT-4 Turbo | $0.08 |
| 7-day | GPT-3.5 | $0.003 |
| 30-day | GPT-4 Turbo | $0.30 |
| 30-day | GPT-3.5 | $0.01 |

---

## 🎯 State Management

```python
# Access state in nodes
def my_node(state: LifestyleCoachState):
    user_inputs = state.get("user_inputs")
    workout_profile = state.get("workout_profile")
    
    # Process...
    
    # Return updates
    return {
        "new_field": value,
        "messages": [{"role": "system", "content": "..."}]
    }
```

---

## 🔄 Adding New Node

1. Create in `src/graphs/nodes/my_node.py`:
```python
def my_node(state: LifestyleCoachState):
    # Process
    return {"field": value}
```

2. Add to `main_graph.py`:
```python
workflow.add_node("my_node", my_node)
workflow.add_edge("previous_node", "my_node")
workflow.add_edge("my_node", "next_node")
```

---

## 📚 Documentation

- **README.md**: Quick start
- **PROJECT_GUIDE.md**: Full architecture
- **CONFIGURATION.md**: API setup
- **ARCHITECTURE.md**: Visual diagrams
- **COMPLETION_SUMMARY.md**: What's included
- **This file**: Quick reference

---

## 🆘 Getting Help

1. Check error message in terminal
2. Review relevant doc file above
3. Check OpenAI dashboard for API issues
4. Review code comments (well documented!)
5. Test with simpler inputs first

---

## ✅ Pre-Flight Checklist

Before generating a plan:
- [ ] `.env` file exists
- [ ] `OPENAI_API_KEY` is set
- [ ] Dependencies installed
- [ ] Streamlit app running
- [ ] Form filled out
- [ ] Ready to generate!

---

**Bookmark this page for quick reference! 🔖**
