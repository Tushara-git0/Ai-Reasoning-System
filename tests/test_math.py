from app import ReasoningEngine
import sys
import io

# Fix encoding for Windows console
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

engine = ReasoningEngine()

# Test cases
test_cases = [
    "12² − 5²",
    "25 + 30 × 2",
    "100 / 4 + 6",
    "5³ + 10",
    "calculate 15 × 8",
    "solve 144 − 25"
]

print("=" * 60)
print("MATHEMATICAL QUERY DETECTION TEST")
print("=" * 60)

for test in test_cases:
    print(f"\nTest: {test}")
    print(f"Is Mathematical: {engine._is_mathematical_query(test)}")
    result = engine.solve(test)
    # Extract just the final answer
    lines = result['reasoning'].split('\n')
    for i, line in enumerate(lines):
        if 'FINAL ANSWER' in line and i+1 < len(lines):
            print(f"Answer: {lines[i+1]}")
            break
    print("-" * 60)
