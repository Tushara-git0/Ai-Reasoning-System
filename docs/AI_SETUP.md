# AI AGENT SETUP GUIDE

## Current System (No AI Needed)

Your system already handles:
- ✅ Mathematical reasoning (12²-5², 999-999)
- ✅ Logical reasoning (A>B>C comparisons)
- ✅ Decision reasoning (Should I, which is better)
- ✅ Knowledge base (Presidents, capitals, history)
- ✅ Physics calculations
- ✅ Geometry, percentages, temperature

## Enable AI for ANY Question

To answer questions beyond built-in logic:

### Step 1: Install AI Libraries
```bash
pip install anthropic openai
```

### Step 2: Get API Key

**Option A: Anthropic Claude (Recommended)**
1. Go to: https://console.anthropic.com/
2. Sign up and get API key
3. Copy `.env.example` to `.env`
4. Add: `ANTHROPIC_API_KEY=your_actual_key`

**Option B: OpenAI GPT-4**
1. Go to: https://platform.openai.com/api-keys
2. Create API key
3. Copy `.env.example` to `.env`
4. Add: `OPENAI_API_KEY=your_actual_key`

### Step 3: Restart Server
```bash
python app.py
```

## How It Works

1. Built-in solvers handle math, logic, decisions
2. If no solver matches, AI agent takes over
3. AI provides detailed reasoning for any question

## Example Questions AI Can Answer

- "Explain quantum computing"
- "What causes inflation?"
- "How do vaccines work?"
- "Compare democracy vs autocracy"
- "Explain the theory of relativity"
- ANY question you can think of!

## Cost

- Anthropic: ~$0.003 per query
- OpenAI: ~$0.01 per query
- Built-in solvers: FREE (no API needed)
