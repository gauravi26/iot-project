from fastapi import WebSocket
from typing import Dict, List, Optional
import json
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class ConnectionManager:
    def __init__(self):
        self.agent_connections: Dict[int, WebSocket] = {}
        self.client_connections: Dict[int, List[WebSocket]] = {}
        self.device_status: Dict[int, dict] = {}
    
    async def connect_agent(self, device_id: int, websocket: WebSocket):
        await websocket.accept()
        self.agent_connections[device_id] = websocket
        self.device_status[device_id] = {"status": "ONLINE", "last_seen": datetime.utcnow().isoformat()}
        logger.info(f"✓ Agent connected: device_id={device_id}")
    
    def disconnect_agent(self, device_id: int):
        if device_id in self.agent_connections:
            del self.agent_connections[device_id]
            if device_id in self.device_status:
                self.device_status[device_id]["status"] = "OFFLINE"
            logger.info(f"✗ Agent disconnected: device_id={device_id}")
    
    async def connect_client(self, user_id: int, websocket: WebSocket):
        await websocket.accept()
        if user_id not in self.client_connections:
            self.client_connections[user_id] = []
        self.client_connections[user_id].append(websocket)
        logger.info(f"✓ Client connected: user_id={user_id}")
    
    def disconnect_client(self, user_id: int, websocket: WebSocket):
        if user_id in self.client_connections:
            self.client_connections[user_id].remove(websocket)
            if not self.client_connections[user_id]:
                del self.client_connections[user_id]
            logger.info(f"✗ Client disconnected: user_id={user_id}")
    
    def is_device_connected(self, device_id: int) -> bool:
        return device_id in self.agent_connections
    
    async def send_to_agent(self, device_id: int, message: dict):
        if device_id in self.agent_connections:
            try:
                await self.agent_connections[device_id].send_json(message)
                return True
            except Exception as e:
                logger.error(f"Failed to send message to agent {device_id}: {e}")
                self.disconnect_agent(device_id)
                return False
        return False
    
    async def send_to_client(self, user_id: int, message: dict):
        if user_id in self.client_connections:
            disconnected = []
            for websocket in self.client_connections[user_id]:
                try:
                    await websocket.send_json(message)
                except Exception as e:
                    logger.error(f"Failed to send to client {user_id}: {e}")
                    disconnected.append(websocket)
            for ws in disconnected:
                self.disconnect_client(user_id, ws)
    
    async def broadcast_status(self, device_id: int, status: str):
        message = {"type": "device_status", "device_id": device_id, "status": status, "timestamp": datetime.utcnow().isoformat()}
        for user_id in self.client_connections:
            await self.send_to_client(user_id, message)
    
    def get_device_status(self, device_id: int) -> Optional[dict]:
        return self.device_status.get(device_id)

manager = ConnectionManager()