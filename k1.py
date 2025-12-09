# monitoring.py - enhanced version
from prometheus_client import Summary, Counter
from datetime import datetime
import time

class EnhancedMonitor:
    REQUEST_TIME = Summary('request_processing_seconds', 'Time spent processing request')
    MODEL_LOAD_TIME = Summary('model_loading_seconds', 'Time spent loading models')
    CACHE_HITS = Counter('cache_hits_total', 'Total cache hits')
    
    @staticmethod
    def track_model_performance(model_name):
        def decorator(f):
            def wrapper(*args, **kwargs):
                start_time = time.time()
                result = f(*args, **kwargs)
                latency = time.time() - start_time
                
                # Log performance metrics
                MODEL_LOAD_TIME.labels(model=model_name).observe(latency)
                return result
            return wrapper
        return decorator
    
    @staticmethod
    def track_user_interaction(user_id):
        """Track user behavior patterns"""
        # Implement detailed user analytics
        pass