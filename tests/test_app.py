import os
import re

# Load API key
with open('.env', 'r') as f:
    for line in f:
        if line.startswith('ANTHROPIC_API_KEY='):
            os.environ['ANTHROPIC_API_KEY'] = line.split('=', 1)[1].strip()

api_key = os.environ.get('ANTHROPIC_API_KEY')
print(f"API Key loaded: {api_key[:20]}..." if api_key else "No API key found")

# Test Anthropic connection
try:
    from anthropic import Anthropic
    client = Anthropic(api_key=api_key)
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=100,
        messages=[{"role": "user", "content": "Say 'API works!'"}]
    )
    print("Claude AI Test: SUCCESS")
    print(f"Response: {response.content[0].text}")
except Exception as e:
    print(f"Claude AI Test: FAILED - {e}")

# Test demo reasoning
problem = "if a train travels 120 km in 2 hours what is the speed?"
distance_match = re.search(r'(\d+)\s*km', problem.lower())
time_match = re.search(r'(\d+)\s*hour', problem.lower())

if distance_match and time_match:
    distance = int(distance_match.group(1))
    time = int(time_match.group(1))
    speed = distance / time
    print(f"\nDemo Mode Test: SUCCESS")
    print(f"Problem: {problem}")
    print(f"Answer: The train's speed is {speed} km/h")
else:
    print("Demo Mode Test: FAILED")

print("\nAll tests completed!")
