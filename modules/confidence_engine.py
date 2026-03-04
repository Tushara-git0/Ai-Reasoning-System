"""
Confidence Explanation Engine
Computes and explains confidence scores with logical reasoning support
"""

class ConfidenceEngine:
    def compute_confidence(self, query_type: str, reasoning_quality: dict, safety_result: dict, validity_result: dict = None) -> dict:
        """Compute confidence score with explanation"""
        
        base_confidence = {
            'mathematical': 0.95,
            'logical': 0.90,
            'factual': 0.85,
            'scientific': 0.80,
            'decision': 0.70,
            'conceptual': 0.75,
            'pattern': 0.85,
            'general': 0.60
        }.get(query_type, 0.50)
        
        confidence = base_confidence
        factors = []
        
        # Safety penalties
        if not safety_result['is_safe']:
            confidence -= safety_result['confidence_penalty']
            factors.append(f"Safety issue detected: {', '.join(safety_result['warnings'])}")
        
        # Validity adjustments for logical queries
        if validity_result:
            confidence += validity_result.get('confidence_modifier', 0.0)
            
            if validity_result['validity'] == 'Valid':
                confidence = 1.0
                factors.append(f"Valid {validity_result['reasoning_type']} - deductive certainty")
            elif validity_result['validity'] == 'Contradictory':
                confidence = 0.0
                factors.append("Contradictory premises detected")
            elif validity_result['validity'] == 'Invalid':
                confidence = max(0.3, confidence - 0.4)
                factors.append(f"Invalid reasoning pattern: {validity_result['explanation']}")
            else:
                factors.append(f"{validity_result['reasoning_type']}: {validity_result['explanation']}")
        
        # Reasoning quality adjustments
        if reasoning_quality.get('has_builtin_solver'):
            confidence += 0.05
            factors.append("Built-in solver used (high accuracy)")
        
        if reasoning_quality.get('complexity') == 'high':
            confidence -= 0.10
            factors.append("High complexity query (increased uncertainty)")
        
        if reasoning_quality.get('ambiguous'):
            confidence -= 0.15
            factors.append("Ambiguous phrasing detected")
        
        if reasoning_quality.get('context_dependent'):
            confidence -= 0.10
            factors.append("Answer depends on context/assumptions")
        
        confidence = max(0.0, min(1.0, confidence))
        
        explanation = self.generate_confidence_explanation(
            confidence, 
            validity_result['reasoning_type'] if validity_result else query_type,
            validity_result['validity'] if validity_result else 'N/A'
        )
        
        return {
            'score': round(confidence, 2),
            'level': self._get_confidence_level(confidence),
            'factors': factors,
            'explanation': explanation
        }
    
    def generate_confidence_explanation(self, score: float, reasoning_type: str, validity_status: str) -> str:
        """Generate detailed confidence explanation based on reasoning type and validity"""
        
        explanation = f"Confidence: {int(score*100)}% ({self._get_confidence_level(score)})\n\n"
        
        if reasoning_type == 'Deductive Syllogism' and validity_status == 'Valid':
            explanation += "REASONING JUSTIFICATION:\n"
            explanation += "- Deductive reasoning with valid syllogism structure\n"
            explanation += "- Conclusion follows necessarily from premises\n"
            explanation += "- Confidence: 100% (Logical certainty)\n"
        elif reasoning_type == 'Transitive Reasoning' and validity_status == 'Valid':
            explanation += "REASONING JUSTIFICATION:\n"
            explanation += "- Valid transitive inference chain\n"
            explanation += "- Each step follows logically from previous\n"
            explanation += "- Confidence: 100% (Deductive certainty)\n"
        elif validity_status == 'Contradictory':
            explanation += "REASONING JUSTIFICATION:\n"
            explanation += "- Contradictory premises detected\n"
            explanation += "- No valid conclusion can be drawn\n"
            explanation += "- Confidence: 0% (Logical impossibility)\n"
        elif validity_status == 'Invalid':
            explanation += "REASONING JUSTIFICATION:\n"
            explanation += "- Invalid logical structure\n"
            explanation += "- Conclusion does not follow from premises\n"
            explanation += f"- Confidence: {int(score*100)}% (Low due to invalid reasoning)\n"
        elif reasoning_type in ['Universal Deduction', 'General Logical Reasoning']:
            if score >= 0.80:
                explanation += "REASONING JUSTIFICATION:\n"
                explanation += "- Probabilistic reasoning from general principles\n"
                explanation += "- Strong logical support from premises\n"
                explanation += f"- Confidence: {int(score*100)}% (High probability)\n"
            else:
                explanation += "REASONING JUSTIFICATION:\n"
                explanation += "- Context-dependent reasoning\n"
                explanation += "- Conclusion depends on assumptions\n"
                explanation += f"- Confidence: {int(score*100)}% (Moderate certainty)\n"
        else:
            explanation += "Standard confidence for this query type."
        
        return explanation
    
    def _get_confidence_level(self, score: float) -> str:
        """Convert score to human-readable level"""
        if score >= 0.90:
            return 'Very High'
        elif score >= 0.75:
            return 'High'
        elif score >= 0.60:
            return 'Medium'
        elif score >= 0.40:
            return 'Low'
        else:
            return 'Very Low'
