import json
from typing import Dict, List, Optional
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class KnowledgeBase:
    def __init__(self):
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        self.knowledge = self.load_knowledge()
        self.embeddings = self.precompute_embeddings()
        
    def load_knowledge(self) -> Dict:
        """Load knowledge from JSON files"""
        knowledge = {}
        try:
            with open('data/knowledge/facts.json') as f:
                knowledge['facts'] = json.load(f)
            with open('data/knowledge/qa_pairs.json') as f:
                knowledge['qa'] = json.load(f)
        except Exception as e:
            print(f"Error loading knowledge: {str(e)}")
            knowledge = {'facts': [], 'qa': []}
        return knowledge
    
    def precompute_embeddings(self) -> Dict:
        """Precompute embeddings for faster retrieval"""
        embeddings = {
            'facts': [],
            'qa_questions': []
        }
        
        # Encode facts
        if self.knowledge['facts']:
            fact_texts = [f['content'] for f in self.knowledge['facts']]
            embeddings['facts'] = self.encoder.encode(fact_texts)
        
        # Encode QA questions
        if self.knowledge['qa']:
            qa_questions = [q['question'] for q in self.knowledge['qa']]
            embeddings['qa_questions'] = self.encoder.encode(qa_questions)
            
        return embeddings
    
    def retrieve_relevant_knowledge(self, query: str, top_n: int = 3) -> Dict:
        """Semantic search for relevant knowledge"""
        query_embedding = self.encoder.encode(query)
        results = {'facts': [], 'qa': []}
        
        # Search facts
        if self.embeddings['facts']:
            similarities = cosine_similarity(
                [query_embedding],
                self.embeddings['facts']
            )[0]
            top_indices = np.argsort(similarities)[-top_n:][::-1]
            results['facts'] = [self.knowledge['facts'][i] for i in top_indices]
        
        # Search QA pairs
        if self.embeddings['qa_questions']:
            similarities = cosine_similarity(
                [query_embedding],
                self.embeddings['qa_questions']
            )[0]
            top_indices = np.argsort(similarities)[-top_n:][::-1]
            results['qa'] = [self.knowledge['qa'][i] for i in top_indices]
            
        return results
    
    # ... additional knowledge management methods ...