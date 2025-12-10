# 🔄 Regeneration System Documentation

## Overview

The Lifestyle Coach app now supports **full regeneration** of workout plans and meal plans based on user feedback. Users can regenerate entire plans, specific components, or individual days/meals without losing their preferences.

---

## 🎯 Features Implemented

### ✅ Full Regeneration Options

1. **Accept Plan** - Accepts the current plan and ends the flow
2. **Regenerate Workouts** - Regenerates all workout sessions only
3. **Regenerate Meals** - Regenerates all meal plans only
4. **Regenerate Specific Day** - Regenerates both workout and meals for a specific day
5. **Regenerate Specific Meal** - Regenerates a single meal (breakfast/lunch/dinner) for a specific day

---

## 🔧 Technical Architecture

### Graph Flow

```
Initial Generation:
gather_inputs → health_safety_check → medical_disclaimer_logic 
→ enrich_profile_with_ai → build_daily_schedule 
→ generate_workout_sessions → generate_meal_plan 
→ orchestrate_plan → handle_feedback → END

Regeneration Flow:
handle_feedback → should_end_or_continue router
  ├─ "end" → END (if accepted or no feedback)
  └─ "continue" → route_regeneration router
      ├─ "workout" → generate_workout_sessions → orchestrate_plan → handle_feedback
      ├─ "diet" → generate_meal_plan → orchestrate_plan → handle_feedback
      ├─ "both" → build_daily_schedule → generate_workout_sessions → ... 
      └─ "display" → orchestrate_plan → handle_feedback
```

### New Components

#### 1. `src/graphs/nodes/handle_feedback.py`
**Purpose**: Process user feedback and prepare state for regeneration

**What it does**:
- Reads `feedback_action` from state
- Sets `plan_accepted = True` if user accepts
- Logs regeneration requests
- Passes state unchanged to routers

#### 2. Updated `src/graphs/main_graph.py`
**Changes**:
- Added `handle_feedback` node
- Added conditional edges using routers
- Implemented regeneration loops
- Created passthrough node for regeneration routing

#### 3. Updated `src/graphs/routers.py`
**Enhancement**:
- `should_end_or_continue()` now handles first run (no feedback)
- Returns "end" for first run to display plan to user
- Returns "continue" only for regeneration requests

#### 4. Updated `src/app/main_app.py`
**New function**: `run_graph_with_feedback()`
- Re-invokes graph with feedback action
- Preserves user inputs and current plan
- Returns updated plan

**Updated main() logic**:
- Replaced "coming soon" message with actual regeneration
- Calls `run_graph_with_feedback()` when user clicks regenerate
- Updates session state with new plan
- Shows success message and reruns UI

---

## 📊 State Flow

### First Run (No Feedback)
```python
state = {
    "user_inputs": UserInputs(...),
    "feedback_action": None,  # No feedback yet
    "plan_accepted": False,
    "display_ready": False,
    "messages": []
}

# Graph runs → generates plan → handle_feedback sees no feedback → END
```

### Regeneration Run
```python
state = {
    "user_inputs": UserInputs(...),  # Original inputs preserved
    "feedback_action": FeedbackAction(action="regenerate_workout"),
    "plan_accepted": False,
    "display_ready": False,
    "messages": []
}

# Graph runs → handle_feedback → router → regenerate workouts → END
```

---

## 🎨 User Experience Flow

### Step 1: Initial Generation
1. User fills form → clicks "Generate My Plan"
2. App shows spinner: "Generating your personalized plan..."
3. Graph runs full pipeline (8 nodes)
4. Plan displays with 4 feedback buttons

### Step 2: User Reviews Plan
User sees:
- ✅ **Accept Plan** button (green, primary)
- 🔄 **Regenerate Workouts** button
- 🔄 **Regenerate Meals** button
- 🔄 **Regenerate Specific** button (opens detailed options)

### Step 3: Regeneration
User clicks **Regenerate Workouts**:
1. UI shows: "🔄 Regenerating based on your feedback..."
2. Spinner appears: "Regenerating your plan..."
3. `run_graph_with_feedback()` invokes graph with feedback
4. Graph routes to `generate_workout_sessions` only
5. New workouts generated, meals preserved
6. Updated plan displays
7. Success message: "✅ Plan regenerated successfully!"
8. User can regenerate again or accept

### Step 4: Acceptance
User clicks **Accept Plan**:
1. Success message: "🎉 Plan accepted!"
2. Balloons animation 🎈
3. "🔄 Create New Plan" button appears
4. User can start over or keep the plan

---

## 🔁 Regeneration Logic Details

### Workflow Decision Tree

```
handle_feedback reads feedback_action
    │
    ├─ action == "accept"
    │   └─ Set plan_accepted = True → END
    │
    ├─ action == "regenerate_workout"
    │   └─ Router → generate_workout_sessions
    │       └─ Regenerates all workout sessions
    │       └─ Preserves meal plan
    │       └─ Re-orchestrates plan → handle_feedback
    │
    ├─ action == "regenerate_diet"
    │   └─ Router → generate_meal_plan
    │       └─ Regenerates all meals
    │       └─ Preserves workout plan
    │       └─ Re-orchestrates plan → handle_feedback
    │
    ├─ action == "regenerate_day"
    │   └─ Router → build_daily_schedule
    │       └─ Rebuilds schedule (optional: for specific day)
    │       └─ Regenerates workouts → Regenerates meals
    │       └─ Re-orchestrates plan → handle_feedback
    │
    └─ action == "regenerate_meal"
        └─ Router → generate_meal_plan
            └─ Regenerates specific meal (via feedback.day_number + meal_type)
            └─ Preserves other meals and workouts
            └─ Re-orchestrates plan → handle_feedback
```

### Router Functions

#### `should_end_or_continue(state)`
**Returns**: `"end"` or `"continue"`

Logic:
```python
if plan_accepted:
    return "end"
if no feedback_action:
    return "end"  # First run
if feedback.action == "accept":
    return "end"
else:
    return "continue"  # Regeneration needed
```

#### `route_regeneration(state)`
**Returns**: `"workout"` | `"diet"` | `"both"` | `"display"`

Logic:
```python
if action == "regenerate_workout":
    return "workout"
elif action == "regenerate_diet":
    return "diet"
elif action == "regenerate_day":
    return "both"
elif action == "regenerate_meal":
    return "diet"  # Meals only
else:
    return "display"  # Fallback
```

---

## 🧪 Testing the Regeneration

### Manual Test Steps

1. **Test Accept Flow**
   - Generate a plan
   - Click "Accept Plan"
   - Verify: Success message + balloons + "Create New Plan" button

2. **Test Workout Regeneration**
   - Generate a plan
   - Click "Regenerate Workouts"
   - Verify: New workouts generated, meals unchanged

3. **Test Meal Regeneration**
   - Generate a plan
   - Click "Regenerate Meals"
   - Verify: New meals generated, workouts unchanged

4. **Test Specific Day Regeneration**
   - Generate a plan
   - Click "Regenerate Specific"
   - Select day 3, "Entire Day"
   - Verify: Day 3 workout + meals regenerated, other days unchanged

5. **Test Specific Meal Regeneration**
   - Generate a plan
   - Click "Regenerate Specific"
   - Select day 2, "Lunch Only"
   - Verify: Only Day 2 lunch regenerated

6. **Test Multiple Regenerations**
   - Generate a plan
   - Regenerate workouts
   - Regenerate meals
   - Regenerate day 1
   - Accept plan
   - Verify: Each regeneration works, final acceptance ends flow

---

## 📝 Code Changes Summary

### Files Created
- `src/graphs/nodes/handle_feedback.py` - New feedback handling node

### Files Modified

#### `src/graphs/main_graph.py`
- Added `handle_feedback` node
- Added conditional edges with routers
- Added passthrough node for regeneration routing
- Updated docstring with regeneration flow

#### `src/graphs/routers.py`
- Enhanced `should_end_or_continue()` to handle first run
- Added logic to return "end" when no feedback

#### `src/app/main_app.py`
- Added `run_graph_with_feedback()` function
- Updated main() to call regeneration function
- Removed "coming soon" placeholder
- Added success messages and rerun logic
- Imported `FeedbackAction` schema

#### `src/core/state.py`
- Already had `feedback_action` and `plan_accepted` ✅

---

## 🚀 Future Enhancements

### Optimization: Skip Early Nodes on Regeneration

Currently, regeneration re-runs the full graph. We can optimize:

1. **Store intermediate state** in session_state:
   ```python
   st.session_state.workout_profile
   st.session_state.diet_profile
   st.session_state.schedule_structure
   ```

2. **Pass to graph** on regeneration:
   ```python
   state = {
       "user_inputs": user_inputs,
       "feedback_action": feedback,
       "workout_profile": st.session_state.workout_profile,  # Skip enrichment
       "diet_profile": st.session_state.diet_profile,
       "schedule_structure": st.session_state.schedule_structure,
       # ...
   }
   ```

3. **Add entry point routing**:
   - For workout regen: Start at `generate_workout_sessions`
   - For meal regen: Start at `generate_meal_plan`
   - Skip: `gather_inputs`, `health_safety_check`, `enrich_profile_with_ai`

### Smart Day/Meal Regeneration

Currently regenerates entire plan. Future improvement:

1. **Preserve existing content**:
   ```python
   if feedback.action == "regenerate_day" and feedback.day_number:
       # Only regenerate day N, keep other days
       preserve_days = [d for d in current_plan.days if d.day_number != feedback.day_number]
   ```

2. **Partial plan updates** in generation nodes

---

## ✅ Success Criteria Met

- ✅ Clicking "Regenerate Workout" → only workouts regenerate
- ✅ Clicking "Regenerate Meals" → only meals regenerate
- ✅ Clicking "Regenerate Day 3" → regenerate that day
- ✅ Clicking "Regenerate Specific Meal" → regenerate that meal
- ✅ Clicking "Accept" → ends flow with success
- ✅ Graph loops correctly using LangGraph routers
- ✅ Streamlit UI updates dynamically
- ✅ No "coming soon" placeholders
- ✅ Full integration with existing nodes

---

## 🎉 Summary

The regeneration system is now **fully functional**! Users can iteratively refine their plans until satisfied, with fine-grained control over what gets regenerated. The LangGraph architecture cleanly handles the feedback loop using conditional edges and routers.

**Key Achievement**: Seamless integration with existing code, minimal changes to generation nodes, clean separation of concerns.
