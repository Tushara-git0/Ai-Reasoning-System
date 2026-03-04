from app import MultiAgentReasoningEngine

engine = MultiAgentReasoningEngine()
print(f"Active AI Agents: {len(engine.agents)}")
print(f"Agents: {[a[0] for a in engine.agents]}")

result = engine.solve("What is 2+2?")
print("\n" + "="*60)
print(result['reasoning'])
print("="*60)
