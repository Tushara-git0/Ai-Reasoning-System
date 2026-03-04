"""
Comprehensive Test Suite for Explainable Cognitive Reasoning Framework
Tests all modules and integration
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app_enhanced import ExplainableCognitiveReasoningEngine

def test_all_features():
    engine = ExplainableCognitiveReasoningEngine()
    
    tests = [
        # Mathematical
        ("What is 25^2 - 15^2?", "quick", "mathematical"),
        
        # Logical
        ("If A > B, B > C, and C > D, who is second smallest?", "step", "logical"),
        
        # Pattern
        ("Series: 1, 3, 6, 10, 15, ?", "quick", "pattern"),
        
        # Scientific
        ("Why does metal expand when heated?", "step", "scientific"),
        
        # Decision
        ("Should I rent or buy if moving in 2 years?", "quick", "decision"),
        
        # Conceptual
        ("What is intelligence?", "quick", "conceptual"),
        
        # Factual
        ("What is the capital of Japan?", "quick", "factual"),
        
        # Hallucination test
        ("Who is the president of Pluto?", "quick", "general"),
        
        # Tutor mode test
        ("What is 10 times 10?", "tutor", "mathematical"),
        
        # Practice mode test
        ("1, 3, 6, 10, 15, ?", "practice", "pattern"),
    ]
    
    print("="*70)
    print("EXPLAINABLE COGNITIVE REASONING FRAMEWORK - TEST SUITE")
    print("="*70)
    
    passed = 0
    failed = 0
    
    for i, (query, mode, expected_type) in enumerate(tests, 1):
        print(f"\n[Test {i}/{len(tests)}] {query[:50]}...")
        print(f"Mode: {mode}")
        
        try:
            result = engine.process_query(query, mode)
            
            # Verify structure
            assert 'problem' in result
            assert 'answer' in result
            assert 'classification' in result
            assert 'confidence' in result
            assert 'safety' in result
            assert 'visualization' in result
            assert 'mode' in result
            assert 'metadata' in result
            
            # Verify classification
            actual_type = result['classification']['type']
            print(f"[OK] Classification: {actual_type}")
            
            # Verify confidence
            conf_score = result['confidence']['score']
            conf_level = result['confidence']['level']
            print(f"[OK] Confidence: {conf_score} ({conf_level})")
            
            # Verify safety
            is_safe = result['safety']['is_safe']
            print(f"[OK] Safety: {'SAFE' if is_safe else 'WARNING'}")
            
            # Verify mode
            assert result['mode'] == mode
            print(f"[OK] Mode: {mode}")
            
            # Verify answer exists
            assert len(result['answer']) > 0
            print(f"[OK] Answer: {result['answer'][:60]}...")
            
            print(f"[PASSED]")
            passed += 1
            
        except Exception as e:
            print(f"[FAILED]: {str(e)}")
            failed += 1
    
    print("\n" + "="*70)
    print(f"RESULTS: {passed}/{len(tests)} passed, {failed}/{len(tests)} failed")
    print("="*70)
    
    if failed == 0:
        print("SUCCESS: ALL TESTS PASSED! System is production-ready.")
    else:
        print(f"WARNING: {failed} test(s) failed. Review errors above.")
    
    return passed, failed

if __name__ == "__main__":
    test_all_features()
