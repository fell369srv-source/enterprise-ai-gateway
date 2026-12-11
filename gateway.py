from flask import Flask, request, jsonify
from functools import wraps
import jwt
import time

app = Flask(__name__)

class RateLimiter:
    def __init__(self, limit: int, window: int):
        self.limit = limit
        self.window = window
        self.requests: Dict[str, List[float]] = {}
        
    def allow(self, client_id: str) -> bool:
        now = time.time()
        self.requests[client_id] = [t for t in self.requests.get(client_id, []) if now - t < self.window]
        return len(self.requests[client_id]) < self.limit

rate_limiter = RateLimiter(100, 3600)

@app.route('/api/v1/chat', methods=['POST'])
def chat():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    client_id = jwt.decode(token, 'secret', algorithms=['HS256'])['client_id']
    
    if not rate_limiter.allow(client_id):
        return jsonify({'error': 'Rate limit exceeded'}), 429
        
    return jsonify({'message': 'Response from model'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
