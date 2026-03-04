"""
Decision Simulation Engine
Analyzes scenarios and provides trade-off analysis
"""

class DecisionSimulator:
    def simulate_decision_scenarios(self, query: str, query_lower: str) -> dict:
        """Simulate multiple scenarios for decision queries"""
        
        scenarios = []
        
        # Rent vs Buy
        if 'rent' in query_lower and 'buy' in query_lower:
            scenarios = [
                {
                    'option': 'Rent',
                    'pros': ['Lower upfront cost', 'Flexibility to move', 'No maintenance costs', 'No property tax'],
                    'cons': ['No equity building', 'Rent increases', 'No tax benefits', 'Limited customization'],
                    'best_for': 'Short-term stay (< 3 years), uncertain future, limited savings'
                },
                {
                    'option': 'Buy',
                    'pros': ['Build equity', 'Tax deductions', 'Fixed mortgage payment', 'Full control'],
                    'cons': ['High upfront cost', 'Maintenance responsibility', 'Less flexibility', 'Market risk'],
                    'best_for': 'Long-term stay (5+ years), stable income, sufficient down payment'
                }
            ]
        
        # Save vs Invest
        elif 'save' in query_lower and 'invest' in query_lower:
            scenarios = [
                {
                    'option': 'Save (High-yield savings)',
                    'pros': ['No risk', 'Liquid/accessible', 'FDIC insured', 'Predictable returns'],
                    'cons': ['Low returns (2-4%)', 'Inflation risk', 'Opportunity cost'],
                    'best_for': 'Emergency fund, short-term goals (< 2 years), risk-averse'
                },
                {
                    'option': 'Invest (Stocks/Bonds)',
                    'pros': ['Higher returns (7-10% avg)', 'Beats inflation', 'Compound growth', 'Diversification'],
                    'cons': ['Market volatility', 'Risk of loss', 'Less liquid', 'Requires knowledge'],
                    'best_for': 'Long-term goals (5+ years), risk tolerance, wealth building'
                }
            ]
        
        # Flight vs Train
        elif 'flight' in query_lower and 'train' in query_lower:
            scenarios = [
                {
                    'option': 'Flight',
                    'pros': ['Fastest for long distances', 'More destinations', 'Frequent schedules'],
                    'cons': ['Airport hassles', 'Security delays', 'Environmental impact', 'Extra costs'],
                    'best_for': 'Long distances (> 500km), time-sensitive, international'
                },
                {
                    'option': 'Train',
                    'pros': ['City-center to city-center', 'More comfortable', 'Scenic views', 'Work-friendly'],
                    'cons': ['Slower for long distances', 'Limited routes', 'Can be expensive'],
                    'best_for': 'Medium distances (100-500km), comfort priority, environmental concern'
                }
            ]
        
        # Automate vs Hire
        elif 'automate' in query_lower and 'hire' in query_lower:
            scenarios = [
                {
                    'option': 'Automate',
                    'pros': ['24/7 operation', 'Consistent quality', 'Long-term cost savings', 'Scalable'],
                    'cons': ['High initial investment', 'Maintenance costs', 'Job displacement', 'Inflexible'],
                    'best_for': 'Repetitive tasks, high volume, long-term operations'
                },
                {
                    'option': 'Hire Workers',
                    'pros': ['Flexibility', 'Human judgment', 'Customer relations', 'Adaptability'],
                    'cons': ['Higher ongoing costs', 'Training needed', 'Human error', 'Turnover'],
                    'best_for': 'Creative work, customer-facing roles, variable demand'
                }
            ]
        
        # Online vs Classroom
        elif 'online' in query_lower and 'classroom' in query_lower:
            scenarios = [
                {
                    'option': 'Online Learning',
                    'pros': ['Flexible schedule', 'Learn at own pace', 'Lower cost', 'Access anywhere'],
                    'cons': ['Requires self-discipline', 'Less interaction', 'Technical issues', 'Isolation'],
                    'best_for': 'Self-motivated learners, working professionals, remote locations'
                },
                {
                    'option': 'Classroom Learning',
                    'pros': ['Structured environment', 'Immediate feedback', 'Social interaction', 'Hands-on activities'],
                    'cons': ['Fixed schedule', 'Commute time', 'Higher cost', 'Less flexibility'],
                    'best_for': 'Traditional learners, hands-on subjects, networking opportunities'
                }
            ]
        
        if not scenarios:
            return None
        
        # Generate recommendation
        recommendation = self._generate_recommendation(scenarios, query_lower)
        
        return {
            'scenarios': scenarios,
            'comparison_table': self._format_comparison_table(scenarios),
            'recommendation': recommendation
        }
    
    def _format_comparison_table(self, scenarios: list) -> str:
        """Format scenarios as comparison table"""
        table = "\n## 📊 Comparison Table\n\n"
        table += "| Aspect | " + " | ".join([s['option'] for s in scenarios]) + " |\n"
        table += "|" + "---|" * (len(scenarios) + 1) + "\n"
        
        # Pros row
        table += "| **Pros** | "
        for s in scenarios:
            table += "<br>".join(s['pros'][:3]) + " | "
        table += "\n"
        
        # Cons row
        table += "| **Cons** | "
        for s in scenarios:
            table += "<br>".join(s['cons'][:3]) + " | "
        table += "\n"
        
        # Best for row
        table += "| **Best For** | "
        for s in scenarios:
            table += s['best_for'] + " | "
        table += "\n"
        
        return table
    
    def _generate_recommendation(self, scenarios: list, query_lower: str) -> str:
        """Generate contextual recommendation"""
        # Extract context clues from query
        if '2 years' in query_lower or 'short term' in query_lower:
            return f"**Recommendation:** {scenarios[0]['option']} - Better for short-term situations."
        elif 'long term' in query_lower or '5 years' in query_lower:
            return f"**Recommendation:** {scenarios[-1]['option']} - Better for long-term commitment."
        elif 'uncertainty' in query_lower or 'unsure' in query_lower:
            return f"**Recommendation:** {scenarios[0]['option']} - Safer choice during uncertainty."
        else:
            return "**Recommendation:** Choice depends on your specific situation, timeline, and priorities. Consider the factors above."
