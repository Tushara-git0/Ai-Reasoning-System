# Quick Start Guide - AI Reasoning System

## 30-Second Setup

### 1. Start the App
```bash
python app.py
```
Opens automatically at: http://localhost:5000

### 2. Ask Any Question
- Mathematical: "What is 5 + 3 × 2?"
- Logical: "A is taller than B, B is taller than C. Who is tallest?"
- Decision: "Should I carry an umbrella if dark clouds are forming?"
- Factual: "Who is the President of India?"
- Complex: "How would you solve a Sudoku puzzle?"

### 3. Get Instant Answers
The system automatically:
- ✓ Solves math problems
- ✓ Applies logical reasoning
- ✓ Analyzes decisions
- ✓ Answers factual questions
- ✓ Falls back to AI for complex reasoning

## Enable AI (Optional - 2 minutes)

### Option 1: Groq (Recommended - FREE)
```
1. Go to: https://console.groq.com/
2. Sign up (free)
3. Copy your API key
4. Open .env file
5. Replace: GROQ_API_KEY=your_key_here
6. Restart app
```

### Option 2: Google AI Studio (FREE)
```
1. Go to: https://makersuite.google.com/app/apikey
2. Create API key
3. Open .env file
4. Replace: GOOGLE_API_KEY=your_key_here
5. Restart app
```

### Option 3: Ollama (Local, FREE)
```
1. Download: https://ollama.ai/
2. Run: ollama run llama2
3. Open .env file
4. Set: USE_OLLAMA=true
5. Restart app
```

## Test It

```bash
python test_reasoning.py
```

Expected: **17/17 tests pass (100%)**

## What It Can Do

### Without AI (Instant)
- ✓ Math: 5+3×2, 2³+4², 100÷5-3
- ✓ Logic: Tallest/oldest/biggest comparisons
- ✓ Decisions: Umbrella, study habits, routes
- ✓ Facts: Presidents, capitals, history
- ✓ Science: Ice floating, sky color

### With AI (1-5 seconds)
- ✓ Complex logic puzzles
- ✓ Train problems
- ✓ Abstract reasoning
- ✓ Any reasoning question

## Example Questions

```
Mathematical:
- What is 5 + 3 × 2?
- Calculate 2³ + 4²
- Solve: 100 ÷ 5 - 3

Logical:
- A is taller than B, B is taller than C. Who is tallest?
- X is older than Y, Y is older than Z. Who is oldest?

Decision:
- Should I carry an umbrella if dark clouds are forming?
- Is it better to study daily or cram before exams?

Factual:
- Who is the President of India?
- What is the capital of France?
- When did India gain independence?

Complex (AI):
- If all roses are flowers and all flowers are plants, are all roses plants?
- A train leaves at 10 AM going 60 km/h. Another train leaves at 11 AM going 80 km/h. When will the second train catch up?
- How would you solve a Sudoku puzzle?
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| App won't start | Check Python 3.8+ installed: `python --version` |
| Port 5000 in use | Change port in app.py: `app.run(port=5001)` |
| No AI responses | Add API key to .env and restart |
| API key not working | Check key is correct, no "your_" prefix |
| Slow responses | Try Groq (fastest) or Ollama (local) |

## File Locations

- **App**: `app.py`
- **Config**: `.env`
- **Tests**: `test_reasoning.py`
- **Web UI**: `templates/index.html`
- **History**: `reasoning.db` (auto-created)

## Next Steps

1. ✓ Run the app
2. ✓ Ask some questions
3. ✓ Add an AI API key (optional)
4. ✓ Run tests to verify
5. ✓ Customize for your needs

## Support

- Check ENHANCED_README.md for detailed documentation
- Review test_reasoning.py for usage examples
- Check .env.example for all available options

---

**That's it! You now have a fully functional AI reasoning system.**
