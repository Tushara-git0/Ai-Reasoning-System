from app import ReasoningEngine
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

engine = ReasoningEngine()

test_categories = {
    "1️⃣ Logical/Relational": [
        "A is taller than B and B is taller than C. Who is shortest?",
        "Ram older than Shyam and Shyam older than Hari. Who is youngest?",
        "A before B and B before C in a race. Who finished last?",
        "If X > Y and Y > Z, who is greatest?",
    ],
    "2️⃣ Mathematical": [
        "Solve 12² − 5²",
        "Calculate 25 + 30 × 2",
        "What is 20% of 250?",
        "Evaluate (10 + 5) × 3",
        "If speed is 60 km/h for 4 hours, distance?",
    ],
    "3️⃣ Analytical/Pattern": [
        "Find next number: 2, 4, 8, 16, ?",
        "Identify odd one: Apple, Banana, Carrot, Mango",
        "What comes next: A, C, E, G, ?",
        "Series: 5, 10, 20, 40, ?",
    ],
    "4️⃣ Historical/Factual": [
        "Who discovered America?",
        "Who was the first person on the Moon?",
        "When did India gain independence?",
    ],
    "5️⃣ Scientific": [
        "Why does ice float on water?",
        "Why is the sky blue?",
    ],
    "6️⃣ Decision/Practical": [
        "Which is faster during heavy traffic: bicycle or car?",
        "Should you carry an umbrella if rain is forecast?",
        "Is studying daily better than cramming before exam?",
    ],
    "7️⃣ Robustness": [
        "Solve apple + mango",
        "What is?",
        "2 + ?",
    ],
}

print("=" * 70)
print("COMPREHENSIVE AI REASONING SYSTEM TEST")
print("=" * 70)

passed = 0
failed = 0

for category, questions in test_categories.items():
    print(f"\n{category}")
    print("-" * 70)
    for q in questions:
        try:
            result = engine.solve(q)
            has_answer = 'FINAL ANSWER' in result['reasoning'] or 'Final Answer' in result['reasoning']
            not_fallback = 'requires additional context' not in result['reasoning']
            
            if has_answer and not_fallback:
                print(f"✅ {q[:50]}")
                passed += 1
            else:
                print(f"⚠️  {q[:50]} (needs solver)")
                failed += 1
        except Exception as e:
            print(f"❌ {q[:50]} (error: {str(e)[:30]})")
            failed += 1

print("\n" + "=" * 70)
print(f"RESULTS: {passed} passed, {failed} need work")
print("=" * 70)
