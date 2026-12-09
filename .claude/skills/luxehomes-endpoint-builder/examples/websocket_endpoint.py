# Example: WebSocket Endpoint for Real-Time Chat
# This shows how to implement WebSocket endpoints in LuxeHomes

import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, Set
from datetime import datetime
import json

router = APIRouter()

# ============================================================================
# CONNECTION MANAGER
# ============================================================================

class ConnectionManager:
    '''Manages WebSocket connections for real-time features.'''

    def __init__(self):
        # Active connections: {session_id: WebSocket}
        self.active_connections: Dict[str, WebSocket] = {}
        # Room-based connections: {room_id: Set[session_id]}
        self.rooms: Dict[str, Set[str]] = {}

    async def connect(self, websocket: WebSocket, session_id: str):
        '''Accept new WebSocket connection.'''
        await websocket.accept()
        self.active_connections[session_id] = websocket
        print(f'✓ WebSocket connected: {session_id}')

    def disconnect(self, session_id: str):
        '''Remove WebSocket connection.'''
        if session_id in self.active_connections:
            del self.active_connections[session_id]

        # Remove from all rooms
        for room_id in list(self.rooms.keys()):
            if session_id in self.rooms[room_id]:
                self.rooms[room_id].remove(session_id)
                if not self.rooms[room_id]:
                    del self.rooms[room_id]

        print(f'✗ WebSocket disconnected: {session_id}')

    async def send_personal_message(self, message: str, session_id: str):
        '''Send message to specific connection.'''
        if session_id in self.active_connections:
            websocket = self.active_connections[session_id]
            await websocket.send_text(message)

    async def send_json(self, data: dict, session_id: str):
        '''Send JSON data to specific connection.'''
        if session_id in self.active_connections:
            websocket = self.active_connections[session_id]
            await websocket.send_json(data)

    async def broadcast_to_room(self, message: str, room_id: str, exclude: str = None):
        '''Broadcast message to all connections in a room.'''
        if room_id not in self.rooms:
            return

        for session_id in self.rooms[room_id]:
            if session_id != exclude:  # Don't send to sender
                await self.send_personal_message(message, session_id)

    def join_room(self, session_id: str, room_id: str):
        '''Add connection to a room.'''
        if room_id not in self.rooms:
            self.rooms[room_id] = set()
        self.rooms[room_id].add(session_id)
        print(f'✓ {session_id} joined room {room_id}')

    def leave_room(self, session_id: str, room_id: str):
        '''Remove connection from a room.'''
        if room_id in self.rooms and session_id in self.rooms[room_id]:
            self.rooms[room_id].remove(session_id)
            if not self.rooms[room_id]:
                del self.rooms[room_id]
            print(f'✗ {session_id} left room {room_id}')


manager = ConnectionManager()


# ============================================================================
# WEBSOCKET ENDPOINTS
# ============================================================================

@router.websocket('/ws/chat/{session_id}')
async def websocket_chat(websocket: WebSocket, session_id: str):
    '''WebSocket endpoint for real-time chat with Aria.

    This is a simple text-based chat (not voice).
    For voice, see the voice_endpoint.py example.
    '''
    await manager.connect(websocket, session_id)

    try:
        # Send welcome message
        await manager.send_json({
            'type': 'system',
            'message': 'Connected to LuxeHomes chat',
            'timestamp': datetime.utcnow().isoformat()
        }, session_id)

        while True:
            # Receive message from client
            data = await websocket.receive_text()

            # Parse message
            try:
                message_data = json.loads(data)
                message_type = message_data.get('type', 'message')
                content = message_data.get('content', '')

                if message_type == 'message':
                    # Process chat message (integrate with agents here)
                    # For now, echo back
                    await manager.send_json({
                        'type': 'message',
                        'content': f'Echo: {content}',
                        'timestamp': datetime.utcnow().isoformat()
                    }, session_id)

                elif message_type == 'typing':
                    # Broadcast typing indicator to room
                    room_id = message_data.get('room_id')
                    if room_id:
                        await manager.broadcast_to_room(
                            json.dumps({'type': 'typing', 'session_id': session_id}),
                            room_id,
                            exclude=session_id
                        )

            except json.JSONDecodeError:
                # Handle plain text messages
                await manager.send_json({
                    'type': 'message',
                    'content': f'Echo: {data}',
                    'timestamp': datetime.utcnow().isoformat()
                }, session_id)

    except WebSocketDisconnect:
        manager.disconnect(session_id)


@router.websocket('/ws/property-updates/{property_id}')
async def websocket_property_updates(websocket: WebSocket, property_id: int):
    '''WebSocket endpoint for real-time property updates.

    Clients can subscribe to updates for a specific property:
    - Price changes
    - Status changes (available → sold)
    - New photos added
    - New reviews
    '''
    session_id = f'property_{property_id}_{datetime.utcnow().timestamp()}'
    room_id = f'property_{property_id}'

    await manager.connect(websocket, session_id)
    manager.join_room(session_id, room_id)

    try:
        # Send initial property data
        await manager.send_json({
            'type': 'connected',
            'property_id': property_id,
            'message': f'Subscribed to updates for property {property_id}'
        }, session_id)

        # Keep connection alive
        while True:
            # Wait for messages (ping/pong for keepalive)
            data = await websocket.receive_text()

            if data == 'ping':
                await websocket.send_text('pong')

    except WebSocketDisconnect:
        manager.leave_room(session_id, room_id)
        manager.disconnect(session_id)


@router.websocket('/ws/admin/dashboard')
async def websocket_admin_dashboard(websocket: WebSocket):
    '''WebSocket endpoint for admin dashboard real-time updates.

    Sends real-time notifications about:
    - New leads captured
    - Lead status changes
    - New property inquiries
    - System alerts
    '''
    # TODO: Add JWT authentication for WebSocket
    # For now, using simple session ID
    session_id = f'admin_{datetime.utcnow().timestamp()}'
    room_id = 'admin_dashboard'

    await manager.connect(websocket, session_id)
    manager.join_room(session_id, room_id)

    try:
        # Send connection confirmation
        await manager.send_json({
            'type': 'connected',
            'message': 'Connected to admin dashboard'
        }, session_id)

        # Keep connection alive and handle commands
        while True:
            data = await websocket.receive_text()

            try:
                command = json.loads(data)
                command_type = command.get('type')

                if command_type == 'subscribe':
                    # Subscribe to specific event types
                    event_types = command.get('events', [])
                    await manager.send_json({
                        'type': 'subscribed',
                        'events': event_types
                    }, session_id)

                elif command_type == 'ping':
                    await manager.send_json({
                        'type': 'pong',
                        'timestamp': datetime.utcnow().isoformat()
                    }, session_id)

            except json.JSONDecodeError:
                pass

    except WebSocketDisconnect:
        manager.leave_room(session_id, room_id)
        manager.disconnect(session_id)


# ============================================================================
# HELPER FUNCTIONS (Call these from other parts of your app)
# ============================================================================

async def notify_new_lead(lead_data: dict):
    '''Notify admin dashboard about new lead.

    Call this from save_lead tool after lead is saved.
    '''
    await manager.broadcast_to_room(
        json.dumps({
            'type': 'new_lead',
            'data': lead_data,
            'timestamp': datetime.utcnow().isoformat()
        }),
        'admin_dashboard'
    )


async def notify_property_update(property_id: int, update_type: str, data: dict):
    '''Notify subscribers about property update.

    Call this when property data changes.
    '''
    room_id = f'property_{property_id}'
    await manager.broadcast_to_room(
        json.dumps({
            'type': update_type,
            'property_id': property_id,
            'data': data,
            'timestamp': datetime.utcnow().isoformat()
        }),
        room_id
    )


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

# Frontend JavaScript example:
'''
// Connect to chat WebSocket
const ws = new WebSocket('ws://localhost:8000/ws/chat/session-123');

ws.onopen = () => {
    console.log('Connected to chat');
};

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    console.log('Received:', data);
};

// Send message
ws.send(JSON.stringify({
    type: 'message',
    content: 'Hello, I want to buy a house'
}));

// Send typing indicator
ws.send(JSON.stringify({
    type: 'typing',
    room_id: 'property_123'
}));
'''

# Backend usage example:
'''
# In your save_lead tool:
from routers.websocket import notify_new_lead

async def save_lead(...):
    # ... save lead to database ...

    # Notify admin dashboard
    await notify_new_lead({
        'id': lead.id,
        'name': lead.name,
        'score': lead.score,
        'budget': lead.budget
    })
'''
