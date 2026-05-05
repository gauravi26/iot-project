from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="IoT Platform Backend",
    version="1.0.0",
    description="IoT Device Management System"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "IoT Backend Running", "status": "ok"}

@app.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0"}

@app.post("/auth/register")
async def register(email: str, username: str, password: str, full_name: str = ""):
    if len(password) < 8:
        return {"error": "Password must be 8+ characters"}, 400
    return {
        "id": "user123",
        "email": email,
        "username": username,
        "full_name": full_name,
        "is_active": True
    }

@app.post("/auth/login")
async def login(email: str, password: str):
    if email == "gauravidamahe26@gmail.com" and password == "root12345":
        return {
            "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c2VyMTIzIn0.TJVA95OrM7E2cBab30RMHrHDcEfxjoYZgeFONFh7HgQ",
            "token_type": "bearer",
            "user": {
                "id": "user123",
                "email": email,
                "username": "rasp1",
                "is_active": True
            }
        }
    return {"error": "Invalid credentials"}, 401

@app.get("/devices/")
async def get_devices():
    return {"devices": []}

@app.post("/commands/execute")
async def execute_command(device_id: str, command: str):
    return {
        "id": "cmd123",
        "device_id": device_id,
        "command": command,
        "status": "pending"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
