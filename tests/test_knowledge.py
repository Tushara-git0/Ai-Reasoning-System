#!/usr/bin/env python3
import sys
sys.path.insert(0, 'c:\\Users\\usrao\\Desktop\\reasoning')
from app import engine

tests = [
    ("What is the boiling point of ice at absolute zero?", "Physics"),
    ("What is the speed of light?", "Physics"),
    ("What is DNA?", "Biology"),
    ("What is the largest planet?", "Astronomy"),
    ("What is absolute zero?", "Physics"),
    ("What are the seven wonders?", "History"),
    ("What is the largest continent?", "Geography"),
]

print("\n" + "="*70)
print("EXPANDED KNOWLEDGE BASE TEST")
print("="*70)

passed = 0
for question, category in tests:
    result = engine.solve(question)
    reasoning = result['reasoning']
    if reasoning and len(reasoning) > 20:
        print(f"[PASS] {category}")
        passed += 1
    else:
        print(f"[FAIL] {category}")

print("="*70)
print(f"RESULTS: {passed}/{len(tests)} PASSED")
print("="*70)
