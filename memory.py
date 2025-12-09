import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import numpy as np
from collections import deque
from sentence_transformers import SentenceTransformer

class ConversationMemory:
    def __init__(self, max_context_length: int = 10):
        self.memory = {}
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        self.max_context_length = max_context_length
        
    def store_interaction(self, user_id: str, user_message: str, ai_response: str,
                         timestamp: datetime, metadata: Optional[Dict] = None):
        """Store a conversation interaction"""
        if user_id not in self.memory:
            self.memory[user_id] = {
                'conversation': deque(maxlen=self.max_context_length),
                'embeddings': []
            }
            
        interaction = {
            'user_message': user_message,
            'ai_response': ai_response,
            'timestamp': timestamp.isoformat(),
            'metadata': metadata or {}
        }
        
        self.memory[user_id]['conversation'].append(interaction)
        
        # Store embedding for semantic search
        message_embedding = self.encoder.encode(user_message)
        self.memory[user_id]['embeddings'].append({
            'embedding': message_embedding,
            'index': len(self.memory[user_id]['conversation']) - 1
        })
    
    def get_context(self, user_id: str, window: int = 5) -> List[Dict]:
        """Get recent conversation context"""
        if user_id not in self.memory:
            return []
            
        return list(self.memory[user_id]['conversation'])[-window:]
    
    def semantic_search(self, user_id: str, query: str, top_n: int = 3) -> List[Dict]:
        """Find semantically similar past interactions"""
        if user_id not in self.memory:
            return []
            
        query_embedding = self.encoder.encode(query)
        embeddings = self.memory[user_id]['embeddings']
        
        if not embeddings:
            return []
            
        # Calculate similarities
        embedding_matrix = np.array([e['embedding'] for e in embeddings])
        similarities = cosine_similarity([query_embedding], embedding_matrix)[0]
        
        # Get top matches
        top_indices = np.argsort(similarities)[-top_n:][::-1]
        results = []
        
        for idx in top_indices:
            mem_idx = embeddings[idx]['index']
            interaction = self.memory[user_id]['conversation'][mem_idx]
            results.append({
                'similarity': similarities[idx],
                'interaction': interaction
            })
            
        return results
    
    # ... additional memory methods ...