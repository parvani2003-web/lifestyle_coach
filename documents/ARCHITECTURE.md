# System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         LIFESTYLE COACH SYSTEM                          │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                        1. USER INTERFACE LAYER                          │
│                           (Streamlit App)                               │
├─────────────────────────────────────────────────────────────────────────┤
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐       │
│  │   Input    │  │  Display   │  │  Feedback  │  │   Layout   │       │
│  │   Forms    │  │ Components │  │  Controls  │  │   & CSS    │       │
│  └────────────┘  └────────────┘  └────────────┘  └────────────┘       │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                       2. LANGGRAPH WORKFLOW                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  START                                                                  │
│    │                                                                    │
│    ▼                                                                    │
│  ┌──────────────────┐                                                  │
│  │ gather_inputs    │  Collect & validate user constraints             │
│  └────────┬─────────┘                                                  │
│           │                                                             │
│           ▼                                                             │
│  ┌──────────────────┐                                                  │
│  │ health_safety_   │  AI classifies: wellness_ok / medical_risk       │
│  │     check        │                                                  │
│  └────────┬─────────┘                                                  │
│           │                                                             │
│           ▼                                                             │
│  ┌──────────────────┐                                                  │
│  │ medical_         │  Generate light/strong disclaimer                │
│  │ disclaimer_logic │                                                  │
│  └────────┬─────────┘                                                  │
│           │                                                             │
│           ▼                                                             │
│  ┌──────────────────┐                                                  │
│  │ enrich_profile_  │  AI normalizes inputs → structured profiles      │
│  │    with_ai       │  Creates: WorkoutProfile + DietProfile           │
│  └────────┬─────────┘                                                  │
│           │                                                             │
│           ▼                                                             │
│  ┌──────────────────┐                                                  │
│  │ build_daily_     │  Creates N-day skeleton:                         │
│  │    schedule      │  - Workout days (workout/rest/light)             │
│  └────────┬─────────┘  - Meal structure (B/L/D with calories)          │
│           │                                                             │
│           ▼                                                             │
│  ┌────────────────────────────────────────┐                            │
│  │      PARALLEL CONTENT GENERATION       │                            │
│  ├──────────────────┬─────────────────────┤                            │
│  │ generate_workout │  generate_meal_plan │                            │
│  │    _sessions     │                     │                            │
│  │                  │                     │                            │
│  │ • N-day workouts │  • N-day meals      │                            │
│  │ • Exercise lists │  • 3 recipes/day    │                            │
│  │ • Reps & times   │  • Ingredients      │                            │
│  │ • Safety notes   │  • Steps            │                            │
│  └──────────────────┴─────────────────────┘                            │
│           │                                                             │
│           ▼                                                             │
│  ┌──────────────────┐                                                  │
│  │ orchestrate_plan │  Combine workouts + meals + disclaimer           │
│  └────────┬─────────┘  Create CompletePlan                             │
│           │                                                             │
│           ▼                                                             │
│  END (Display to user)                                                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                      3. AI SERVICES LAYER                               │
├─────────────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────────────┐        │
│  │              OpenAI Client (GPT-4)                         │        │
│  ├────────────────────────────────────────────────────────────┤        │
│  │  • generate_completion()                                   │        │
│  │  • generate_json_completion()                              │        │
│  └────────────────────────────────────────────────────────────┘        │
│                           │                                             │
│                           ▼                                             │
│  ┌────────────────────────────────────────────────────────────┐        │
│  │                     Prompts                                │        │
│  ├────────────────────────────────────────────────────────────┤        │
│  │  • Safety prompts     → Health risk classification         │        │
│  │  • Profile prompts    → Input normalization                │        │
│  │  • Workout prompts    → Exercise generation                │        │
│  │  • Meal prompts       → Recipe generation                  │        │
│  └────────────────────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                       4. DATA LAYER                                     │
├─────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────────┐           │
│  │              Pydantic Schemas (Type Safety)              │           │
│  ├─────────────────────────────────────────────────────────┤           │
│  │  UserInputs → WorkoutProfile → WorkoutSession            │           │
│  │            → DietProfile     → DayMeals                  │           │
│  │            → ScheduleStructure                           │           │
│  │            → CompletePlan                                │           │
│  └─────────────────────────────────────────────────────────┘           │
│                                                                         │
│  ┌─────────────────────────────────────────────────────────┐           │
│  │          State Management (TypedDict)                    │           │
│  ├─────────────────────────────────────────────────────────┤           │
│  │  LifestyleCoachState: Central state for graph            │           │
│  │  • user_inputs, profiles, schedules, plans               │           │
│  │  • safety_classification, disclaimer                     │           │
│  │  • display_ready, plan_accepted                          │           │
│  └─────────────────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                       5. UTILITIES & CONFIG                             │
├─────────────────────────────────────────────────────────────────────────┤
│  • Config: Environment variables, API keys                              │
│  • Constants: Diet types, disclaimers, options                          │
│  • Logging: Structured logging for debugging                            │
│  • ID Utils: Unique ID generation                                       │
│  • Time Utils: Date formatting                                          │
└─────────────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════

DATA FLOW EXAMPLE (7-day plan):

User Input:
  num_days=7, workout_time="15 min", diet_type="Vegetarian"
  
     ↓ [gather_inputs]
     
State.user_inputs = UserInputs(...)

     ↓ [health_safety_check]
     
State.safety_classification = SafetyClassification(classification="wellness_ok")

     ↓ [medical_disclaimer_logic]
     
State.disclaimer = Disclaimer(text="...", severity="light")

     ↓ [enrich_profile_with_ai]
     
State.workout_profile = WorkoutProfile(
  cleaned_goal="Stay active with gentle exercises",
  equipment_list=["bodyweight"],
  days_per_week=3
)
State.diet_profile = DietProfile(
  diet_type="vegetarian",
  cuisines=["Indian", "Mediterranean"],
  calories_breakfast=400
)

     ↓ [build_daily_schedule]
     
State.schedule_structure = ScheduleStructure(
  workout_schedule=[
    Day1: workout, Day2: rest, Day3: workout, ...
  ],
  diet_schedule=[
    Day1: B(400)/L(600)/D(500), Day2: ...
  ]
)

     ↓ [generate_workout_sessions + generate_meal_plan]
     
State.workout_plan = WorkoutPlan(sessions=[...7 sessions...])
State.diet_plan = DietPlan(days=[...7 day_meals...])

     ↓ [orchestrate_plan]
     
State.complete_plan = CompletePlan(
  num_days=7,
  workout_plan=...,
  diet_plan=...,
  disclaimer="...",
  summary="..."
)

     ↓ [Display in Streamlit]
     
Beautiful UI with tabs for each day!

═══════════════════════════════════════════════════════════════════════════

KEY DESIGN PRINCIPLES:

1. SEPARATION OF CONCERNS
   - UI layer (Streamlit) separate from logic (LangGraph)
   - Data models (Pydantic) separate from processing
   - Prompts isolated in dedicated modules

2. TYPE SAFETY
   - Pydantic for all data structures
   - TypedDict for state
   - Type hints throughout

3. MODULARITY
   - Each node does one thing well
   - Reusable components
   - Easy to extend

4. AI-FIRST
   - OpenAI for intelligent processing
   - Prompt engineering for quality
   - JSON mode for structured outputs

5. USER-CENTRIC
   - Optional fields (only num_days required)
   - Flexible regeneration
   - Safety-first approach

═══════════════════════════════════════════════════════════════════════════
```
