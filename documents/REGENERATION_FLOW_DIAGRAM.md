# 🔄 Regeneration Flow Diagram

## Complete Graph Flow with Regeneration

```
┌────────────────────────────────────────────────────────────────────┐
│                    LANGGRAPH REGENERATION FLOW                     │
└────────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════
INITIAL GENERATION (First Run)
═══════════════════════════════════════════════════════════════════════

START
  │
  ▼
┌─────────────────┐
│ gather_inputs   │ ← Read user inputs from UI
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ health_safety   │ ← OpenAI classifies health risk
│     _check      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ medical_        │ ← Generate disclaimer
│ disclaimer_     │
│     logic       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ enrich_profile  │ ← OpenAI creates WorkoutProfile + DietProfile
│    _with_ai     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ build_daily_    │ ← Create N-day skeleton structure
│    schedule     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ generate_       │ ← OpenAI generates N workout sessions
│ workout_        │
│ sessions        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ generate_meal   │ ← OpenAI generates N days × 3 meals
│     _plan       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ orchestrate_    │ ← Combine everything into CompletePlan
│     plan        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ handle_feedback │ ← NEW! Process feedback (first run: none)
└────────┬────────┘
         │
         ▼
     ┌───────┐
     │ROUTER │ should_end_or_continue()
     └───┬───┘
         │
         ├─ No feedback? ────────────────────────┐
         │                                        │
         └─ Has feedback? ───────┐               │
                                  │               │
                                  ▼               ▼
                            "continue"         "end" → END
                                  │                  (Display to user)
                                  ▼
                          ┌────────────┐
                          │   ROUTER   │ route_regeneration()
                          └──────┬─────┘
                                 │
         ┌───────────────────────┼───────────────────────┐
         │                       │                       │
         │                       │                       │
    "workout"                "diet"                  "both"
         │                       │                       │
         ▼                       ▼                       ▼
    ┌─────────┐           ┌─────────┐           ┌─────────┐
    │generate_│           │generate_│           │ build_  │
    │workout_ │           │meal_    │           │ daily_  │
    │sessions │           │plan     │           │schedule │
    └────┬────┘           └────┬────┘           └────┬────┘
         │                     │                     │
         │                     │                     └──→ workouts → meals
         │                     │                               │
         └──────────┬──────────┘                               │
                    │                                          │
                    └──────────────────────────────────────────┘
                                       │
                                       ▼
                             ┌─────────────────┐
                             │ orchestrate_    │
                             │     plan        │
                             └────────┬────────┘
                                      │
                                      ▼
                             ┌─────────────────┐
                             │ handle_feedback │ ← Process new feedback
                             └────────┬────────┘
                                      │
                                      └──→ Loop back to router...

═══════════════════════════════════════════════════════════════════════
REGENERATION FLOWS (After User Feedback)
═══════════════════════════════════════════════════════════════════════

┌────────────────────────────────────────────────────────────────────┐
│ USER CLICKS: "Regenerate Workouts"                                 │
└────────────────────────────────────────────────────────────────────┘

User in UI: Clicks "🔄 Regenerate Workouts"
    │
    ▼
Streamlit: Creates FeedbackAction(action="regenerate_workout")
    │
    ▼
main_app.py: Calls run_graph_with_feedback(plan, inputs, feedback)
    │
    ▼
Graph invoked with:
    state = {
        "feedback_action": FeedbackAction(action="regenerate_workout"),
        "user_inputs": <preserved>,
        ...
    }
    │
    ▼
Graph skips to: handle_feedback (because inputs/profiles already exist)
    │
    ▼
Router: should_end_or_continue() → "continue" (has feedback)
    │
    ▼
Router: route_regeneration() → "workout" (action == regenerate_workout)
    │
    ▼
Execute: generate_workout_sessions
    │
    └─→ OpenAI generates NEW workout sessions
    │   (Meals preserved from previous state)
    ▼
Execute: orchestrate_plan
    │
    └─→ Combines NEW workouts + OLD meals
    ▼
Execute: handle_feedback
    │
    └─→ No new feedback yet
    ▼
Router: should_end_or_continue() → "end" (no new feedback)
    │
    ▼
END → Return to Streamlit
    │
    ▼
main_app.py: Updates st.session_state.current_plan
    │
    ▼
UI: Shows updated plan with NEW workouts, OLD meals ✅


┌────────────────────────────────────────────────────────────────────┐
│ USER CLICKS: "Regenerate Meals"                                    │
└────────────────────────────────────────────────────────────────────┘

Same flow as above, but:
    Router: route_regeneration() → "diet"
        │
        ▼
    Execute: generate_meal_plan
        │
        └─→ OpenAI generates NEW meals
            (Workouts preserved)


┌────────────────────────────────────────────────────────────────────┐
│ USER CLICKS: "Regenerate Day 3"                                    │
└────────────────────────────────────────────────────────────────────┘

Same flow as above, but:
    Router: route_regeneration() → "both"
        │
        ▼
    Execute: build_daily_schedule
        │
        └─→ Rebuild schedule (potentially for specific day)
        │
        ▼
    Execute: generate_workout_sessions
        │
        └─→ Regenerate workouts
        │
        ▼
    Execute: generate_meal_plan
        │
        └─→ Regenerate meals
        │
        ▼
    Result: Day 3 fully regenerated


┌────────────────────────────────────────────────────────────────────┐
│ USER CLICKS: "Accept Plan"                                         │
└────────────────────────────────────────────────────────────────────┘

User in UI: Clicks "✅ Accept Plan"
    │
    ▼
Streamlit: Creates FeedbackAction(action="accept")
    │
    ▼
main_app.py: Detects feedback.action == "accept"
    │
    ▼
Shows: "🎉 Plan accepted!" + balloons
    │
    ▼
Shows: "🔄 Create New Plan" button
    │
    ▼
END (No graph invocation needed)


═══════════════════════════════════════════════════════════════════════
ROUTER LOGIC DETAILS
═══════════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────────────┐
│ ROUTER 1: should_end_or_continue(state)                        │
└─────────────────────────────────────────────────────────────────┘

Input: LifestyleCoachState
Output: "end" | "continue"

Logic:
    if state["plan_accepted"] == True:
        return "end"
    
    if state["feedback_action"] is None:
        return "end"  # First run, show to user
    
    if state["feedback_action"].action == "accept":
        return "end"
    
    return "continue"  # Has regeneration request

Examples:
    feedback_action = None              → "end"    (first generation)
    feedback_action.action = "accept"   → "end"    (user accepts)
    plan_accepted = True                → "end"    (already accepted)
    feedback_action.action = "regen_*"  → "continue" (regenerate)


┌─────────────────────────────────────────────────────────────────┐
│ ROUTER 2: route_regeneration(state)                            │
└─────────────────────────────────────────────────────────────────┘

Input: LifestyleCoachState
Output: "workout" | "diet" | "both" | "display"

Logic:
    feedback = state["feedback_action"]
    
    if feedback is None:
        return "display"
    
    action = feedback.action
    
    if action == "regenerate_workout":
        return "workout"
    
    if action == "regenerate_diet":
        return "diet"
    
    if action == "regenerate_meal":
        return "diet"  # Single meal = diet regeneration
    
    if action == "regenerate_day":
        return "both"  # Entire day = both workout + meals
    
    return "display"  # Fallback

Routing Map:
    "workout" → generate_workout_sessions → orchestrate_plan
    "diet"    → generate_meal_plan → orchestrate_plan
    "both"    → build_daily_schedule → workouts → meals → orchestrate
    "display" → orchestrate_plan


═══════════════════════════════════════════════════════════════════════
STREAMLIT UI INTEGRATION
═══════════════════════════════════════════════════════════════════════

File: src/app/main_app.py

┌─────────────────────────────────────────────────────────────────┐
│ FUNCTION: run_graph_with_feedback()                            │
└─────────────────────────────────────────────────────────────────┘

def run_graph_with_feedback(
    current_plan: CompletePlan,
    user_inputs: UserInputs,
    feedback: FeedbackAction
) -> Optional[CompletePlan]:
    
    # Build state with feedback
    state = {
        "user_inputs": user_inputs,
        "feedback_action": feedback,  # 🔑 KEY!
        "display_ready": False,
        "plan_accepted": False,
        "messages": []
    }
    
    # Invoke graph
    result = graph.invoke(state)
    
    # Extract updated plan
    return result.get("complete_plan")


┌─────────────────────────────────────────────────────────────────┐
│ MAIN() LOGIC FLOW                                              │
└─────────────────────────────────────────────────────────────────┘

if plan_generated:
    # Show existing plan
    display_complete_plan(current_plan)
    
    # Get feedback from user
    feedback = render_feedback_options()
    
    if feedback:
        if feedback.action == "accept":
            # Acceptance flow
            st.success("🎉 Plan accepted!")
            st.balloons()
            
        else:
            # Regeneration flow
            with st.spinner("Regenerating..."):
                updated_plan = run_graph_with_feedback(
                    current_plan,
                    user_inputs,
                    feedback
                )
                
                if updated_plan:
                    st.session_state.current_plan = updated_plan
                    st.success("✅ Plan regenerated!")
                    st.rerun()

else:
    # Initial generation
    user_inputs = render_input_form()
    
    if user_inputs:
        with st.spinner("Generating..."):
            plan = run_graph_with_inputs(user_inputs)
            
            if plan:
                st.session_state.current_plan = plan
                st.session_state.plan_generated = True
                st.rerun()


═══════════════════════════════════════════════════════════════════════
SUMMARY
═══════════════════════════════════════════════════════════════════════

✅ Initial generation: 8 nodes, ends at handle_feedback → END
✅ User sees plan: 4 regeneration buttons + 1 accept button
✅ Regenerate workout: Loops to generate_workout_sessions only
✅ Regenerate meals: Loops to generate_meal_plan only
✅ Regenerate day: Loops to build_daily_schedule → both generators
✅ Accept plan: Sets plan_accepted = True, ends with balloons
✅ Multiple regenerations: User can regenerate repeatedly until satisfied
✅ Clean routing: Two routers handle all conditional logic
✅ State preserved: User inputs and profiles maintained across regenerations

🎉 FULLY FUNCTIONAL REGENERATION SYSTEM! 🎉
```
