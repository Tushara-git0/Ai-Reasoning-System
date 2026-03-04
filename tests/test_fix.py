from app import MultiAgentReasoningEngine

engine = MultiAgentReasoningEngine()
result = engine.solve("What is the boiling point of ice at absolute zero?")
print("\n" + "="*60)
print("RESULT:")
print("="*60)
print(result['reasoning'])
print("="*60)
