# Microservices Architecture Documentation

## System Overview

This document describes the architecture of the User-Order Microservices System, demonstrating best practices for building scalable, maintainable microservices.

## Architecture Principles

### 1. Service Isolation
Each microservice:
- Has its own database (database-per-service pattern)
- Can be deployed independently
- Maintains its own codebase
- Scales independently based on demand

### 2. Communication Pattern
- **Synchronous**: REST API calls over HTTP
- **Async (Future)**: Message queues for event-driven communication

### 3. Data Management
- Each service owns its data
- No direct database access between services
- Data consistency through API calls

## Service Breakdown

### User Service (Port 8001)

**Responsibilities:**
- User account management
- User profile CRUD operations
- User validation for other services

**Database Schema:**
```sql
users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    full_name VARCHAR(100),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
```

**API Endpoints:**
```
POST   /api/v1/users              - Create user
GET    /api/v1/users              - List users
GET    /api/v1/users/{id}         - Get user
PUT    /api/v1/users/{id}         - Update user
DELETE /api/v1/users/{id}         - Delete user
HEAD   /api/v1/users/{id}         - Check user exists
GET    /health                    - Health check
```

### Order Service (Port 8002)

**Responsibilities:**
- Order creation and management
- Order status tracking
- Order history
- Integration with User Service for validation

**Database Schema:**
```sql
orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    status VARCHAR(20) NOT NULL,
    total_amount FLOAT NOT NULL,
    notes TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)

order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER FOREIGN KEY,
    product_name VARCHAR(200),
    quantity INTEGER,
    price FLOAT,
    subtotal FLOAT
)
```

**API Endpoints:**
```
POST   /api/v1/orders                    - Create order
GET    /api/v1/orders                    - List orders
GET    /api/v1/orders/{id}               - Get order
GET    /api/v1/orders/user/{user_id}     - Get user's orders
PUT    /api/v1/orders/{id}               - Update order
PATCH  /api/v1/orders/{id}/status        - Update status
DELETE /api/v1/orders/{id}               - Delete order
GET    /api/v1/orders/statistics/summary - Get statistics
GET    /health                           - Health check
```

## Inter-Service Communication

### Pattern: Synchronous REST API Calls

```
┌─────────────┐      HTTP/REST      ┌─────────────┐
│   Order     │ ─────────────────►  │    User     │
│  Service    │                      │   Service   │
│  (Client)   │ ◄─────────────────  │  (Server)   │
└─────────────┘      Response        └─────────────┘
```

### Communication Flow: Creating an Order

```
1. Client → Order Service: POST /api/v1/orders
2. Order Service → User Service: HEAD /api/v1/users/{user_id}
3. User Service → Order Service: 200 OK (user exists)
4. Order Service → Database: INSERT order
5. Order Service → Client: 201 Created (order created)
```

### Error Handling in Communication

**Scenario: User doesn't exist**
```
1. Client → Order Service: POST /api/v1/orders (user_id=999)
2. Order Service → User Service: HEAD /api/v1/users/999
3. User Service → Order Service: 404 Not Found
4. Order Service → Client: 400 Bad Request "User does not exist"
```

**Scenario: User Service unavailable**
```
1. Client → Order Service: POST /api/v1/orders
2. Order Service → User Service: [Connection timeout]
3. Order Service → Client: 503 Service Unavailable "User Service unavailable"
```

## Communication Implementation

### User Service Client (in Order Service)

```python
class UserServiceClient:
    def __init__(self):
        self.base_url = settings.user_service_url
        self.timeout = 5  # seconds
    
    async def validate_user(self, user_id: int) -> bool:
        """Validate if user exists"""
        url = f"{self.base_url}/api/v1/users/{user_id}"
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.head(url)
            return response.status_code == 200
    
    async def get_user(self, user_id: int) -> dict:
        """Get user details"""
        url = f"{self.base_url}/api/v1/users/{user_id}"
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url)
            if response.status_code == 200:
                return response.json()
            return None
```

## Scalability Patterns

### Horizontal Scaling

Each service can be scaled independently:

```bash
# Scale Order Service to 3 instances
docker-compose up -d --scale order-service=3

# User Service remains at 1 instance
# Load balancer distributes requests to order-service instances
```

### Load Balancing

```
                    ┌─────────────────┐
                    │  Load Balancer  │
                    │   (nginx/HAProxy)│
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
         ┌────▼────┐    ┌───▼─────┐   ┌───▼─────┐
         │ Order   │    │ Order   │   │ Order   │
         │Service 1│    │Service 2│   │Service 3│
         └─────────┘    └─────────┘   └─────────┘
```

## Data Consistency

### Eventual Consistency
- Services may have temporary inconsistent views
- Example: Order created before user profile fully updated

### Strong Consistency (Current Implementation)
- Synchronous validation ensures consistency
- Order only created after user validated

## Service Discovery

### Static Configuration (Current)
```env
ORDER_SERVICE_USER_SERVICE_URL=http://user-service:8001
```

### Dynamic Discovery (Future Enhancement)
- Consul
- Eureka
- Kubernetes DNS

## Deployment Patterns

### Independent Deployment
```bash
# Deploy only User Service
docker-compose up -d user-service

# Deploy only Order Service
docker-compose up -d order-service
```

### Rolling Updates
```bash
# Update Order Service with zero downtime
1. Build new Order Service image
2. Start new instance
3. Route traffic to new instance
4. Stop old instance
```

## Monitoring & Observability

### Health Checks
Each service exposes health endpoints:
```
GET /health
{
    "status": "healthy",
    "service": "Order Service",
    "timestamp": "2024-02-07T10:30:00",
    "user_service_status": "healthy"
}
```

### Logging
- Structured logging with timestamps
- Service name in each log
- Request IDs for tracing (future enhancement)

### Metrics (Future Enhancement)
- Request count
- Response times
- Error rates
- Service dependencies status

## Security Considerations

### Current Implementation
- CORS configuration
- Input validation via Pydantic
- SQL injection prevention (SQLAlchemy ORM)

### Future Enhancements
- API Gateway for authentication
- JWT tokens
- Service-to-service authentication
- Rate limiting
- API keys

## Testing Strategy

### Unit Tests
- Test individual service functions
- Mock external service calls

### Integration Tests
- Test service-to-service communication
- Use test databases

### End-to-End Tests
- Test complete workflows
- All services running

## Failure Scenarios & Resilience

### User Service Down
```
Impact: Cannot create new orders
Mitigation: Return 503, implement retry logic
Future: Circuit breaker pattern
```

### Order Service Down
```
Impact: Cannot place orders, can still manage users
Mitigation: Graceful degradation
```

### Database Corruption
```
Impact: Service-specific
Mitigation: Database backups, replication
```

## Future Architecture Enhancements

### 1. API Gateway
- Single entry point
- Authentication/Authorization
- Rate limiting
- Request routing

### 2. Message Queue
- Asynchronous communication
- Event-driven architecture
- RabbitMQ/Kafka integration

### 3. Caching Layer
- Redis for frequently accessed data
- Reduce database load
- Faster response times

### 4. Service Mesh
- Istio/Linkerd
- Advanced traffic management
- Observability
- Security

### 5. CQRS Pattern
- Separate read/write models
- Optimized queries
- Event sourcing

## Performance Metrics

### Latency Targets
- User Service: < 100ms
- Order Service: < 200ms (includes User Service call)
- Inter-service call: < 50ms

### Throughput
- User Service: 1000 req/sec
- Order Service: 500 req/sec

## Disaster Recovery

### Backup Strategy
- Database backups every 24 hours
- Point-in-time recovery
- Cross-region replication (production)

### Recovery Procedures
1. Restore from backup
2. Verify data integrity
3. Restart services
4. Validate health checks

---

This architecture provides a solid foundation for learning microservices principles and can be extended with additional patterns and technologies as needed.
