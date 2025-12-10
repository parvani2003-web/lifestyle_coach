# 🚀 Quick Start: Testing Regeneration

## Run the App

```powershell
cd c:\Users\parvani.c\Documents\lifestyle_coach
streamlit run src/app/main_app.py
```

---

## Test Scenarios

### 1️⃣ Basic Flow (2 minutes)
1. Enter `7` days
2. Click "Generate My Plan"
3. Wait for plan to appear
4. Click "✅ Accept Plan"
5. See balloons! 🎈

**Expected**: Success message + balloons + "Create New Plan" button

---

### 2️⃣ Regenerate Workouts (3 minutes)
1. Generate a 7-day plan
2. Look at Day 1 workout (note the exercises)
3. Click "🔄 Regenerate Workouts"
4. Wait ~15-20 seconds
5. Check Day 1 workout again

**Expected**: Different exercises, same meals

---

### 3️⃣ Regenerate Meals (3 minutes)
1. Generate a 7-day plan
2. Look at Day 1 breakfast (note the recipe)
3. Click "🔄 Regenerate Meals"
4. Wait ~20-25 seconds
5. Check Day 1 breakfast again

**Expected**: Different recipe, same workout

---

### 4️⃣ Regenerate Specific Day (4 minutes)
1. Generate a 7-day plan
2. Note Day 3 workout and meals
3. Click "🔄 Regenerate Specific"
4. Enter: Day `3`, Select `Entire Day`
5. Click "Apply Regeneration"
6. Wait ~15-20 seconds
7. Check Day 3

**Expected**: Day 3 changed, other days unchanged

---

### 5️⃣ Regenerate Specific Meal (4 minutes)
1. Generate a 7-day plan
2. Note Day 2 lunch recipe
3. Click "🔄 Regenerate Specific"
4. Enter: Day `2`, Select `Lunch Only`
5. Click "Apply Regeneration"
6. Wait ~10-15 seconds
7. Check Day 2 meals

**Expected**: Only lunch changed, breakfast/dinner same

---

### 6️⃣ Multiple Regenerations (5 minutes)
1. Generate a 7-day plan
2. Click "🔄 Regenerate Workouts" → Wait
3. Click "🔄 Regenerate Meals" → Wait
4. Click "🔄 Regenerate Specific" → Day 1 → Entire Day → Wait
5. Click "✅ Accept Plan"

**Expected**: Each regeneration works, final acceptance succeeds

---

## Quick Debug

### Check Logs
Look at terminal output:
```
INFO - Starting graph execution for 7-day plan
INFO - Processing feedback action: regenerate_workout
INFO - Routing to workout regeneration
INFO - Graph execution with feedback completed
INFO - Successfully regenerated plan
```

### Check Session State
Add to code temporarily:
```python
st.write("Debug:", st.session_state)
```

### Check Feedback
After clicking button:
```python
st.write("Feedback:", feedback)
```

---

## Files to Watch

| File | What to Check |
|------|---------------|
| `main_app.py` | UI logic, button clicks |
| `main_graph.py` | Graph structure, edges |
| `handle_feedback.py` | Feedback processing |
| `routers.py` | Routing decisions |
| Terminal output | Logs, errors |

---

## Common Issues

### Issue: Button does nothing
**Fix**: Check browser console (F12) for errors

### Issue: "Coming soon" message
**Fix**: You're using old code, refresh the file

### Issue: Entire plan regenerates
**Fix**: Router might be returning wrong value, check logs

### Issue: Error on regeneration
**Fix**: Check OpenAI API key in `.env` file

---

## Success Indicators

✅ You'll know it works when:
- Regenerate Workouts → Only workouts change
- Regenerate Meals → Only meals change
- Accept Plan → Balloons appear 🎈
- No errors in terminal
- Plan displays correctly after regeneration

---

## Performance Expectations

| Action | Time | OpenAI Calls |
|--------|------|--------------|
| Initial Generation (7 days) | 30-60s | 17 |
| Regenerate Workouts | 15-20s | 7 |
| Regenerate Meals | 20-25s | 7 |
| Regenerate Day 3 | 25-35s | 14 |
| Accept Plan | Instant | 0 |

---

## Next Steps After Testing

1. ✅ Verify all scenarios work
2. 📝 Read `REGENERATION_GUIDE.md` for details
3. 🎨 Customize UI if desired
4. 🚀 Deploy to production
5. 🎉 Celebrate!

---

**Happy Testing!** 🎊
