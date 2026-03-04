"""
Multi-Mode Response Generator
Supports Quick, Step-by-Step, Tutor, and Practice modes
"""
import random

class ModeHandler:
    def process_query(self, query: str, answer: str, reasoning_steps: list, mode: str = "quick") -> dict:
        """Process query based on selected mode"""
        
        if mode == "quick":
            return self._quick_mode(answer)
        elif mode == "step":
            return self._step_by_step_mode(answer, reasoning_steps)
        elif mode == "tutor":
            return self._tutor_mode(query, answer, reasoning_steps)
        elif mode == "practice":
            return self._practice_mode(query, answer)
        else:
            return self._quick_mode(answer)
    
    def _quick_mode(self, answer: str) -> dict:
        """Direct answer mode"""
        return {
            'mode': 'quick',
            'response': answer,
            'show_steps': False
        }
    
    def _step_by_step_mode(self, answer: str, steps: list) -> dict:
        """Detailed explanation mode"""
        response = "## Step-by-Step Solution\n\n"
        for i, step in enumerate(steps, 1):
            response += f"**Step {i}:** {step}\n\n"
        response += f"**Final Answer:** {answer}"
        
        return {
            'mode': 'step',
            'response': response,
            'show_steps': True,
            'steps': steps
        }
    
    def _tutor_mode(self, query: str, answer: str, steps: list) -> dict:
        """Socratic teaching mode - guides without revealing answer"""
        hints = []
        
        # Generate guiding questions based on query type
        if any(op in query for op in ['+', '-', '*', '/', '^']):
            hints = [
                "What operation should you perform first? (Remember PEMDAS/BODMAS)",
                "Can you break this into smaller parts?",
                "What's the first calculation you need to do?"
            ]
        elif '>' in query:
            hints = [
                "Can you arrange the entities in order?",
                "What does the '>' symbol tell you about the relationship?",
                "Who is at each end of the chain?"
            ]
        elif 'why' in query.lower():
            hints = [
                "Think about the underlying mechanism or principle.",
                "What physical/chemical process is involved?",
                "Can you identify cause and effect?"
            ]
        else:
            hints = [
                "What information do you already know about this topic?",
                "Can you break the question into smaller parts?",
                "What would you need to know to answer this?"
            ]
        
        response = "## 🎓 Tutor Mode\n\n"
        response += "Let me guide you to the answer:\n\n"
        for i, hint in enumerate(hints[:2], 1):
            response += f"**Question {i}:** {hint}\n\n"
        response += "\n*Think about these questions. Type 'reveal' to see the answer.*"
        
        return {
            'mode': 'tutor',
            'response': response,
            'hints': hints,
            'answer_hidden': True,
            'actual_answer': answer
        }
    
    def _practice_mode(self, query: str, answer: str) -> dict:
        """Generate similar practice question"""
        practice_q = self._generate_similar_question(query)
        
        response = f"## 📝 Practice Mode\n\n"
        response += f"**Original Question:** {query}\n"
        response += f"**Answer:** {answer}\n\n"
        response += f"**Practice Question:** {practice_q}\n\n"
        response += "*Try solving this similar problem!*"
        
        return {
            'mode': 'practice',
            'response': response,
            'practice_question': practice_q
        }
    
    def _generate_similar_question(self, query: str) -> str:
        """Generate a similar practice question"""
        import re
        
        # For math: change numbers
        nums = re.findall(r'\d+', query)
        if nums:
            new_query = query
            for num in nums:
                new_num = str(int(num) + random.randint(1, 10))
                new_query = new_query.replace(num, new_num, 1)
            return new_query
        
        # For logic: change entities
        entities = re.findall(r'\b[A-Z]\b', query)
        if entities:
            new_entities = ['P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W']
            new_query = query
            for i, entity in enumerate(entities):
                if i < len(new_entities):
                    new_query = new_query.replace(entity, new_entities[i])
            return new_query
        
        return "Try creating your own similar question!"
