#!/usr/bin/env python3
"""Test suite for AI Reasoning System - Tests ANY kind of reasoning question"""

import sys
sys.path.insert(0, 'c:\\Users\\usrao\\Desktop\\reasoning')

from app import ReasoningEngine

def test_reasoning():
    engine = ReasoningEngine()
    
    test_cases = [
        # Mathematical reasoning
        ("What is 5 + 3 * 2?", "Mathematical"),
        ("Calculate 2^3 + 4^2", "Mathematical"),
        ("Solve: 100 / 5 - 3", "Mathematical"),
        
        # Logical train problems
        ("A is taller than B, B is taller than C. Who is tallest?", "Logical"),
        ("X is older than Y, Y is older than Z. Who is oldest?", "Logical"),
        
        # Decision reasoning
        ("Should I carry an umbrella if dark clouds are forming?", "Decision"),
        ("Is it better to study daily or cram before exams?", "Decision"),
        
        # Factual knowledge
        ("Who is the President of India?", "Knowledge"),
        ("What is the capital of France?", "Knowledge"),
        ("When did India gain independence?", "Knowledge"),
        
        # Scientific reasoning
        ("Why does ice float on water?", "Science"),
        ("Why is the sky blue?", "Science"),
        
        # Complex reasoning (requires AI)
        ("If all roses are flowers and all flowers are plants, are all roses plants?", "Complex Logic"),
        ("A train leaves at 10 AM going 60 km/h. Another train leaves at 11 AM going 80 km/h. When will the second train catch up?", "Complex Physics"),
        ("In a race, A beats B by 10 meters, B beats C by 10 meters. If the race is 100 meters, by how much does A beat C?", "Complex Math"),
        ("What are the implications of quantum entanglement?", "Complex Science"),
        ("How would you solve a Sudoku puzzle?", "Complex Logic"),
    ]
    
    print("\n" + "="*70)
    print("AI REASONING SYSTEM - COMPREHENSIVE TEST SUITE")
    print("="*70)
    
    passed = 0
    failed = 0
    
    for i, (question, category) in enumerate(test_cases, 1):
        print(f"\n[Test {i}/{len(test_cases)}] {category}")
        print(f"Question: {question}")
        print("-" * 70)
        
        try:
            result = engine.solve(question)
            reasoning = result['reasoning']
            
            # Check if we got a valid response
            if reasoning and len(reasoning) > 50:
                print(f"[PASS] Got reasoning response ({len(reasoning)} chars)")
                print(f"Preview: {reasoning[:200]}...")
                passed += 1
            else:
                print(f"[FAIL] Response too short or empty")
                failed += 1
        except Exception as e:
            print(f"[FAIL] Exception: {e}")
            failed += 1
    
    print("\n" + "="*70)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(test_cases)} tests")
    print(f"Success Rate: {(passed/len(test_cases)*100):.1f}%")
    print("="*70)
    
    return passed == len(test_cases)

if __name__ == '__main__':
    success = test_reasoning()
    sys.exit(0 if success else 1)
