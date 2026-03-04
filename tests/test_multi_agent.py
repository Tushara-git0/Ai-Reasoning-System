#!/usr/bin/env python3
import sys
sys.path.insert(0, 'c:\\Users\\usrao\\Desktop\\reasoning')
from app import engine

tests = [
    ("What is 5 + 3 * 2?", "Math"),
    ("A is taller than B, B is taller than C. Who is tallest?", "Logic"),
    ("Should I carry an umbrella if dark clouds are forming?", "Decision"),
    ("Who is the President of India?", "Factual"),
    ("If all roses are flowers and all flowers are plants, are all roses plants?", "Complex Logic"),
    ("A train leaves at 10 AM going 60 km/h. Another train leaves at 11 AM going 80 km/h. When will the second train catch up?", "Train Problem"),
    ("In a race, A beats B by 10 meters, B beats C by 10 meters. If the race is 100 meters, by how much does A beat C?", "Race Problem"),
]

print("\n" + "="*70)
print("MULTI-AGENT REASONING SYSTEM TEST")
print("="*70)
print(f"Active AI Agents: {len(engine.agents)}")
for agent in engine.agents:
    print(f"  - {agent.name}")
print("="*70)

passed = 0
for question, category in tests:
    result = engine.solve(question)
    reasoning = result['reasoning']
    if reasoning and len(reasoning) > 15:
        print(f"[PASS] {category}")
        passed += 1
    else:
        print(f"[FAIL] {category}")

print("="*70)
print(f"RESULTS: {passed}/{len(tests)} PASSED")
print("="*70)
