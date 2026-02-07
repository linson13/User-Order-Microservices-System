# Quick Start Guide

Get the microservices system running in 5 minutes!

## 🚀 Option 1: Docker Compose (Easiest!)

### Prerequisites
- Docker installed
- Docker Compose installed

### Steps

```bash
# 1. Clone repository
git clone https://github.com/yourusername/microservices-system.git
cd microservices-system

# 2. Start all services
docker-compose up --build

# That's it! Services are now running:
# User Service:  http://localhost:8001
# Order Service: http://localhost:8002
```

Access the documentation:
- User Service Docs: http://localhost:8001/docs
- Order Service Docs: http://localhost:8002/docs

## 🐍 Option 2: Manual Setup

### Prerequisites
- Python 3.8+
- pip

### Terminal 1 - User Service

```bash
cd user-service
pip install -r requirements.txt
python -m app.main
```

User Service running at http://localhost:8001

### Terminal 2 - Order Service

```bash
cd order-service
pip install -r requirements.txt

# Set User Service URL
export ORDER_SERVICE_USER_SERVICE_URL=http://localhost:8001

python -m app.main
```

Order Service running at http://localhost:8002

## 📝 Try It Out!

### 1. Create a User

```bash
curl -X POST "http://localhost:8001/api/v1/users" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "full_name": "John Doe"
  }'
```

Response:
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "is_active": true,
  "created_at": "2024-02-07T10:30:00",
  "updated_at": "2024-02-07T10:30:00"
}
```

### 2. Create an Order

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
      },
      {
        "product_name": "Mouse",
        "quantity": 2,
        "price": 29.99
      }
    ],
    "notes": "Please ship ASAP"
  }'
```

Response:
```json
{
  "id": 1,
  "user_id": 1,
  "status": "pending",
  "total_amount": 1059.97,
  "notes": "Please ship ASAP",
  "items": [
    {
      "id": 1,
      "product_name": "Laptop",
      "quantity": 1,
      "price": 999.99,
      "subtotal": 999.99
    },
    {
      "id": 2,
      "product_name": "Mouse",
      "quantity": 2,
      "price": 29.99,
      "subtotal": 59.98
    }
  ],
  "created_at": "2024-02-07T10:31:00",
  "updated_at": "2024-02-07T10:31:00"
}
```

### 3. Get User's Orders

```bash
curl "http://localhost:8002/api/v1/orders/user/1"
```

### 4. Update Order Status

```bash
curl -X PATCH "http://localhost:8002/api/v1/orders/1/status" \
  -H "Content-Type: application/json" \
  -d '{"status": "shipped"}'
```

### 5. Check Health

```bash
# User Service
curl "http://localhost:8001/health"

# Order Service (includes User Service status)
curl "http://localhost:8002/health"
```

## 🧪 Test Inter-Service Communication

### Try creating an order for non-existent user:

```bash
curl -X POST "http://localhost:8002/api/v1/orders" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 999,
    "items": [{"product_name": "Test", "quantity": 1, "price": 10}]
  }'
```

Expected response:
```json
{
  "detail": "User with id 999 does not exist"
}
```

This demonstrates:
1. Order Service validates user via User Service
2. Order creation fails if user doesn't exist
3. Proper error handling in microservices

## 📊 View Service Status

```bash
# User Service info
curl "http://localhost:8001/"

# Order Service info (shows User Service URL)
curl "http://localhost:8002/"
```

## 🛑 Stop Services

### Docker Compose
```bash
docker-compose down
```

### Manual
```
Ctrl+C in each terminal
```

## 📚 Next Steps

1. Explore interactive API documentation:
   - http://localhost:8001/docs (User Service)
   - http://localhost:8002/docs (Order Service)

2. Read [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system design

3. Check [README.md](README.md) for comprehensive documentation

4. Try scaling services with Docker Compose:
   ```bash
   docker-compose up -d --scale order-service=3
   ```

## 🐛 Troubleshooting

### Ports already in use
Change ports in `.env` file or `docker-compose.yml`

### Order Service can't connect to User Service
Ensure User Service is running first and URL is correct:
```bash
# Check User Service is running
curl http://localhost:8001/health

# For manual setup, set environment variable
export ORDER_SERVICE_USER_SERVICE_URL=http://localhost:8001
```

### Database errors
Delete database files and restart:
```bash
rm user-service/*.db order-service/*.db
docker-compose restart
```

---

**Happy coding with microservices! 🎉**
