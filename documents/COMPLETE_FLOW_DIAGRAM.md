# 📊 Complete System Flow Diagram

## File-to-File Navigation Map

This document shows exactly how data flows through every file in the system, from user interaction to final output.

---

## 🎯 USER-SIDE FLOW (What the User Sees)

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER JOURNEY MAP                              │
└─────────────────────────────────────────────────────────────────┘

Step 1: User Opens App
├─ Browser → http://localhost:8501
└─ Streamlit loads → src/app/main_app.py

Step 2: User Sees Input Form
├─ main_app.py calls render_input_form()
├─ File: src/app/ui/forms.py
└─ Functions called:
    ├─ render_plan_duration_section() → Shows "7/15/30 days" selector
    ├─ render_workout_constraints() → Shows workout inputs
    ├─ render_diet_constraints() → Shows diet inputs
    └─ render_additional_notes() → Shows notes field

Step 3: User Fills Form
├─ User enters:
│   ├─ num_days: 7
│   ├─ workout_time_per_day: "15 minutes"
│   ├─ diet_type: "Vegetarian"
│   ├─ calories_breakfast: 400
│   ├─ calories_lunch: 600
│   └─ calories_dinner: 500
└─ Clicks "Generate My Plan" button

Step 4: System Processes (Loading Spinner Shows)
├─ User sees: "🔮 Generating your personalized plan..."
└─ Behind scenes: LangGraph workflow running (see backend flow below)

Step 5: User Sees Generated Plan
├─ main_app.py calls display_complete_plan(plan)
├─ File: src/app/ui/display.py
└─ Functions called:
    ├─ display_summary(plan.summary)
    ├─ display_disclaimer(plan.disclaimer)
    ├─ For each day 1-7:
    │   ├─ display_workout_session(workout)
    │   └─ display_day_meals(meals)
    │       ├─ display_meal(breakfast, "breakfast")
    │       ├─ display_meal(lunch, "lunch")
    │       └─ display_meal(dinner, "dinner")

Step 6: User Gives Feedback
├─ main_app.py calls render_feedback_options()
├─ File: src/app/ui/display.py
└─ User choices:
    ├─ ✅ Accept Plan → Plan accepted, show balloons!
    ├─ 🔄 Regenerate Workouts → Loop back to workout generation
    ├─ 🔄 Regenerate Meals → Loop back to meal generation
    ├─ 🔄 Regenerate Day X → Regenerate specific day
    └─ 🔄 Regenerate Meal → Regenerate specific meal

Step 7: Accept or Regenerate
├─ If Accept → Show success message + option to create new plan
└─ If Regenerate → Loop back to Step 4 with new generation
```

---

## 🔧 BACKEND FLOW (Complete File-to-File Map)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    BACKEND EXECUTION FLOW                                │
│                  (Every File & Function Call)                            │
└─────────────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════
PHASE 0: APP STARTUP
═══════════════════════════════════════════════════════════════════════════

📄 File: src/app/main_app.py
├─ Function: main()
├─ Calls:
│   ├─ configure_page()              → src/app/ui/layout.py
│   ├─ apply_custom_css()            → src/app/ui/layout.py
│   ├─ initialize_session_state()    → src/app/ui/layout.py
│   └─ Config.validate()             → src/core/config.py
│
└─ Loads:
    ├─ src/core/config.py            → Environment variables, API keys
    ├─ src/core/constants.py         → Diet types, disclaimers, options
    └─ .env file                     → OPENAI_API_KEY, OPENAI_MODEL

═══════════════════════════════════════════════════════════════════════════
PHASE 1: INPUT COLLECTION
═══════════════════════════════════════════════════════════════════════════

📄 File: src/app/main_app.py
├─ Calls: render_input_form()
│
📄 File: src/app/ui/forms.py
├─ Function: render_input_form()
├─ Returns: UserInputs object
│
📄 File: src/core/schemas.py
├─ Class: UserInputs (Pydantic model)
├─ Fields:
│   ├─ num_days: int
│   ├─ workout_time_per_day: Optional[str]
│   ├─ workout_days_per_week: Optional[int]
│   ├─ equipment: Optional[str]
│   ├─ injuries: Optional[str]
│   ├─ experience_level: Optional[str]
│   ├─ fitness_goal: Optional[str]
│   ├─ diet_type: Optional[str]
│   ├─ allergies: Optional[str]
│   ├─ cuisine_preferences: Optional[str]
│   ├─ time_per_meal: Optional[str]
│   ├─ calories_breakfast: Optional[int]
│   ├─ calories_lunch: Optional[int]
│   ├─ calories_dinner: Optional[int]
│   └─ additional_notes: Optional[str]
│
└─ Stored in: st.session_state.user_inputs

═══════════════════════════════════════════════════════════════════════════
PHASE 2: GRAPH EXECUTION STARTS
═══════════════════════════════════════════════════════════════════════════

📄 File: src/app/main_app.py
├─ Function: run_graph_with_inputs(user_inputs)
├─ Creates initial_state with user_inputs
│
📄 File: src/graphs/main_graph.py
├─ graph.invoke(initial_state)
├─ Graph Structure:
│   ├─ Node 1: gather_inputs
│   ├─ Node 2: health_safety_check
│   ├─ Node 3: medical_disclaimer_logic
│   ├─ Node 4: enrich_profile_with_ai
│   ├─ Node 5: build_daily_schedule
│   ├─ Node 6: generate_workout_sessions
│   ├─ Node 7: generate_meal_plan
│   └─ Node 8: orchestrate_plan
│
📄 File: src/core/state.py
├─ TypedDict: LifestyleCoachState
└─ State flows through all nodes

═══════════════════════════════════════════════════════════════════════════
NODE 1: GATHER INPUTS
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/inputs.py
├─ Function: gather_inputs(state)
├─ Reads: state["user_inputs"]
├─ Validates: UserInputs object
│
📄 File: src/utils/logging_utils.py
├─ log_node_entry("gather_inputs")
├─ log_node_exit("gather_inputs", updates)
│
Returns:
└─ Updates state with validated user_inputs

State Now Contains:
├─ user_inputs: UserInputs ✅
└─ messages: [{"role": "system", "content": "Inputs gathered..."}]

═══════════════════════════════════════════════════════════════════════════
NODE 2: HEALTH SAFETY CHECK
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/safety.py
├─ Function: health_safety_check(state)
├─ Reads: state["user_inputs"]
│
Creates Prompt:
📄 File: src/services/prompts/safety_prompts.py
├─ SAFETY_CHECK_SYSTEM_PROMPT
└─ create_safety_check_prompt(user_inputs)

Calls OpenAI:
📄 File: src/services/openai_client.py
├─ Class: OpenAIClient
├─ Method: generate_json_completion()
│   ├─ system_prompt: Safety check instructions
│   ├─ user_prompt: User's inputs to analyze
│   └─ Uses model from: src/core/config.py → OPENAI_MODEL
│
OpenAI API Call:
├─ POST https://api.openai.com/v1/chat/completions
├─ Model: gpt-3.5-turbo (from .env)
├─ Response format: JSON
│
Returns JSON:
{
  "classification": "wellness_ok" or "medical_risk",
  "reasoning": "...",
  "concerns": [...]
}

Parses Response:
📄 File: src/core/schemas.py
├─ Class: SafetyClassification
├─ Fields:
│   ├─ classification: Literal["wellness_ok", "medical_risk"]
│   ├─ reasoning: str
│   └─ concerns: List[str]

Returns:
└─ Updates state with safety_classification

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
└─ messages: [...previous, new message]

═══════════════════════════════════════════════════════════════════════════
NODE 3: MEDICAL DISCLAIMER LOGIC
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/feedback.py
├─ Function: medical_disclaimer_logic(state)
├─ Reads: state["safety_classification"]
│
📄 File: src/core/constants.py
├─ If medical_risk → STRONG_DISCLAIMER
├─ If wellness_ok → LIGHT_DISCLAIMER
│
📄 File: src/core/schemas.py
├─ Class: Disclaimer
├─ Fields:
│   ├─ text: str
│   └─ severity: Literal["light", "strong"]

Returns:
└─ Updates state with disclaimer

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
├─ disclaimer: Disclaimer ✅
└─ messages: [...]

═══════════════════════════════════════════════════════════════════════════
NODE 4: ENRICH PROFILE WITH AI
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/profile.py
├─ Function: enrich_profile_with_ai(state)
├─ Reads: state["user_inputs"]
│
Creates Prompt:
📄 File: src/services/prompts/profile_prompts.py
├─ ENRICH_PROFILE_SYSTEM_PROMPT
└─ create_workout_profile_prompt(user_inputs, num_days)

Calls OpenAI:
📄 File: src/services/openai_client.py
├─ generate_json_completion()
├─ OpenAI processes messy inputs → structured profiles
│
Returns JSON:
{
  "workout_profile": {
    "cleaned_goal": "...",
    "equipment_list": ["..."],
    "movement_preferences": ["..."],
    "time_budget_per_day": "...",
    "experience_level": "...",
    "days_per_week": 3,
    "num_days": 7
  },
  "diet_profile": {
    "diet_type": "vegetarian",
    "allergies": ["..."],
    "cuisines": ["..."],
    "time_per_meal": "...",
    "calories_breakfast": 400,
    "calories_lunch": 600,
    "calories_dinner": 500,
    "health_focus": "...",
    "num_days": 7
  }
}

Parses Response:
📄 File: src/core/schemas.py
├─ Class: WorkoutProfile
└─ Class: DietProfile

Returns:
└─ Updates state with workout_profile & diet_profile

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
├─ disclaimer: Disclaimer ✅
├─ workout_profile: WorkoutProfile ✅
├─ diet_profile: DietProfile ✅
└─ messages: [...]

═══════════════════════════════════════════════════════════════════════════
NODE 5: BUILD DAILY SCHEDULE
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/schedule.py
├─ Function: build_daily_schedule(state)
├─ Reads: 
│   ├─ state["workout_profile"]
│   └─ state["diet_profile"]
│
Creates Prompt:
📄 File: src/services/prompts/workout_prompts.py
└─ create_schedule_structure_prompt(workout_profile, diet_profile)

Calls OpenAI:
📄 File: src/services/openai_client.py
├─ generate_json_completion()
├─ OpenAI creates day-by-day skeleton
│
Returns JSON:
{
  "workout_schedule": [
    {
      "day_number": 1,
      "session_type": "workout",
      "duration": "15 min",
      "category": "low-impact full body"
    },
    {
      "day_number": 2,
      "session_type": "rest",
      "duration": null,
      "category": null
    },
    ... (for all 7 days)
  ],
  "diet_schedule": [
    {
      "day_number": 1,
      "breakfast_calories": 400,
      "lunch_calories": 600,
      "dinner_calories": 500
    },
    ... (for all 7 days)
  ]
}

Parses Response:
📄 File: src/core/schemas.py
├─ Class: ScheduleStructure
├─ Class: WorkoutDaySchedule (for each day)
└─ Class: DietDaySchedule (for each day)

Returns:
└─ Updates state with schedule_structure

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
├─ disclaimer: Disclaimer ✅
├─ workout_profile: WorkoutProfile ✅
├─ diet_profile: DietProfile ✅
├─ schedule_structure: ScheduleStructure ✅
└─ messages: [...]

═══════════════════════════════════════════════════════════════════════════
NODE 6: GENERATE WORKOUT SESSIONS (FOR ALL 7 DAYS)
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/workouts.py
├─ Function: generate_workout_sessions(state)
├─ Reads:
│   ├─ state["workout_profile"]
│   └─ state["schedule_structure"].workout_schedule
│
For Each Day (1-7):
│
├─ Creates Prompt for Day N:
│   📄 File: src/services/prompts/workout_prompts.py
│   └─ create_workout_session_prompt(day_schedule, workout_profile)
│
├─ Calls OpenAI:
│   📄 File: src/services/openai_client.py
│   ├─ generate_json_completion()
│   ├─ OpenAI generates detailed workout
│   │
│   Returns JSON:
│   {
│     "day_number": 1,
│     "title": "15-min Low-Impact Full Body Flow",
│     "exercises": [
│       {
│         "name": "Gentle Warm-up March",
│         "reps_or_time": "2 minutes",
│         "notes": "Light, controlled movement"
│       },
│       {
│         "name": "Bodyweight Squats",
│         "reps_or_time": "10 reps",
│         "notes": "Focus on form, modify depth as needed"
│       },
│       ... (5-8 exercises total)
│     ],
│     "duration": "15 min",
│     "notes": "Rest as needed, listen to your body"
│   }
│
└─ Parses Response:
    📄 File: src/core/schemas.py
    ├─ Class: WorkoutSession
    └─ Class: Exercise (for each exercise)

After All 7 Days:
📄 File: src/core/schemas.py
├─ Class: WorkoutPlan
└─ Contains: List[WorkoutSession] (7 sessions)

Returns:
└─ Updates state with workout_plan

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
├─ disclaimer: Disclaimer ✅
├─ workout_profile: WorkoutProfile ✅
├─ diet_profile: DietProfile ✅
├─ schedule_structure: ScheduleStructure ✅
├─ workout_plan: WorkoutPlan ✅
└─ messages: [...]

═══════════════════════════════════════════════════════════════════════════
NODE 7: GENERATE MEAL PLAN (FOR ALL 7 DAYS)
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/meals.py
├─ Function: generate_meal_plan(state)
├─ Reads:
│   ├─ state["diet_profile"]
│   └─ state["schedule_structure"].diet_schedule
│
For Each Day (1-7):
│
├─ Creates Prompt for Day N:
│   📄 File: src/services/prompts/meal_prompts.py
│   └─ create_day_meals_prompt(day_number, day_schedule, diet_profile)
│
├─ Calls OpenAI:
│   📄 File: src/services/openai_client.py
│   ├─ generate_json_completion()
│   ├─ OpenAI generates 3 meals (breakfast, lunch, dinner)
│   │
│   Returns JSON:
│   {
│     "day_number": 1,
│     "breakfast": {
│       "name": "Veggie Omelette with Whole Grain Toast",
│       "ingredients": [
│         "2 eggs",
│         "1/4 cup bell peppers, diced",
│         "2 slices whole grain bread",
│         ...
│       ],
│       "steps": [
│         "Beat eggs in a bowl",
│         "Heat pan and add vegetables",
│         ...
│       ],
│       "estimated_calories": 400,
│       "cuisine": "American",
│       "prep_time": "15 minutes"
│     },
│     "lunch": {
│       "name": "Mediterranean Quinoa Bowl",
│       "ingredients": [...],
│       "steps": [...],
│       "estimated_calories": 600,
│       "cuisine": "Mediterranean",
│       "prep_time": "20 minutes"
│     },
│     "dinner": {
│       "name": "Vegetarian Stir-Fry with Brown Rice",
│       "ingredients": [...],
│       "steps": [...],
│       "estimated_calories": 500,
│       "cuisine": "Asian",
│       "prep_time": "20 minutes"
│     }
│   }
│
└─ Parses Response:
    📄 File: src/core/schemas.py
    ├─ Class: DayMeals
    └─ Class: Recipe (for breakfast, lunch, dinner)

After All 7 Days:
📄 File: src/core/schemas.py
├─ Class: DietPlan
└─ Contains: List[DayMeals] (7 days × 3 meals = 21 recipes)

Returns:
└─ Updates state with diet_plan

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
├─ disclaimer: Disclaimer ✅
├─ workout_profile: WorkoutProfile ✅
├─ diet_profile: DietProfile ✅
├─ schedule_structure: ScheduleStructure ✅
├─ workout_plan: WorkoutPlan ✅
├─ diet_plan: DietPlan ✅
└─ messages: [...]

═══════════════════════════════════════════════════════════════════════════
NODE 8: ORCHESTRATE PLAN
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/nodes/orchestration.py
├─ Function: orchestrate_plan(state)
├─ Reads:
│   ├─ state["workout_plan"]
│   ├─ state["diet_plan"]
│   ├─ state["disclaimer"]
│   └─ state["user_inputs"]
│
Combines Everything:
├─ Creates summary text
├─ Counts workout days, meals, etc.
│
📄 File: src/core/schemas.py
├─ Class: CompletePlan
├─ Fields:
│   ├─ num_days: int (7)
│   ├─ workout_plan: WorkoutPlan (7 sessions)
│   ├─ diet_plan: DietPlan (21 meals)
│   ├─ disclaimer: str
│   └─ summary: str

Returns:
└─ Updates state with complete_plan & display_ready=True

State Now Contains:
├─ user_inputs: UserInputs ✅
├─ safety_classification: SafetyClassification ✅
├─ disclaimer: Disclaimer ✅
├─ workout_profile: WorkoutProfile ✅
├─ diet_profile: DietProfile ✅
├─ schedule_structure: ScheduleStructure ✅
├─ workout_plan: WorkoutPlan ✅
├─ diet_plan: DietPlan ✅
├─ complete_plan: CompletePlan ✅
├─ display_ready: True ✅
└─ messages: [...]

═══════════════════════════════════════════════════════════════════════════
PHASE 3: DISPLAY RESULTS
═══════════════════════════════════════════════════════════════════════════

📄 File: src/graphs/main_graph.py
└─ graph.invoke() returns final state

📄 File: src/app/main_app.py
├─ Extracts: complete_plan = result["complete_plan"]
├─ Stores: st.session_state.current_plan = complete_plan
├─ Sets: st.session_state.plan_generated = True
└─ Calls: st.rerun()

After Rerun:
📄 File: src/app/main_app.py
├─ Detects: st.session_state.plan_generated == True
└─ Calls: display_complete_plan(st.session_state.current_plan)

📄 File: src/app/ui/display.py
├─ Function: display_complete_plan(plan)
├─ Displays:
│   ├─ display_summary(plan.summary)
│   ├─ display_disclaimer(plan.disclaimer)
│   ├─ Creates tabs for Day 1-7
│   │
│   └─ For each day:
│       ├─ display_workout_session(workout_session, day_number)
│       │   └─ Shows: title, duration, exercises, notes
│       │
│       └─ display_day_meals(day_meals)
│           ├─ display_meal(breakfast, "breakfast")
│           ├─ display_meal(lunch, "lunch")
│           └─ display_meal(dinner, "dinner")
│               └─ Each shows: name, ingredients, steps, calories

═══════════════════════════════════════════════════════════════════════════
PHASE 4: USER FEEDBACK
═══════════════════════════════════════════════════════════════════════════

📄 File: src/app/ui/display.py
├─ Function: render_feedback_options()
├─ Shows buttons:
│   ├─ ✅ Accept Plan
│   ├─ 🔄 Regenerate Workouts
│   ├─ 🔄 Regenerate Meals
│   └─ 🔄 Regenerate Specific

User Clicks:
├─ Accept → Creates FeedbackAction(action="accept")
└─ Regenerate → Creates FeedbackAction with appropriate action

📄 File: src/core/schemas.py
├─ Class: FeedbackAction
├─ Fields:
│   ├─ action: Literal["accept", "regenerate_workout", "regenerate_diet", ...]
│   ├─ day_number: Optional[int]
│   └─ meal_type: Optional[Literal["breakfast", "lunch", "dinner"]]

If Accept:
├─ Show success message
├─ Show balloons
└─ Option to create new plan

If Regenerate:
└─ Loop back to appropriate node (not yet implemented)

═══════════════════════════════════════════════════════════════════════════
```

---

## 📁 COMPLETE FILE DEPENDENCY MAP

```
┌─────────────────────────────────────────────────────────────────┐
│              FILE IMPORT HIERARCHY                               │
└─────────────────────────────────────────────────────────────────┘

ENTRY POINT:
src/app/main_app.py
├─ Imports from:
│   ├─ src/core/schemas.py (UserInputs, CompletePlan)
│   ├─ src/core/config.py (Config)
│   ├─ src/graphs/main_graph.py (graph)
│   ├─ src/app/ui/layout.py (configure_page, etc.)
│   ├─ src/app/ui/forms.py (render_input_form)
│   ├─ src/app/ui/display.py (display_complete_plan, etc.)
│   └─ src/utils/logging_utils.py (setup_logger)

src/graphs/main_graph.py
├─ Imports from:
│   ├─ src/core/state.py (LifestyleCoachState)
│   ├─ src/graphs/nodes/inputs.py (gather_inputs)
│   ├─ src/graphs/nodes/safety.py (health_safety_check)
│   ├─ src/graphs/nodes/feedback.py (medical_disclaimer_logic)
│   ├─ src/graphs/nodes/profile.py (enrich_profile_with_ai)
│   ├─ src/graphs/nodes/schedule.py (build_daily_schedule)
│   ├─ src/graphs/nodes/workouts.py (generate_workout_sessions)
│   ├─ src/graphs/nodes/meals.py (generate_meal_plan)
│   ├─ src/graphs/nodes/orchestration.py (orchestrate_plan)
│   └─ src/utils/logging_utils.py (setup_logger)

src/graphs/nodes/safety.py
├─ Imports from:
│   ├─ src/core/state.py (LifestyleCoachState)
│   ├─ src/core/schemas.py (SafetyClassification)
│   ├─ src/services/openai_client.py (openai_client)
│   ├─ src/services/prompts/safety_prompts.py (prompts)
│   └─ src/utils/logging_utils.py (logger)

src/services/openai_client.py
├─ Imports from:
│   ├─ src/core/config.py (Config)
│   └─ src/utils/logging_utils.py (setup_logger)
├─ Uses:
│   └─ .env file (via Config)
│       ├─ OPENAI_API_KEY
│       └─ OPENAI_MODEL

src/core/config.py
├─ Imports from:
│   └─ .env file (via dotenv)
└─ Provides:
    ├─ OPENAI_API_KEY
    ├─ OPENAI_MODEL
    ├─ TEMPERATURE
    └─ MAX_TOKENS

src/core/schemas.py
└─ Defines all Pydantic models (standalone, no imports from src)

src/core/state.py
├─ Imports from:
│   └─ src/core/schemas.py (all schema classes)
└─ Defines:
    └─ LifestyleCoachState (TypedDict)

src/core/constants.py
└─ Defines constants (standalone, no imports)
```

---

## 🔄 DATA TRANSFORMATION JOURNEY

```
User Browser Input
    ↓
HTML Form (Streamlit)
    ↓
src/app/ui/forms.py → Python dict
    ↓
src/core/schemas.py → UserInputs (Pydantic)
    ↓
src/graphs/nodes/inputs.py → Validated in state
    ↓
src/graphs/nodes/safety.py → Send to OpenAI
    ↓
OpenAI API → JSON response
    ↓
src/core/schemas.py → SafetyClassification (Pydantic)
    ↓
src/graphs/nodes/feedback.py → Disclaimer (Pydantic)
    ↓
src/graphs/nodes/profile.py → Send to OpenAI
    ↓
OpenAI API → JSON response
    ↓
src/core/schemas.py → WorkoutProfile + DietProfile (Pydantic)
    ↓
src/graphs/nodes/schedule.py → Send to OpenAI
    ↓
OpenAI API → JSON response
    ↓
src/core/schemas.py → ScheduleStructure (Pydantic)
    ↓
src/graphs/nodes/workouts.py → For each day, send to OpenAI
    ↓
OpenAI API (×7) → 7 JSON responses
    ↓
src/core/schemas.py → WorkoutPlan (Pydantic)
    ↓
src/graphs/nodes/meals.py → For each day, send to OpenAI
    ↓
OpenAI API (×7) → 7 JSON responses
    ↓
src/core/schemas.py → DietPlan (Pydantic)
    ↓
src/graphs/nodes/orchestration.py → Combine everything
    ↓
src/core/schemas.py → CompletePlan (Pydantic)
    ↓
src/app/main_app.py → Extract from state
    ↓
src/app/ui/display.py → Render as HTML
    ↓
Streamlit → Send to browser
    ↓
User sees beautiful plan in browser!
```

---

## 📊 OPENAI API CALL SUMMARY

```
During a 7-day plan generation, OpenAI is called:

Call 1: Safety Classification
├─ File: src/graphs/nodes/safety.py
├─ Prompt: src/services/prompts/safety_prompts.py
├─ Input: User's injuries, health info
└─ Output: SafetyClassification JSON

Call 2: Profile Enrichment
├─ File: src/graphs/nodes/profile.py
├─ Prompt: src/services/prompts/profile_prompts.py
├─ Input: All user inputs
└─ Output: WorkoutProfile + DietProfile JSON

Call 3: Schedule Building
├─ File: src/graphs/nodes/schedule.py
├─ Prompt: src/services/prompts/workout_prompts.py
├─ Input: Both profiles
└─ Output: ScheduleStructure JSON (14 items: 7 workout days + 7 diet days)

Calls 4-10: Workout Sessions (×7)
├─ File: src/graphs/nodes/workouts.py
├─ Prompt: src/services/prompts/workout_prompts.py
├─ Input: Day schedule + workout profile
└─ Output: WorkoutSession JSON (×7 days)

Calls 11-17: Meal Plans (×7)
├─ File: src/graphs/nodes/meals.py
├─ Prompt: src/services/prompts/meal_prompts.py
├─ Input: Day schedule + diet profile
└─ Output: DayMeals JSON (×7 days, each with 3 meals)

TOTAL: 17 OpenAI API calls per 7-day plan
```

---

## 🎯 KEY TAKEAWAYS

1. **Entry Point**: `src/app/main_app.py` - Always starts here
2. **Graph Engine**: `src/graphs/main_graph.py` - Orchestrates 8 nodes
3. **AI Brain**: `src/services/openai_client.py` - Talks to OpenAI
4. **Data Models**: `src/core/schemas.py` - 15+ Pydantic models
5. **State Container**: `src/core/state.py` - Flows through all nodes
6. **Prompts**: `src/services/prompts/` - 4 prompt modules
7. **UI Components**: `src/app/ui/` - 3 UI modules
8. **Configuration**: `src/core/config.py` + `.env` - Settings

**Every piece connects to create an intelligent, personalized planner!** 🎉
