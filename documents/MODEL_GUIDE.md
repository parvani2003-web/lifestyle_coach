# 🤖 OpenAI Model Selection Guide

## ✅ **ISSUE FIXED**

**Error:** `The model 'gpt-4-turbo-preview' does not exist or you do not have access to it`

**Solution:** Changed default model to `gpt-3.5-turbo` (most widely available)

---

## 📊 Available Models (December 2024)

### ✅ **Recommended: GPT-3.5 Turbo** (Default)
```
OPENAI_MODEL=gpt-3.5-turbo
```

**Best for:**
- ✅ Budget-conscious users
- ✅ Fast generation
- ✅ Available to all OpenAI users
- ✅ Good quality results

**Cost:** ~$0.003 per 7-day plan (~$0.01 per 30-day plan)

---

### ⭐ **Premium Options** (If you have access)

#### GPT-4o Mini
```
OPENAI_MODEL=gpt-4o-mini
```
- Better quality than GPT-3.5
- Still affordable
- Fast performance
- **Cost:** ~$0.02 per 7-day plan

#### GPT-4o (Latest & Best)
```
OPENAI_MODEL=gpt-4o
```
- Latest OpenAI model
- Best quality results
- Fast and efficient
- **Cost:** ~$0.05 per 7-day plan

#### GPT-4 Turbo
```
OPENAI_MODEL=gpt-4-turbo
```
- High quality
- Good for complex plans
- **Cost:** ~$0.08 per 7-day plan

#### GPT-4 (Original)
```
OPENAI_MODEL=gpt-4
```
- Classic GPT-4
- Very high quality
- Slower than GPT-4 Turbo
- **Cost:** ~$0.10 per 7-day plan

---

## 🔍 How to Check Your Access

### Option 1: OpenAI Playground
1. Go to https://platform.openai.com/playground
2. Click the model dropdown
3. See which models are available to you

### Option 2: Try Different Models
Edit `.env` and test:
```bash
# Try GPT-3.5 (should work for everyone)
OPENAI_MODEL=gpt-3.5-turbo

# Try GPT-4o-mini (if available)
OPENAI_MODEL=gpt-4o-mini

# Try GPT-4o (if available)
OPENAI_MODEL=gpt-4o
```

---

## 🎯 Which Model Should You Use?

### For Testing / Learning
→ **Use `gpt-3.5-turbo`**
- Cheapest option
- Fast results
- Great for testing the app

### For Personal Use
→ **Use `gpt-4o-mini`** (if you have access)
- Best balance of cost/quality
- Good results for meal and workout plans

### For Best Quality
→ **Use `gpt-4o`** (if you have access)
- Latest and greatest
- Most intelligent responses
- Best personalization

### For Budget
→ **Stick with `gpt-3.5-turbo`**
- 30-day plan costs ~$0.01
- Still produces good plans
- Perfectly usable

---

## 💡 Quality Differences

### GPT-3.5 Turbo
```
✅ Follows constraints
✅ Generates valid recipes
✅ Creates workout routines
⚠️ Less creative variety
⚠️ Simpler meal names
⚠️ Basic exercise descriptions
```

### GPT-4o / GPT-4
```
✅ Excellent constraint following
✅ Creative recipe variations
✅ Detailed exercise descriptions
✅ Better personalization
✅ More engaging content
✅ Better cuisine variety
```

---

## 🔧 How to Change Models

### Method 1: Edit .env file
```bash
# Open .env and change:
OPENAI_MODEL=gpt-3.5-turbo  # or gpt-4o, gpt-4o-mini, etc.
```

### Method 2: Environment Variable
```powershell
# Windows PowerShell
$env:OPENAI_MODEL="gpt-4o"
streamlit run src/app/main_app.py
```

---

## ⚠️ Troubleshooting

### "Model not found" Error

**Solution 1:** Use GPT-3.5
```
OPENAI_MODEL=gpt-3.5-turbo
```

**Solution 2:** Check your OpenAI tier
- Go to https://platform.openai.com/account/limits
- See which models you have access to
- Some models require usage history or payment

**Solution 3:** Verify model name
Current valid models (Dec 2024):
- ✅ `gpt-3.5-turbo`
- ✅ `gpt-4o-mini`
- ✅ `gpt-4o`
- ✅ `gpt-4-turbo`
- ✅ `gpt-4`
- ❌ `gpt-4-turbo-preview` (deprecated)

---

## 📈 Model Comparison Table

| Model | Quality | Speed | Cost/7-day | Access |
|-------|---------|-------|------------|--------|
| gpt-3.5-turbo | Good | ⚡⚡⚡ | $0.003 | ✅ All |
| gpt-4o-mini | Better | ⚡⚡ | $0.02 | ✅ Most |
| gpt-4o | Excellent | ⚡⚡ | $0.05 | ✅ Most |
| gpt-4-turbo | Excellent | ⚡ | $0.08 | 💳 Paid |
| gpt-4 | Excellent | ⚡ | $0.10 | 💳 Paid |

---

## ✅ Current Configuration

Your app is now configured to use:
```
✅ Model: gpt-3.5-turbo
✅ Available to: All users
✅ Cost: ~$0.003 per 7-day plan
✅ Performance: Fast
✅ Quality: Good
```

**To upgrade:** Just change the `OPENAI_MODEL` in your `.env` file!

---

## 🎉 Ready to Go!

Your app is now configured with a model that should work for everyone.

**Restart your Streamlit app** to apply the changes:
```powershell
# Stop current app (Ctrl+C)
# Then restart:
streamlit run src/app/main_app.py
```

---

**Questions?** Check https://platform.openai.com/docs/models for the latest model info!
