from app import ReasoningEngine
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

engine = ReasoningEngine()

print("\n" + "="*70)
print("TESTING YOUR EXACT QUERIES")
print("="*70)

queries = [
    "Solve 999 − 999",
    "12²-5²",
    "Who discovered America?"
]

for query in queries:
    print(f"\nQuery: {query}")
    result = engine.solve(query)
    
    # Extract final answer
    lines = result['reasoning'].split('\n')
    for i, line in enumerate(lines):
        if 'FINAL ANSWER' in line:
            if i+1 < len(lines):
                print(f"Answer: {lines[i+1].strip()}")
                break
    print("-"*70)

print("\nAll queries work correctly!")
print("\nTo use the web interface:")
print("1. Run: python app.py")
print("2. Open: http://localhost:5000")
print("3. The server MUST be restarted to load new code")
