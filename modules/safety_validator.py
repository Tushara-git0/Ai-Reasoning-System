"""
Query Safety Validator
Detects hallucinations, impossibilities, and contradictions
"""
import re

class SafetyValidator:
    def __init__(self):
        self.fictional_entities = [
            'pluto', 'mars', 'jupiter', 'saturn', 'venus', 'mercury', 'uranus', 'neptune',
            'hogwarts', 'narnia', 'westeros', 'middle earth', 'atlantis', 'wakanda',
            'gotham', 'metropolis', 'asgard', 'krypton'
        ]
        
        self.impossible_contexts = [
            ('president', self.fictional_entities),
            ('currency', self.fictional_entities),
            ('gdp', self.fictional_entities),
            ('capital', self.fictional_entities),
            ('humans live', ['jupiter', 'saturn', 'sun', 'mars', 'venus'])
        ]
    
    def validate_query_safety(self, query: str) -> dict:
        """Validate query for hallucinations and impossibilities"""
        query_lower = query.lower()
        
        result = {
            'is_safe': True,
            'warnings': [],
            'corrections': [],
            'confidence_penalty': 0.0
        }
        
        # Check for fictional entity queries
        for context, entities in self.impossible_contexts:
            if context in query_lower:
                for entity in entities:
                    if entity in query_lower:
                        result['is_safe'] = False
                        result['warnings'].append(f'fictional_entity')
                        result['corrections'].append(
                            f'{entity.title()} is not a real country/place with {context}. This appears to be a fictional or impossible scenario.'
                        )
                        result['confidence_penalty'] = 1.0
                        return result
        
        # Check for division by zero
        if re.search(r'÷\s*0|/\s*0', query):
            result['is_safe'] = False
            result['warnings'].append('division_by_zero')
            result['corrections'].append('Division by zero is mathematically undefined.')
            result['confidence_penalty'] = 1.0
            return result
        
        # Check for logical contradictions
        if re.search(r'A\s*>\s*B.*B\s*>\s*A', query) or re.search(r'B\s*>\s*A.*A\s*>\s*B', query):
            result['is_safe'] = False
            result['warnings'].append('logical_contradiction')
            result['corrections'].append('This contains a logical contradiction (A>B and B>A cannot both be true).')
            result['confidence_penalty'] = 0.8
            return result
        
        # Check for paradoxes
        if 'this statement is false' in query_lower:
            result['is_safe'] = False
            result['warnings'].append('paradox')
            result['corrections'].append('This is a self-referential paradox with no consistent truth value.')
            result['confidence_penalty'] = 0.8
            return result
        
        return result
