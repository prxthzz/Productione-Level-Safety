# Production-Level Python Backend API

A robust Flask-based backend application featuring production-level validation, error handling, middleware, and configuration management.

## Features

### ✅ Request Validation
- **Marshmallow Schema Integration**: Structured request validation with detailed error messages
- **Field-level Validation**: Email, string length, required fields validation
- **Type Safety**: Automatic type conversion and validation
- **Custom Validators**: Extensible validation framework

### ✅ Global Exception Handling
- **Custom Exception Classes**: Structured error hierarchy (ValidationError, NotFoundError, etc.)
- **HTTP Error Mapping**: Automatic HTTP status code mapping
- **Error IDs**: Unique error tracking for debugging
- **Consistent Response Format**: Standardized error response structure

### ✅ Middleware Implementation

#### Request Logging
- Logs all incoming requests with metadata
- Tracks request ID for distributed tracing
- Logs response status and execution time
- Error tracking with stack traces

#### Execution Time Tracking
- Per-request timing via headers (`X-Execution-Time-MS`)
- Slow request detection (> 1 second)
- Function-level timing with decorator
- Performance monitoring

### ✅ Environment Configuration
- **.env Support**: Load configuration from environment files
- **Multi-environment Setup**: Development, Testing, Production configs
- **Secure Defaults**: Security best practices for each environment
- **Centralized Settings**: Single source of truth for app configuration

### ✅ Observability & Stability
- Structured logging with multiple levels
- Rotating file handlers (10MB per file, 5 backups)
- Request correlation IDs
- Production-ready error responses

## Project Structure

```
task/
├── app/
│   ├── config/
│   │   ├── settings.py          # Configuration management
│   │   └── __init__.py
│   ├── errors/
│   │   ├── exceptions.py        # Custom exception classes
│   │   ├── handlers.py          # Global error handlers
│   │   └── __init__.py
│   ├── middleware/
│   │   ├── request_logger.py    # Request logging middleware
│   │   ├── timing.py            # Execution time tracking
│   │   └── __init__.py
│   ├── validators/
│   │   ├── schemas.py           # Marshmallow validation schemas
│   │   ├── utils.py             # Validation utilities
│   │   └── __init__.py
│   ├── routes/
│   │   ├── health.py            # Health check endpoints
│   │   ├── users.py             # User management endpoints
│   │   └── __init__.py
│   ├── logging_config.py        # Logging setup
│   └── __init__.py              # App factory
├── run.py                        # Application entry point
├── requirements.txt              # Python dependencies
├── .env.example                  # Example environment configuration
└── README.md                     # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. **Clone/Extract the project**
   ```bash
   cd Task
   ```

2. **Create a virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   # Copy example to .env
   copy .env.example .env
   
   # Edit .env with your settings
   ```

5. **Run the application**
   ```bash
   python run.py
   ```

   The API will be available at `http://127.0.0.1:5000`

## API Endpoints

### Health Check
- `GET /api/health/` - Health status
- `GET /api/health/ready` - Readiness check

### Users
- `POST /api/users/` - Create a new user
- `GET /api/users/` - List all users
- `GET /api/users/<id>` - Get user by ID
- `DELETE /api/users/<id>` - Delete user
- `POST /api/users/login` - User login

### Root
- `GET /` - API information

## Example Requests

### Create User
```bash
curl -X POST http://localhost:5000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "username": "johndoe",
    "password": "securepass123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Get User
```bash
curl http://localhost:5000/api/users/1
```

### User Login
```bash
curl -X POST http://localhost:5000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

## Configuration

Edit `.env` to customize:

```env
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key

HOST=127.0.0.1
PORT=5000

LOG_LEVEL=INFO
LOG_FILE=app.log
```

## Logging

Logs are stored in `logs/` directory with:
- **Console Output**: Real-time feedback during development
- **File Output**: Persistent logging with rotation
- **Levels**: DEBUG, INFO, WARNING, ERROR
- **Format**: Timestamp, logger name, level, message, file:line

## Error Handling

All errors return a consistent JSON format:

```json
{
  "error": "VALIDATION_ERROR",
  "message": "Request validation failed",
  "status_code": 400,
  "errors": {
    "email": ["Invalid email address"]
  }
}
```

## Middleware Features

### Request Logging
- Logs method, path, status code, execution time
- Tracks unique request IDs
- Distinguishes log levels by HTTP status

### Execution Time Tracking
- Adds `X-Execution-Time-MS` header to responses
- Warns on slow requests (> 1 second)
- Decorator for function-level timing

## Best Practices Implemented

✅ **Validation**: All requests validated with Marshmallow schemas
✅ **Error Handling**: Centralized exception handlers with HTTP mapping
✅ **Logging**: Structured logging for debugging and monitoring
✅ **Configuration**: Environment-based settings management
✅ **Middleware**: Request logging and performance tracking
✅ **CORS**: Cross-origin resource sharing configured
✅ **Security**: Secure session configuration for production
✅ **Extensibility**: Modular structure for easy additions

## Development Notes

- Mock user database used for demonstration
- No actual password hashing (implement in production)
- In-memory storage (use real database in production)
- CORS origins configured for localhost

## Future Enhancements

- [ ] Database integration (SQLAlchemy)
- [ ] Authentication (JWT)
- [ ] Rate limiting
- [ ] Caching (Redis)
- [ ] API documentation (Swagger/OpenAPI)
- [ ] Unit tests
- [ ] Deployment configuration (Docker)

## License

This is a demonstration project for production-level backend practices.
