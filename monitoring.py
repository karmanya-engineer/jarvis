import time
from datetime import datetime
from typing import Dict, Any
import logging
from prometheus_client import start_http_server, Counter, Gauge, Histogram

# Metrics
REQUEST_COUNT = Counter(
    'ai_request_count',
    'Total number of AI requests',
    ['mode', 'status']
)

REQUEST_LATENCY = Histogram(
    'ai_request_latency_seconds',
    'Latency of AI requests',
    ['mode']
)

ACTIVE_REQUESTS = Gauge(
    'ai_active_requests',
    'Number of currently processing requests'
)

class AIMonitor:
    def __init__(self, port: int = 8000):
        self.logger = logging.getLogger('ai_monitor')
        start_http_server(port)
        
    def track_request(self, mode: str):
        """Decorator to track AI requests"""
        def decorator(f):
            def wrapped(*args, **kwargs):
                start_time = time.time()
                ACTIVE_REQUESTS.inc()
                
                try:
                    result = f(*args, **kwargs)
                    REQUEST_COUNT.labels(mode=mode, status='success').inc()
                    return result
                except Exception as e:
                    REQUEST_COUNT.labels(mode=mode, status='error').inc()
                    self.logger.error(f"Request failed: {str(e)}")
                    raise
                finally:
                    latency = time.time() - start_time
                    REQUEST_LATENCY.labels(mode=mode).observe(latency)
                    ACTIVE_REQUESTS.dec()
            return wrapped
        return decorator
    
    def log_interaction(self, interaction: Dict[str, Any]):
        """Log detailed interaction data"""
        # In production, you'd send this to your analytics system
        self.logger.info(f"Interaction: {interaction}")