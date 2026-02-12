# Quick Start Guide

## One-Time Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
copy .env.example .env
# Edit .env if needed (optional for development)
```

## Running the Application

### Start the Server
```bash
python run.py
```

The API will be available at: `http://127.0.0.1:5000`

### Run API Tests
In a separate terminal:
```bash
python test_api.py
```

## API Examples

### Create a User
```bash
curl -X POST http://localhost:5000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "username",
    "password": "securepass123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Get User
```bash
curl http://localhost:5000/api/users/1
```

### Login
```bash
curl -X POST http://localhost:5000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepass123"
  }'
```

### Health Check
```bash
curl http://localhost:5000/api/health/
```

## Key Features

### ✓ Validation
- All requests validated with Marshmallow schemas
- Detailed error messages for invalid requests
- Field-level validation feedback

### ✓ Error Handling
- Global exception handlers
- Consistent JSON error responses
- Proper HTTP status codes
- Unique error IDs for debugging

### ✓ Middleware
- **Request Logging**: Logs all requests and responses
- **Execution Time**: Tracks request execution time in headers
- **Slow Request Detection**: Warns on requests > 1 second

### ✓ Configuration
- Environment-based settings (.env)
- Multi-environment support (dev, test, prod)
- Centralized app configuration

### ✓ Logging
- Console and file output
- Rotating file handlers
- Multiple log levels
- Request IDs for tracing

## Logs Location

All logs are stored in: `logs/app.log`

Logs include:
- Request details (method, path, status)
- Response times
- Validation errors
- Exceptions with stack traces

## Development Tips

1. **Debug Mode**: Set `FLASK_DEBUG=True` in `.env`
2. **Log Level**: Change `LOG_LEVEL=DEBUG` in `.env` for more details
3. **Custom Routes**: Add new routes in `app/routes/` directory
4. **Custom Validators**: Add schemas to `app/validators/schemas.py`
5. **Custom Exceptions**: Add to `app/errors/exceptions.py`

## Project Structure

```
Task/
├── app/
│   ├── config/         # Configuration settings
│   ├── errors/         # Exception handling
│   ├── middleware/     # Request middleware
│   ├── validators/     # Request validation
│   └── routes/         # API endpoints
├── logs/               # Application logs
├── run.py             # Start server here
├── test_api.py        # Run tests here
├── requirements.txt   # Python dependencies
├── .env.example       # Environment template
└── README.md          # Full documentation
```

## Troubleshooting

**Port already in use**
- Change PORT in `.env` file
- Or kill process on port 5000

**Module not found errors**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`

**Import errors**
- Check file paths in imports
- Ensure all `__init__.py` files exist

**Logs not appearing**
- Check `logs/` directory
- Verify `LOG_FILE=app.log` in settings

## Next Steps

1. Implement real database (SQLAlchemy recommended)
2. Add JWT authentication
3. Implement rate limiting
4. Add API documentation (Swagger/OpenAPI)
5. Write unit tests
6. Deploy to production (Docker recommended)

---

For detailed documentation, see `README.md`
