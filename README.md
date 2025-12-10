# 🏋️ Constraint-Based Lifestyle Coach

A hyper-personalized N-day workout and diet planner powered by **LangGraph** and **OpenAI**.

## ✨ Features

- 🎯 **Constraint-Based Planning**: Specify your preferences, constraints, and goals
- 📅 **N-Day Plans**: Generate plans for 7, 15, 30 days or custom duration
- 🏋️ **Smart Workout Planning**: Respects equipment, time, injuries, and experience level
- 🍽️ **Personalized Meal Plans**: 3 meals/day with calorie targets, diet preferences, and allergies
- 🔄 **Selective Regeneration**: Regenerate entire plans, single days, or individual meals
- ⚕️ **Safety First**: AI-powered health risk detection with appropriate disclaimers

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment

```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your OPENAI_API_KEY
# Get your key from: https://platform.openai.com/api-keys
```

### 3. Run the App

```bash
# Option 1: Direct command
streamlit run src/app/main_app.py

# Option 2: Using setup script
python run.py

# Option 3: Windows batch file
start.bat
```

**Note:** Virtual environment (venv) is optional but recommended for best practices.

## 📋 How It Works

### User Flow

1. **Open the Streamlit app**
2. **Fill in your constraints**:
   - Number of days (N)
   - Workout preferences (time, equipment, injuries, experience)
   - Diet preferences (type, allergies, cuisine, calories per meal)
3. **Generate your plan**
4. **Review and refine**: Regenerate specific parts as needed
5. **Accept** when satisfied ✅

### System Flow (LangGraph)

```
gatherInputs
    ↓
health_safety_check
    ↓
medical_disclaimer_logic
    ↓
enrichProfileWithAI
    ↓
buildDailySchedule
    ↓
    ├─→ workoutPlanningSubgraph (N days)
    └─→ mealPlanningSubgraph (N days)
    ↓
orchestratePlan
    ↓
display_in_streamlit
    ↓
get_feedback → [loop or END]
```

## 🏗️ Architecture

- **LangGraph**: Orchestrates the multi-step planning workflow
- **OpenAI GPT-4**: Powers profile enrichment and content generation
- **Streamlit**: Interactive user interface
- **Pydantic**: Type-safe schemas and validation

## 📁 Project Structure

```
src/
├── app/              # Streamlit UI
├── core/             # Schemas, state, config
├── graphs/           # LangGraph workflows
├── services/         # OpenAI client and prompts
├── utils/            # Utilities
└── tests/            # Test suite
```

## 🧪 Testing

```bash
pytest src/tests/
```

## 📝 License

MIT

## ⚠️ Disclaimer

This app provides general wellness guidance only. It is NOT medical advice. 
Consult healthcare professionals before starting any new fitness or diet program.
