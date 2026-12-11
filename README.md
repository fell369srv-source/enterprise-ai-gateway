# Enterprise AI Gateway

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/Flask-3.0+-green?style=for-the-badge" alt="Flask">
  <img src="https://img.shields.io/badge/Security-JWT%20%7C%20Rate%20Limiting%20%7C%20Circuit%20Breaker-orange?style=for-the-badge" alt="Security">
  <br>
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#usage">Usage</a> •
  <a href="#monitoring">Monitoring</a>
</div>

---

## 🎯 What is this?

**Production AI gateway** for enterprise environments with authentication, rate limiting, model routing, and circuit breaker pattern.

## ✨ Features

- ✅ **JWT authentication** for secure access
- ✅ **Rate limiting** per client (configurable)
- ✅ **Model routing** (cost-based, latency-based)
- ✅ **Request/response logging** for audit
- ✅ **Circuit breaker pattern** for resilience
- ✅ **Health checks** for load balancers

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│              Enterprise AI Gateway                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │              Load Balancer                        │  │
│  └────────────────────┬─────────────────────────────┘  │
│                       │                                 │
│              ┌────────▼────────┐                       │
│              │   JWT Auth      │                       │
│              │   Middleware    │                       │
│              └────────┬────────┘                       │
│                       │                                 │
│              ┌────────▼────────┐                       │
│              │  Rate Limiter   │                       │
│              │  (100 req/hr)   │                       │
│              └────────┬────────┘                       │
│                       │                                 │
│              ┌────────▼────────┐                       │
│              │  Model Router   │                       │
│              │  (Cost/Latency) │                       │
│              └────────┬────────┘                       │
│                       │                                 │
│        ┌──────────────┼──────────────┐                 │
│        │              │              │                 │
│        ▼              ▼              ▼                 │
│   ┌────────┐    ┌────────┐    ┌────────┐              │
│   │ GPT-4  │    │ Claude │    │  Llama │              │
│   │ (High) │    │ (Med)  │    │ (Low)  │              │
│   └────────┘    └────────┘    └────────┘              │
│                                                        │
└─────────────────────────────────────────────────────────┘
```

## 🔐 Security Features

| Feature | Description | Status |
|---------|-------------|--------|
| JWT Authentication | Bearer token validation | ✅ Active |
| Rate Limiting | 100 requests/hour per client | ✅ Active |
| Request Logging | Full audit trail | ✅ Active |
| Circuit Breaker | Auto-failover on errors | ✅ Active |

## 🚀 Quick Start

```bash
# Install dependencies
pip install flask pyjwt

# Configure environment
export AUTH_SECRET=your-secret-key
export RATE_LIMIT=100/hour
export DEFAULT_MODEL=gpt-4-turbo

# Run the gateway
python gateway.py
```

## 💻 API Usage

```bash
# Get a JWT token
curl -X POST http://localhost:8080/api/v1/auth   -H "Content-Type: application/json"   -d '{"client_id": "your-client-id"}'

# Make a request with authentication
curl -X POST http://localhost:8080/api/v1/chat   -H "Authorization: Bearer YOUR_JWT_TOKEN"   -H "Content-Type: application/json"   -d '{"message": "Hello, AI!"}'
```

## 📊 Rate Limiting Configuration

| Tier | Requests/Hour | Burst |
|------|---------------|-------|
| Free | 100 | 10 |
| Pro | 1000 | 100 |
| Enterprise | 10000 | 1000 |

## 🔧 Model Routing Strategy

```python
# Cost-based routing
ROUTING_STRATEGY = {
    'cost_optimized': ['llama-7b', 'mistral-7b', 'gpt-3.5'],
    'balanced': ['gpt-4-turbo', 'claude-3'],
    'performance': ['gpt-4o', 'claude-3-opus']
}
```

## 📈 Monitoring

| Metric | Endpoint | Description |
|--------|----------|-------------|
| Health | `/health` | Gateway health status |
| Metrics | `/metrics` | Request counts, latencies |
| Logs | `/logs` | Recent request logs |

---

<div align="center">
  <strong>Built by Felipe Bianchi</strong> •
  <a href="https://github.com/fell369srv-source">GitHub</a> •
  <a href="mailto:felipecesarbianchi@gmail.com">Email</a>
</div>
