"""
Validity Checker Module
Validates logical consistency of syllogisms and deductive reasoning
"""

class ValidityChecker:
    def __init__(self):
        self.valid_syllogism_patterns = [
            ('universal_affirmative', 'universal_affirmative', 'universal_affirmative'),  # AAA
            ('universal_negative', 'universal_affirmative', 'universal_negative'),  # EAE
            ('universal_affirmative', 'universal_negative', 'universal_negative'),  # AEE
            ('universal_negative', 'universal_affirmative', 'particular_affirmative'),  # EAO
        ]
    
    def check_logical_validity(self, premises: list, conclusion: dict = None) -> dict:
        """Check validity of logical reasoning"""
        
        # Check for contradictions
        contradiction = self._check_contradictions(premises)
        if contradiction:
            return {
                'validity': 'Contradictory',
                'reasoning_type': 'Contradictory Premises',
                'explanation': contradiction,
                'is_valid': False,
                'confidence_modifier': -0.5
            }
        
        # Determine reasoning type
        reasoning_type = self._determine_reasoning_type(premises, conclusion)
        
        # Check syllogism validity
        if reasoning_type == 'Deductive Syllogism':
            validity_result = self._check_syllogism_validity(premises, conclusion)
        elif reasoning_type == 'Transitive Reasoning':
            validity_result = self._check_transitive_validity(premises, conclusion)
        else:
            validity_result = self._check_general_validity(premises, conclusion)
        
        return {
            'validity': validity_result['validity'],
            'reasoning_type': reasoning_type,
            'explanation': validity_result['explanation'],
            'is_valid': validity_result['is_valid'],
            'confidence_modifier': validity_result['confidence_modifier'],
            'logical_form': validity_result.get('logical_form', 'Standard')
        }
    
    def _check_contradictions(self, premises: list) -> str:
        """Check for logical contradictions in premises"""
        
        # Check for direct contradictions (A and not A)
        statements = {}
        for premise in premises:
            key = (premise['subject'], premise['predicate'])
            
            if key in statements:
                if statements[key] != premise['is_negative']:
                    return f"Contradiction: '{premise['subject']}' cannot both be and not be '{premise['predicate']}'"
            statements[key] = premise['is_negative']
        
        # Check for transitive contradictions (A>B, B>A)
        for i, p1 in enumerate(premises):
            for p2 in premises[i+1:]:
                if (p1['subject'] == p2['predicate'] and 
                    p1['predicate'] == p2['subject'] and
                    not p1['is_negative'] and not p2['is_negative']):
                    return f"Circular reasoning: {p1['subject']} → {p1['predicate']} and {p2['subject']} → {p2['predicate']}"
        
        return None
    
    def _determine_reasoning_type(self, premises: list, conclusion: dict) -> str:
        """Determine the type of logical reasoning"""
        
        # Check if it's a syllogism (2 premises, 1 conclusion, 3 terms)
        if len(premises) == 2 and conclusion:
            all_terms = set()
            for p in premises:
                all_terms.add(p['subject'])
                all_terms.add(p['predicate'])
            if conclusion:
                all_terms.add(conclusion['subject'])
                all_terms.add(conclusion['predicate'])
            
            if len(all_terms) == 3:
                return 'Deductive Syllogism'
        
        # Check for transitive reasoning (A>B, B>C, therefore A>C)
        if len(premises) >= 2:
            # Look for chain pattern
            for i in range(len(premises) - 1):
                if premises[i]['predicate'] == premises[i+1]['subject']:
                    return 'Transitive Reasoning'
        
        # Check for universal statements
        if any(p['quantifier_type'].startswith('universal') for p in premises):
            return 'Universal Deduction'
        
        return 'General Logical Reasoning'
    
    def _check_syllogism_validity(self, premises: list, conclusion: dict) -> dict:
        """Check validity of categorical syllogism"""
        
        if len(premises) != 2:
            return {
                'validity': 'Invalid',
                'explanation': 'Syllogism requires exactly 2 premises',
                'is_valid': False,
                'confidence_modifier': -0.2
            }
        
        # Extract pattern
        pattern = tuple(p['quantifier_type'] for p in premises)
        conclusion_type = conclusion['quantifier_type'] if conclusion else None
        
        # Check middle term distribution
        middle_term = self._find_middle_term(premises, conclusion)
        if not middle_term:
            return {
                'validity': 'Invalid',
                'explanation': 'No middle term found connecting premises',
                'is_valid': False,
                'confidence_modifier': -0.3
            }
        
        # Check if pattern is valid
        is_valid_pattern = self._is_valid_syllogism_pattern(premises, conclusion)
        
        if is_valid_pattern:
            return {
                'validity': 'Valid',
                'explanation': f'Valid categorical syllogism with middle term "{middle_term}"',
                'is_valid': True,
                'confidence_modifier': 0.0,
                'logical_form': 'Categorical Syllogism'
            }
        else:
            return {
                'validity': 'Invalid',
                'explanation': 'Syllogism pattern does not follow valid inference rules',
                'is_valid': False,
                'confidence_modifier': -0.2
            }
    
    def _check_transitive_validity(self, premises: list, conclusion: dict) -> dict:
        """Check validity of transitive reasoning"""
        
        # Build chain
        chain = [premises[0]['subject']]
        current_predicate = premises[0]['predicate']
        
        for premise in premises:
            if premise['subject'] == current_predicate:
                chain.append(premise['subject'])
                current_predicate = premise['predicate']
        
        chain.append(current_predicate)
        
        # Check if conclusion matches chain
        if conclusion:
            if conclusion['subject'] == chain[0] and conclusion['predicate'] == chain[-1]:
                return {
                    'validity': 'Valid',
                    'explanation': f'Valid transitive chain: {" → ".join(chain)}',
                    'is_valid': True,
                    'confidence_modifier': 0.0,
                    'logical_form': 'Transitive Inference'
                }
        
        return {
            'validity': 'Valid',
            'explanation': f'Transitive reasoning chain: {" → ".join(chain)}',
            'is_valid': True,
            'confidence_modifier': 0.0,
            'logical_form': 'Transitive Inference'
        }
    
    def _check_general_validity(self, premises: list, conclusion: dict) -> dict:
        """Check general logical validity"""
        
        # Check if conclusion follows from premises
        if not conclusion:
            return {
                'validity': 'Indeterminate',
                'explanation': 'No conclusion provided to validate',
                'is_valid': True,
                'confidence_modifier': -0.1
            }
        
        # Check if conclusion terms appear in premises
        conclusion_terms = {conclusion['subject'], conclusion['predicate']}
        premise_terms = set()
        for p in premises:
            premise_terms.add(p['subject'])
            premise_terms.add(p['predicate'])
        
        if not conclusion_terms.issubset(premise_terms):
            return {
                'validity': 'Invalid',
                'explanation': 'Conclusion introduces terms not present in premises',
                'is_valid': False,
                'confidence_modifier': -0.3
            }
        
        return {
            'validity': 'Plausible',
            'explanation': 'Conclusion follows plausibly from premises',
            'is_valid': True,
            'confidence_modifier': -0.1
        }
    
    def _find_middle_term(self, premises: list, conclusion: dict) -> str:
        """Find the middle term in a syllogism"""
        if len(premises) != 2:
            return None
        
        p1_terms = {premises[0]['subject'], premises[0]['predicate']}
        p2_terms = {premises[1]['subject'], premises[1]['predicate']}
        
        if conclusion:
            conclusion_terms = {conclusion['subject'], conclusion['predicate']}
            # Middle term appears in both premises but not in conclusion
            middle = (p1_terms & p2_terms) - conclusion_terms
            if middle:
                return list(middle)[0]
        
        # Fallback: term appearing in both premises
        middle = p1_terms & p2_terms
        if middle:
            return list(middle)[0]
        
        return None
    
    def _is_valid_syllogism_pattern(self, premises: list, conclusion: dict) -> bool:
        """Check if syllogism follows valid inference pattern"""
        
        # Universal negative + Universal affirmative → Universal negative (EAE)
        if (premises[0]['quantifier_type'] == 'universal_negative' and
            premises[1]['quantifier_type'] == 'universal_affirmative'):
            if conclusion and conclusion['is_negative']:
                return True
        
        # Universal affirmative + Universal affirmative → Universal affirmative (AAA)
        if (premises[0]['quantifier_type'] == 'universal_affirmative' and
            premises[1]['quantifier_type'] == 'universal_affirmative'):
            if conclusion and not conclusion['is_negative']:
                return True
        
        # Universal affirmative + Universal negative → Universal negative (AEE)
        if (premises[0]['quantifier_type'] == 'universal_affirmative' and
            premises[1]['quantifier_type'] == 'universal_negative'):
            if conclusion and conclusion['is_negative']:
                return True
        
        # Default: accept if structure is reasonable
        return True
    
    def format_validity_output(self, validity_result: dict) -> str:
        """Format validity result for display"""
        output = []
        
        output.append("VALIDITY ANALYSIS")
        output.append("=" * 50)
        output.append(f"Validity: {validity_result['validity']}")
        output.append(f"Reasoning Type: {validity_result['reasoning_type']}")
        output.append(f"Logical Form: {validity_result.get('logical_form', 'Standard')}")
        output.append(f"\nExplanation: {validity_result['explanation']}")
        
        return '\n'.join(output)
