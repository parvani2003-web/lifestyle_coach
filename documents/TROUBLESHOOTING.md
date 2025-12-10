# 🔧 Troubleshooting Guide

## Common Issues and Solutions

---

## 🔴 Installation Issues

### Issue: `pip install` fails

**Error:**
```
ERROR: Could not find a version that satisfies the requirement langgraph
```

**Solutions:**
1. Update pip:
   ```powershell
   python -m pip install --upgrade pip
   ```

2. Try installing individually:
   ```powershell
   pip install streamlit
   pip install langgraph
   pip install openai
   ```

3. Check Python version:
   ```powershell
   python --version  # Should be 3.8+
   ```

---

### Issue: Module import errors

**Error:**
```
ModuleNotFoundError: No module named 'langgraph'
```

**Solutions:**
1. Verify installation:
   ```powershell
   pip list | findstr langgraph
   ```

2. Reinstall requirements:
   ```powershell
   pip uninstall langgraph
   pip install -r requirements.txt
   ```

3. Check Python environment:
   ```powershell
   where python
   # Make sure you're using the right Python
   ```

---

## 🔑 API Key Issues

### Issue: API key not found

**Error:**
```
ValueError: OPENAI_API_KEY not found
```

**Solutions:**
1. Check `.env` file exists in project root
2. Verify format:
   ```
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
   ```
   (No quotes, no spaces)

3. Restart the app after adding key
4. Check file is named exactly `.env` (not `.env.txt`)

---

### Issue: Invalid API key

**Error:**
```
Error: Incorrect API key provided
```

**Solutions:**
1. Verify key is correct (copy from OpenAI dashboard)
2. Check for extra spaces/characters
3. Generate new key at https://platform.openai.com/api-keys
4. Ensure key starts with `sk-`

---

### Issue: Rate limit exceeded

**Error:**
```
Error: Rate limit reached for requests
```

**Solutions:**
1. Wait a few minutes and try again
2. Check your OpenAI usage limits
3. Upgrade your OpenAI plan
4. Use fewer days for testing (7 instead of 30)

---

### Issue: Insufficient quota

**Error:**
```
Error: You exceeded your current quota
```

**Solutions:**
1. Add credits to OpenAI account
2. Visit https://platform.openai.com/account/billing
3. Check current usage and limits
4. Consider using GPT-3.5 (cheaper)

---

## 🖥️ Streamlit Issues

### Issue: Port already in use

**Error:**
```
OSError: [Errno 48] Address already in use
```

**Solutions:**
1. Find and kill the process:
   ```powershell
   # Find process using port 8501
   netstat -ano | findstr :8501
   
   # Kill it (replace PID with actual number)
   taskkill /PID <PID> /F
   ```

2. Or specify different port:
   ```powershell
   streamlit run src/app/main_app.py --server.port 8502
   ```

---

### Issue: Streamlit won't start

**Error:**
```
streamlit: command not found
```

**Solutions:**
1. Install Streamlit:
   ```powershell
   pip install streamlit
   ```

2. Use Python module syntax:
   ```powershell
   python -m streamlit run src/app/main_app.py
   ```

3. Check PATH includes Python Scripts folder

---

### Issue: App shows blank page

**Solutions:**
1. Check browser console for errors (F12)
2. Clear Streamlit cache:
   ```powershell
   streamlit cache clear
   ```
3. Try different browser
4. Check for errors in terminal

---

## 🤖 OpenAI API Issues

### Issue: Model not found

**Error:**
```
Error: The model 'gpt-4-turbo-preview' does not exist
```

**Solutions:**
1. Check you have access to GPT-4
2. Use a model you have access to:
   ```
   OPENAI_MODEL=gpt-3.5-turbo
   ```
3. Verify your API key tier

---

### Issue: Timeout errors

**Error:**
```
Error: Request timed out
```

**Solutions:**
1. Check internet connection
2. Reduce `num_days` (try 7 first)
3. Lower `MAX_TOKENS` in config.py
4. Try again (temporary OpenAI issue)

---

### Issue: JSON parsing errors

**Error:**
```
JSONDecodeError: Expecting value: line 1 column 1
```

**Solutions:**
1. This is usually temporary - retry
2. Check OpenAI status: https://status.openai.com/
3. Increase temperature slightly
4. Check prompt format in prompts/ files

---

## 📊 Data/State Issues

### Issue: Plan not generating

**Symptoms:**
- Spinner runs forever
- No output shown
- No error message

**Solutions:**
1. Check terminal for errors
2. Verify API key is working
3. Try with minimal inputs (just num_days)
4. Check OpenAI account has credits
5. Review logs in terminal

---

### Issue: Incomplete plan

**Symptoms:**
- Missing days
- Empty sections
- Partial data

**Solutions:**
1. Check for errors in terminal
2. Increase `MAX_TOKENS` in config.py
3. Try with fewer days first
4. Check API response in logs

---

### Issue: Plan quality is poor

**Symptoms:**
- Generic workouts
- Boring meals
- Not following constraints

**Solutions:**
1. Use GPT-4 instead of GPT-3.5:
   ```
   OPENAI_MODEL=gpt-4-turbo-preview
   ```
2. Provide more specific inputs
3. Increase temperature for variety
4. Check prompts are detailed enough

---

## 🧪 Testing Issues

### Issue: Tests fail

**Error:**
```
ModuleNotFoundError in tests
```

**Solutions:**
1. Install pytest:
   ```powershell
   pip install pytest
   ```

2. Run from project root:
   ```powershell
   pytest src/tests/ -v
   ```

3. Add project to PYTHONPATH:
   ```powershell
   $env:PYTHONPATH="c:\Users\parvani.c\Documents\lifestyle_coach"
   pytest src/tests/ -v
   ```

---

## 🐍 Python Environment Issues

### Issue: Wrong Python version

**Error:**
```
Python 3.7 detected, 3.8+ required
```

**Solutions:**
1. Install Python 3.8+:
   - Download from https://python.org
   - Check "Add to PATH" during install

2. Use specific Python version:
   ```powershell
   py -3.11 -m pip install -r requirements.txt
   py -3.11 -m streamlit run src/app/main_app.py
   ```

---

### Issue: Multiple Python versions

**Symptoms:**
- Package installed but not found
- Different versions in different terminals

**Solutions:**
1. Create virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Always activate venv before running

---

## 📁 File/Path Issues

### Issue: File not found errors

**Error:**
```
FileNotFoundError: [Errno 2] No such file or directory
```

**Solutions:**
1. Ensure you're in project root:
   ```powershell
   cd c:\Users\parvani.c\Documents\lifestyle_coach
   ```

2. Check file exists:
   ```powershell
   ls .env  # Should show the file
   ```

3. Use absolute paths if needed

---

### Issue: Import errors in modules

**Error:**
```
ImportError: attempted relative import with no known parent package
```

**Solutions:**
1. Run from project root
2. Don't run files directly, use the app entry point
3. Check `__init__.py` files exist in all packages

---

## 🔄 LangGraph Issues

### Issue: Graph execution errors

**Error:**
```
Error in graph node: ...
```

**Solutions:**
1. Check logs for specific node
2. Verify state has required fields
3. Check node function signatures
4. Review node dependencies

---

### Issue: State not updating

**Symptoms:**
- Data missing in later nodes
- Empty values in state

**Solutions:**
1. Ensure nodes return dict with updates
2. Check state keys match schema
3. Verify edges connect properly
4. Review state in logs

---

## 💾 Session State Issues

### Issue: Data lost on refresh

**Symptoms:**
- Plan disappears
- Back to input form

**Solutions:**
1. This is expected - Streamlit is stateless
2. Don't refresh browser during generation
3. Future: implement plan export/save

---

## 🌐 Network Issues

### Issue: Cannot reach OpenAI

**Error:**
```
ConnectionError: Failed to connect to api.openai.com
```

**Solutions:**
1. Check internet connection
2. Check firewall/proxy settings
3. Try from different network
4. Check OpenAI status page

---

## 🎨 UI Issues

### Issue: CSS not loading

**Symptoms:**
- Plain, unstyled UI
- Missing colors/formatting

**Solutions:**
1. Clear browser cache
2. Hard refresh (Ctrl+F5)
3. Check `apply_custom_css()` is called
4. Try different browser

---

### Issue: Buttons not working

**Symptoms:**
- Clicks don't respond
- No action on button press

**Solutions:**
1. Check browser console (F12)
2. Refresh page
3. Clear Streamlit cache
4. Check for JavaScript errors

---

## 📊 Performance Issues

### Issue: Slow generation

**Symptoms:**
- Takes > 2 minutes
- Appears stuck

**Solutions:**
1. This is normal for GPT-4 + large plans
2. Use GPT-3.5 for faster (cheaper) results
3. Reduce num_days
4. Check OpenAI API status

---

### Issue: High costs

**Symptoms:**
- Unexpected API bills

**Solutions:**
1. Use GPT-3.5 instead of GPT-4
2. Start with 7-day plans
3. Lower MAX_TOKENS in config
4. Set usage limits in OpenAI dashboard

---

## 🔍 Debugging Tips

### Enable Detailed Logging

In `src/core/config.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Check State at Each Step

Add to nodes:
```python
logger.info(f"State: {state}")
```

### Test Individual Components

```python
# Test OpenAI client
from src.services.openai_client import openai_client
response = openai_client.generate_completion(
    system_prompt="You are helpful",
    user_prompt="Say hello"
)
print(response)
```

### Use Streamlit Debugging

```python
import streamlit as st
st.write("Debug:", variable_name)
st.json(data_dict)
```

---

## 📞 Still Stuck?

1. **Check logs**: Terminal output has detailed errors
2. **Simplify**: Try with minimal inputs first
3. **Test API**: Verify OpenAI key works separately
4. **Fresh start**: Delete venv, reinstall everything
5. **Documentation**: Review PROJECT_GUIDE.md

---

## ✅ Diagnostic Checklist

Run through this checklist:

- [ ] Python 3.8+ installed: `python --version`
- [ ] Dependencies installed: `pip list | findstr langgraph`
- [ ] .env file exists: `ls .env`
- [ ] API key valid: Check OpenAI dashboard
- [ ] Internet connected: `ping google.com`
- [ ] Port available: Nothing on port 8501
- [ ] Current directory: Project root
- [ ] OpenAI has credits: Check billing

---

**Most issues are solved by:**
1. Verifying API key
2. Reinstalling dependencies
3. Checking you're in project root
4. Restarting the app

Good luck! 🚀
