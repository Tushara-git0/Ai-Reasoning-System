"""
Logical Form Generator Module
Converts natural language premises into formal logical structures
"""
import re

class LogicalFormGenerator:
    def __init__(self):
        self.universal_quantifiers = ['all', 'every', 'each', 'any']
        self.negative_quantifiers = ['no', 'none', 'not']
        self.particular_quantifiers = ['some', 'few', 'many']
        
    def generate_logical_structure(self, premises: list, conclusion: str = None) -> dict:
        """Generate formal logical structure from premises"""
        
        premise_structures = []
        for i, premise in enumerate(premises, 1):
            structure = self._parse_premise(premise)
            structure['premise_number'] = i
            premise_structures.append(structure)
        
        conclusion_structure = None
        if conclusion:
            conclusion_structure = self._parse_premise(conclusion)
        
        # Determine logic type
        logic_type = self._determine_logic_type(premise_structures)
        
        # Generate symbolic form
        symbolic_form = self._generate_symbolic_form(premise_structures, conclusion_structure)
        
        return {
            'premises': premise_structures,
            'conclusion': conclusion_structure,
            'symbolic_form': symbolic_form,
            'logic_type': logic_type,
            'terms': self._extract_terms(premise_structures, conclusion_structure)
        }
    
    def _parse_premise(self, premise: str) -> dict:
        """Parse a single premise into logical components"""
        premise_lower = premise.lower().strip()
        
        # Detect quantifier type
        quantifier_type = 'particular'
        quantifier = None
        
        for q in self.universal_quantifiers:
            if premise_lower.startswith(q + ' '):
                quantifier_type = 'universal_affirmative'
                quantifier = q
                break
        
        for q in self.negative_quantifiers:
            if premise_lower.startswith(q + ' '):
                quantifier_type = 'universal_negative'
                quantifier = q
                break
        
        for q in self.particular_quantifiers:
            if premise_lower.startswith(q + ' '):
                quantifier_type = 'particular_affirmative'
                quantifier = q
                break
        
        # Extract subject and predicate
        subject, predicate = self._extract_subject_predicate(premise_lower, quantifier)
        
        # Check for negation
        is_negative = any(neg in premise_lower for neg in ['not', 'no', 'none'])
        
        return {
            'original': premise,
            'quantifier_type': quantifier_type,
            'quantifier': quantifier,
            'subject': subject,
            'predicate': predicate,
            'is_negative': is_negative
        }
    
    def _extract_subject_predicate(self, premise: str, quantifier: str) -> tuple:
        """Extract subject and predicate from premise"""
        # Remove quantifier
        if quantifier:
            premise = premise.replace(quantifier, '', 1).strip()
        
        # Common patterns
        if ' are ' in premise:
            parts = premise.split(' are ', 1)
            subject = parts[0].strip()
            predicate = parts[1].strip()
        elif ' is ' in premise:
            parts = premise.split(' is ', 1)
            subject = parts[0].strip()
            predicate = parts[1].strip()
        else:
            # Fallback: split at first verb
            words = premise.split()
            subject = words[0] if words else ''
            predicate = ' '.join(words[1:]) if len(words) > 1 else ''
        
        return subject, predicate
    
    def _determine_logic_type(self, premises: list) -> str:
        """Determine the type of logical reasoning"""
        types = [p['quantifier_type'] for p in premises]
        
        if all('universal' in t for t in types):
            if any('negative' in t for t in types):
                return 'Universal Negative Syllogism'
            return 'Universal Affirmative Syllogism'
        elif any('particular' in t for t in types):
            return 'Particular Syllogism'
        else:
            return 'Mixed Syllogism'
    
    def _generate_symbolic_form(self, premises: list, conclusion: dict) -> dict:
        """Generate symbolic logical form"""
        symbols = {}
        term_counter = 0
        term_map = {}
        
        def get_symbol(term):
            nonlocal term_counter
            if term not in term_map:
                term_map[term] = chr(65 + term_counter)  # A, B, C, ...
                term_counter += 1
            return term_map[term]
        
        premise_symbols = []
        for p in premises:
            subj_sym = get_symbol(p['subject'])
            pred_sym = get_symbol(p['predicate'])
            
            # Generate symbolic form based on quantifier type
            if p['quantifier_type'] == 'universal_affirmative':
                symbol = f"All {subj_sym} -> {pred_sym}"
            elif p['quantifier_type'] == 'universal_negative':
                symbol = f"All {subj_sym} -> NOT {pred_sym}"
            elif p['quantifier_type'] == 'particular_affirmative':
                symbol = f"Some {subj_sym} AND {pred_sym}"
            else:
                symbol = f"{subj_sym} subset {pred_sym}"
            
            premise_symbols.append({
                'premise_number': p['premise_number'],
                'symbol': symbol,
                'description': f"{p['subject']} → {p['predicate']}"
            })
        
        conclusion_symbol = None
        if conclusion:
            subj_sym = get_symbol(conclusion['subject'])
            pred_sym = get_symbol(conclusion['predicate'])
            
            if conclusion['is_negative']:
                conclusion_symbol = f"{subj_sym} -> NOT {pred_sym}"
            else:
                conclusion_symbol = f"{subj_sym} -> {pred_sym}"
        
        return {
            'premises': premise_symbols,
            'conclusion': conclusion_symbol,
            'term_mapping': term_map
        }
    
    def _extract_terms(self, premises: list, conclusion: dict) -> list:
        """Extract all unique terms from premises and conclusion"""
        terms = set()
        
        for p in premises:
            terms.add(p['subject'])
            terms.add(p['predicate'])
        
        if conclusion:
            terms.add(conclusion['subject'])
            terms.add(conclusion['predicate'])
        
        return sorted(list(terms))
    
    def format_logical_output(self, structure: dict) -> str:
        """Format logical structure for display"""
        output = []
        
        output.append("LOGICAL STRUCTURE")
        output.append("=" * 50)
        
        # Premises
        for i, premise in enumerate(structure['premises'], 1):
            output.append(f"\nPremise {i}: {premise['original']}")
            output.append(f"  Type: {premise['quantifier_type'].replace('_', ' ').title()}")
            output.append(f"  Subject: {premise['subject']}")
            output.append(f"  Predicate: {premise['predicate']}")
        
        # Conclusion
        if structure['conclusion']:
            output.append(f"\nConclusion: {structure['conclusion']['original']}")
        
        # Symbolic form
        output.append("\nSYMBOLIC FORM")
        output.append("-" * 50)
        for p in structure['symbolic_form']['premises']:
            output.append(f"Premise {p['premise_number']}: {p['symbol']}")
        
        if structure['symbolic_form']['conclusion']:
            output.append(f"Conclusion: {structure['symbolic_form']['conclusion']}")
        
        # Term mapping
        output.append("\nTERM MAPPING")
        output.append("-" * 50)
        for term, symbol in structure['symbolic_form']['term_mapping'].items():
            output.append(f"{symbol} = {term}")
        
        output.append(f"\nLogic Type: {structure['logic_type']}")
        
        return '\n'.join(output)
