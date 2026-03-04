from app import ReasoningEngine
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

engine = ReasoningEngine()

test_cases = [
    ("12² − 5²", "Mathematical"),
    ("25 + 30 × 2", "Mathematical"),
    ("100 / 4 + 6", "Mathematical"),
    ("5³ + 10", "Mathematical"),
    ("calculate 15 × 8", "Mathematical"),
    ("solve 144 − 25", "Mathematical"),
    ("What is 20% of 150", "Percentage"),
    ("Who is the president of USA", "Knowledge"),
    ("What is the capital of France", "Knowledge"),
]

print("=" * 70)
print("AI REASONING SYSTEM - COMPREHENSIVE TEST")
print("=" * 70)

for query, expected_type in test_cases:
    print(f"\n📝 Query: {query}")
    print(f"   Expected Type: {expected_type}")
    
    query_type, reasoning = engine._route_query(query)
    print(f"   Detected Type: {query_type}")
    
    if reasoning:
        lines = reasoning.split('\n')
        for i, line in enumerate(lines):
            if 'FINAL ANSWER' in line or 'Final Answer' in line:
                if i+1 < len(lines):
                    print(f"   ✅ Answer: {lines[i+1].strip()}")
                break
    else:
        print(f"   ⚠️  No reasoning generated")
    
    print("-" * 70)

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
