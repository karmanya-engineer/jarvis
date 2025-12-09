# knowledge_base.py - optimized version
import faiss
import numpy as np

class OptimizedKnowledgeBase:
    def __init__(self):
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2', device='cuda')
        self.knowledge = self.load_knowledge()
        self.index = self.build_faiss_index()
        
    def build_faiss_index(self):
        """Use FAISS for efficient similarity search"""
        dimension = self.encoder.get_sentence_embedding_dimension()
        index = faiss.IndexFlatIP(dimension)
        
        # Add all embeddings to the index
        all_embeddings = np.concatenate([
            self.embeddings['facts'],
            self.embeddings['qa_questions']
        ])
        
        index.add(all_embeddings)
        return index
        
    def retrieve_relevant_knowledge(self, query: str, top_n: int = 3):
        """FAISS-accelerated retrieval"""
        query_embedding = self.encoder.encode(query)
        distances, indices = self.index.search(np.array([query_embedding]), top_n)
        
        results = {'facts': [], 'qa': []}
        for i, idx in enumerate(indices[0]):
            if idx < len(self.knowledge['facts']):
                results['facts'].append(self.knowledge['facts'][idx])
            else:
                qa_idx = idx - len(self.knowledge['facts'])
                results['qa'].append(self.knowledge['qa'][qa_idx])
                
        return results