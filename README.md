# User Order Microservices System 🚀

A production-ready microservices architecture demonstrating service isolation, inter-service communication, and scalable design patterns using FastAPI and REST APIs.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 Overview

This project implements a **microservices architecture** with two independently deployable services:

1. **User Service** - Manages user accounts, profiles, and authentication
2. **Order Service** - Handles order creation, processing, and management

Each service operates independently with its own database, API, and business logic, communicating through well-defined REST APIs.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        API Gateway (Optional)                │
└─────────────────────────────────────────────────────────────┘
                              │
                 ┌────────────┴────────────┐
                 │                         │
         ┌───────▼────────┐        ┌──────▼───────┐
         │  User Service  │◄──────►│Order Service │
         │   Port: 8001   │  REST  │  Port: 8002  │
         └───────┬────────┘  APIs  └──────┬───────┘
                 │                         │
         ┌───────▼────────┐        ┌──────▼───────┐
         │   Users DB     │        │  Orders DB   │
         │   (SQLite)     │        │  (SQLite)    │
         └────────────────┘        └──────────────┘
```

### Key Features

- ✅ **Service Isolation** - Each service has independent database and codebase
- ✅ **REST API Communication** - Services communicate via HTTP/REST
- ✅ **Independent Deployment** - Services can be deployed separately
- ✅ **Scalability** - Each service can scale independently
- ✅ **Health Monitoring** - Health check endpoints for each service
- ✅ **Auto Documentation** - Swagger UI for each service
- ✅ **Docker Support** - Containerized services with Docker Compose
- ✅ **Service Discovery** - Services discover each other via configuration
- ✅ **Error Handling** - Comprehensive error handling and retry logic
- ✅ **Data Consistency** - Proper handling of distributed transactions

## 📁 Project Structure

```
microservices-system/
│
├── user-service/              # User microservice
│   ├── app/
│   │   ├── main.py           # FastAPI application
│   │   ├── config.py         # Configuration
│   │   ├── models/           # Database models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── routes/           # API endpoints
│   │   ├── services/         # Business logic
│   │   └── database/         # Database setup
│   ├── tests/                # User service tests
│   ├── requirements.txt      # Dependencies
│   ├── Dockerfile           # Docker configuration
│   └── README.md            # User service docs
│
├── order-service/             # Order microservice
│   ├── app/
│   │   ├── main.py           # FastAPI application
│   │   ├── config.py         # Configuration
│   │   ├── models/           # Database models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── routes/           # API endpoints
│   │   ├── services/         # Business logic
│   │   ├── clients/          # User service client
│   │   └── database/         # Database setup
│   ├── tests/                # Order service tests
│   ├── requirements.txt      # Dependencies
│   ├── Dockerfile           # Docker configuration
│   └── README.md            # Order service docs
│
├── shared/                    # Shared utilities (optional)
│   └── utils/
│
├── docker-compose.yml        # Multi-service orchestration
├── .env.example             # Environment variables template
├── README.md                # This file
├── ARCHITECTURE.md          # Architecture documentation
├── API_INTEGRATION.md       # Inter-service communication guide
└── DEPLOYMENT.md            # Deployment guide
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Docker & Docker Compose (for containerized deployment)
- pip

### Option 1: Docker Compose (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/microservices-system.git
cd microservices-system

# Start all services
docker-compose up --build

# Services will be available at:
# User Service:  http://localhost:8001
# Order Service: http://localhost:8002
```

### Option 2: Manual Setup

```bash
# Terminal 1 - User Service
cd user-service
pip install -r requirements.txt
python -m app.main

# Terminal 2 - Order Service  
cd order-service
pip install -r requirements.txt
python -m app.main
```

## 📖 API Documentation

Once services are running, access interactive documentation:

### User Service
- **Swagger UI**: http://localhost:8001/docs
- **ReDoc**: http://localhost:8001/redoc

### Order Service
- **Swagger UI**: http://localhost:8002/docs
- **ReDoc**: http://localhost:8002/redoc

## 🔌 API Endpoints

### User Service (Port 8001)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/users` | Create new user |
| GET | `/api/v1/users` | Get all users |
| GET | `/api/v1/users/{user_id}` | Get user by ID |
| PUT | `/api/v1/users/{user_id}` | Update user |
| DELETE | `/api/v1/users/{user_id}` | Delete user |
| GET | `/health` | Health check |

### Order Service (Port 8002)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/orders` | Create new order |
| GET | `/api/v1/orders` | Get all orders |
| GET | `/api/v1/orders/{order_id}` | Get order by ID |
| GET | `/api/v1/orders/user/{user_id}` | Get orders by user |
| PUT | `/api/v1/orders/{order_id}/status` | Update order status |
| DELETE | `/api/v1/orders/{order_id}` | Delete order |
| GET | `/health` | Health check |

## 💡 Usage Examples

### Create a User

```bash
curl -X POST "http://localhost:8001/api/v1/users" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "full_name": "John Doe"
  }'
```

### Create an Order

```bash
curl -X POST "http://localhost:8002/api/v1/orders" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "items": [
      {
        "product_name": "Laptop",
        "quantity": 1,
        "price": 999.99
      }
    ]
  }'
```

### Get User Orders

```bash
curl "http://localhost:8002/api/v1/orders/user/1"
```

## 🔐 Inter-Service Communication

The Order Service communicates with the User Service to:
- Validate user existence when creating orders
- Fetch user details for order enrichment
- Verify user status before processing orders

**Communication Flow:**
```
Client → Order Service → User Service
   ↓           ↓              ↓
 Response ← Order DB ←   Users DB
```

**Example:**
1. Client creates order for user_id=1
2. Order Service calls User Service: `GET /api/v1/users/1`
3. User Service validates and returns user data
4. Order Service creates order with validated user info

## 🧪 Testing

### Run Tests for Individual Services

```bash
# User Service tests
cd user-service
pytest

# Order Service tests
cd order-service
pytest
```

### Run All Tests

```bash
# From root directory
pytest user-service/tests/ order-service/tests/
```

### Integration Tests

```bash
# Test inter-service communication
pytest tests/integration/
```

## 🔧 Configuration

### Environment Variables

Create `.env` file in root directory:

```env
# User Service
USER_SERVICE_HOST=0.0.0.0
USER_SERVICE_PORT=8001
USER_SERVICE_DB=sqlite:///./users.db

# Order Service
ORDER_SERVICE_HOST=0.0.0.0
ORDER_SERVICE_PORT=8002
ORDER_SERVICE_DB=sqlite:///./orders.db
USER_SERVICE_URL=http://user-service:8001

# Common
DEBUG=True
LOG_LEVEL=INFO
```

## 🚢 Deployment

### Deploy All Services with Docker

```bash
docker-compose up -d
```

### Deploy Individual Services

```bash
# User Service only
docker-compose up -d user-service

# Order Service only
docker-compose up -d order-service
```

### Scale Services

```bash
# Scale order service to 3 instances
docker-compose up -d --scale order-service=3
```

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment guides.

## 📊 Monitoring

### Health Checks

```bash
# User Service health
curl http://localhost:8001/health

# Order Service health
curl http://localhost:8002/health
```

### Service Logs

```bash
# View logs for all services
docker-compose logs -f

# View logs for specific service
docker-compose logs -f user-service
docker-compose logs -f order-service
```

## 🎓 Learning Objectives

This project demonstrates:

1. **Microservices Architecture** - Service decomposition and boundaries
2. **Service Communication** - REST API integration patterns
3. **Service Isolation** - Independent databases and deployments
4. **Scalability** - Horizontal scaling capabilities
5. **Docker Orchestration** - Multi-container management
6. **API Design** - RESTful best practices
7. **Error Handling** - Distributed system error patterns
8. **Testing** - Unit, integration, and end-to-end tests

## 🔄 Future Enhancements

- [ ] API Gateway implementation (Kong, Traefik)
- [ ] Service discovery (Consul, Eureka)
- [ ] Message queue integration (RabbitMQ, Kafka)
- [ ] Centralized logging (ELK Stack)
- [ ] Distributed tracing (Jaeger, Zipkin)
- [ ] Circuit breaker pattern (Hystrix)
- [ ] Authentication & Authorization (OAuth2, JWT)
- [ ] Rate limiting
- [ ] Caching layer (Redis)
- [ ] Database per service (PostgreSQL, MongoDB)

## 📚 Resources

- [Microservices Architecture](https://microservices.io/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
- [REST API Best Practices](https://restfulapi.net/)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## 👤 Author

Your Name
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Inspired by microservices best practices
- Built with FastAPI framework
- Docker containerization

---

⭐ **Star this repo if you find it helpful!**
