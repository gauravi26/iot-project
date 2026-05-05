# 🚀 IoT Platform Backend

FastAPI-based central server for IoT device management and remote command execution.

## Features

✅ JWT Authentication  
✅ Device Registry & Status Tracking  
✅ Real-time WebSocket Communication  
✅ Command History Database  
✅ Multi-user Support  
✅ Docker Ready  

## Quick Start

### Option 1: Local Development

```bash
# 1. Setup
bash setup.sh

# 2. Activate virtual environment
source venv/bin/activate

# 3. Configure database
# Edit .env with your database URL

# 4. Run server
python -m uvicorn app.main:app --reload
```

### Option 2: Docker

```bash
docker-compose up
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user

### Devices
- `GET /api/devices` - List all devices
- `POST /api/devices` - Create new device
- `GET /api/devices/{id}` - Get device details
- `GET /api/devices/{id}/status` - Get device status

### Commands
- `POST /api/commands/{device_id}/execute` - Execute command
- `GET /api/commands/{device_id}/history` - Command history

### WebSocket
- `/ws/agent/{device_id}/{token}` - Pi agent connection
- `/ws/client/{user_id}/{token}` - Web client connection

## Testing

```bash
# Run tests
python test_backend.py
```

## Documentation

Visit: `http://localhost:8000/docs` (Swagger UI)

## Environment Variables

```bash
DATABASE_URL=postgresql://user:pass@localhost:5432/db
SECRET_KEY=your-secret-key
DEBUG=True
```

## Production Deployment

1. Set `DEBUG=False`
2. Use strong `SECRET_KEY`
3. Deploy with Gunicorn or similar
4. Use HTTPS/TLS

## License

MIT