"""
Reasoning Visualizer
Generates visual representations of reasoning chains
"""
import re

class ReasoningVisualizer:
    def generate_reasoning_graph(self, reasoning_steps: list, query_type: str) -> dict:
        """Generate visual graph structure from reasoning steps"""
        
        graph = {
            'type': query_type,
            'nodes': [],
            'edges': [],
            'steps': [],
            'visualization': ''
        }
        
        if query_type == 'mathematical':
            graph = self._visualize_math(reasoning_steps)
        elif query_type == 'logical':
            graph = self._visualize_logic(reasoning_steps)
        elif query_type == 'decision':
            graph = self._visualize_decision(reasoning_steps)
        else:
            graph = self._visualize_generic(reasoning_steps)
        
        return graph
    
    def _visualize_math(self, steps: list) -> dict:
        """Visualize mathematical computation steps"""
        nodes = []
        edges = []
        viz_lines = []
        
        for i, step in enumerate(steps):
            node_id = f"step_{i}"
            nodes.append({'id': node_id, 'label': step, 'type': 'computation'})
            
            if i > 0:
                edges.append({'from': f"step_{i-1}", 'to': node_id})
            
            viz_lines.append(f"Step {i+1}: {step}")
        
        return {
            'type': 'mathematical',
            'nodes': nodes,
            'edges': edges,
            'steps': steps,
            'visualization': '\n'.join(viz_lines)
        }
    
    def _visualize_logic(self, steps: list) -> dict:
        """Visualize logical reasoning chain"""
        nodes = []
        edges = []
        viz_lines = ["Logical Chain:"]
        
        # Extract entities and relationships
        for i, step in enumerate(steps):
            entities = re.findall(r'\b[A-Z]\b', step)
            if '>' in step:
                parts = step.split('>')
                for j in range(len(parts)-1):
                    entity1 = parts[j].strip()
                    entity2 = parts[j+1].strip()
                    nodes.append({'id': entity1, 'label': entity1, 'type': 'entity'})
                    nodes.append({'id': entity2, 'label': entity2, 'type': 'entity'})
                    edges.append({'from': entity1, 'to': entity2, 'label': '>'})
                    viz_lines.append(f"{entity1} -> {entity2}")
        
        return {
            'type': 'logical',
            'nodes': nodes,
            'edges': edges,
            'steps': steps,
            'visualization': '\n'.join(viz_lines)
        }
    
    def _visualize_decision(self, steps: list) -> dict:
        """Visualize decision tree"""
        return {
            'type': 'decision',
            'nodes': [{'id': f"option_{i}", 'label': step} for i, step in enumerate(steps)],
            'edges': [],
            'steps': steps,
            'visualization': '\n'.join([f"• {step}" for step in steps])
        }
    
    def _visualize_generic(self, steps: list) -> dict:
        """Generic step visualization"""
        return {
            'type': 'generic',
            'nodes': [],
            'edges': [],
            'steps': steps,
            'visualization': '\n'.join([f"{i+1}. {step}" for i, step in enumerate(steps)])
        }
