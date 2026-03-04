"""
Query Classification Module
Classifies incoming queries into reasoning types
"""
import re

class QueryClassifier:
    def classify_query(self, query: str) -> dict:
        """Classify query into type and extract metadata"""
        query_lower = query.lower()
        
        classification = {
            'type': 'general',
            'subtype': None,
            'entities': [],
            'operators': [],
            'complexity': 'simple'
        }
        
        # Math detection
        if any(op in query for op in ['+', '-', '×', '÷', '/', '*', '^', '²', '³']):
            classification['type'] = 'mathematical'
            classification['operators'] = re.findall(r'[+\-×÷/*^²³]', query)
            classification['complexity'] = 'medium' if len(classification['operators']) > 2 else 'simple'
        
        # Logic detection
        elif any(word in query_lower for word in ['if', 'then', 'all', 'some', 'no', '>']):
            classification['type'] = 'logical'
            classification['entities'] = re.findall(r'\b[A-Z]\b', query)
            if 'paradox' in query_lower or 'contradiction' in query_lower:
                classification['subtype'] = 'paradox'
                classification['complexity'] = 'high'
        
        # Series/Pattern detection
        elif ',' in query and '?' in query:
            classification['type'] = 'pattern'
            classification['subtype'] = 'series'
            classification['complexity'] = 'medium'
        
        # Scientific reasoning
        elif 'why' in query_lower and any(w in query_lower for w in ['does', 'is', 'do']):
            classification['type'] = 'scientific'
            classification['subtype'] = 'explanation'
            classification['complexity'] = 'medium'
        
        # Decision reasoning
        elif any(w in query_lower for w in ['should', 'better', 'choose', 'decide']):
            classification['type'] = 'decision'
            classification['complexity'] = 'high'
        
        # Conceptual
        elif query_lower.startswith('what is') and len(query.split()) <= 5:
            classification['type'] = 'conceptual'
            classification['complexity'] = 'simple'
        
        # Factual
        elif any(w in query_lower for w in ['who', 'when', 'where', 'capital', 'president']):
            classification['type'] = 'factual'
            classification['complexity'] = 'simple'
        
        return classification
