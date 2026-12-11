# Enterprise AI Gateway

Production AI gateway for enterprise environments with authentication, rate limiting, and model routing.

## Features

- JWT authentication
- Rate limiting per client
- Model routing (cost-based, latency-based)
- Request/response logging
- Circuit breaker pattern

## Configuration

```env
AUTH_SECRET=your-secret
RATE_LIMIT=100/hour
DEFAULT_MODEL=gpt-4-turbo
```
