# ⚙️ Configuration Guide

## Getting Your OpenAI API Key

1. **Sign up for OpenAI**
   - Go to https://platform.openai.com/
   - Create an account or sign in

2. **Create an API Key**
   - Navigate to https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Give it a name (e.g., "Lifestyle Coach")
   - Copy the key immediately (you won't see it again!)

3. **Add to .env file**
   ```
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
   ```

## Model Selection

### Recommended Models

**GPT-4 Turbo (Default)**
```
OPENAI_MODEL=gpt-4-turbo-preview
```
- Best quality results
- Most intelligent responses
- Higher cost (~$0.01 per 1K tokens)

**GPT-3.5 Turbo (Budget)**
```
OPENAI_MODEL=gpt-3.5-turbo
```
- Good quality
- Faster responses
- Lower cost (~$0.0005 per 1K tokens)

**GPT-4o (Latest)**
```
OPENAI_MODEL=gpt-4o
```
- Latest model
- Fast and efficient
- Good balance of cost/quality

## Cost Estimation

For a typical 7-day plan generation:
- Input: ~2,000 tokens
- Output: ~4,000 tokens
- **GPT-4 Turbo**: ~$0.08 per plan
- **GPT-3.5 Turbo**: ~$0.003 per plan

For a 30-day plan:
- Input: ~3,000 tokens
- Output: ~15,000 tokens
- **GPT-4 Turbo**: ~$0.30 per plan
- **GPT-3.5 Turbo**: ~$0.01 per plan

## Advanced Configuration

### Temperature Settings

In `src/core/config.py`:

```python
# More creative/varied outputs
TEMPERATURE = 0.9  

# More consistent/predictable outputs
TEMPERATURE = 0.5

# Default (balanced)
TEMPERATURE = 0.7
```

### Token Limits

```python
# For shorter responses
MAX_TOKENS = 1000

# For detailed recipes
MAX_TOKENS = 2000

# For very detailed plans
MAX_TOKENS = 4000
```

### LangSmith Tracing (Optional)

For debugging and monitoring:

1. Sign up at https://smith.langchain.com/
2. Get your API key
3. Add to `.env`:
```
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__xxxxxxxxxxxxx
LANGCHAIN_PROJECT=lifestyle-coach
```

## Environment Variables Reference

### Required
| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | `sk-proj-abc123...` |

### Optional
| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_MODEL` | Model to use | `gpt-4-turbo-preview` |
| `LANGCHAIN_TRACING_V2` | Enable tracing | `false` |
| `LANGCHAIN_API_KEY` | LangSmith API key | - |
| `LANGCHAIN_PROJECT` | Project name | `lifestyle-coach` |

## Troubleshooting API Issues

### Authentication Error
```
Error: Incorrect API key provided
```
**Fix**: Check that your API key is correct in `.env`

### Rate Limit Error
```
Error: Rate limit exceeded
```
**Fix**: Wait a few minutes or upgrade your OpenAI plan

### Insufficient Quota
```
Error: You exceeded your current quota
```
**Fix**: Add credits to your OpenAI account at https://platform.openai.com/account/billing

### Model Not Available
```
Error: Model not found
```
**Fix**: Check you have access to the model, or switch to `gpt-3.5-turbo`

## Security Best Practices

1. **Never commit `.env` file**
   - Already in `.gitignore`
   - Keep API keys secret

2. **Use environment-specific configs**
   - `.env.local` for local development
   - `.env.production` for production

3. **Rotate keys regularly**
   - Generate new API keys periodically
   - Delete old keys

4. **Monitor usage**
   - Check OpenAI dashboard regularly
   - Set up usage alerts

## Performance Optimization

### For Faster Generation
1. Use `gpt-3.5-turbo` instead of GPT-4
2. Reduce `num_days` for testing
3. Lower `MAX_TOKENS` if responses are too long

### For Better Quality
1. Use `gpt-4-turbo-preview` or `gpt-4o`
2. Increase `TEMPERATURE` for variety
3. Provide more detailed input constraints

## Testing Configuration

For testing without API costs:

1. **Mock responses** (for unit tests):
```python
# Already implemented in test files
with patch('src.services.openai_client.openai_client.generate_json_completion'):
    # Your test code
```

2. **Use cached responses**:
   - LangSmith can cache responses
   - Saves costs during development

---

**Need Help?** Check `PROJECT_GUIDE.md` or create an issue!
