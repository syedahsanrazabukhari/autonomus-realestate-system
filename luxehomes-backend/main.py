from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import engine, Base
from routers import chat, properties, leads, admin, auth, voice
from config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager - runs on startup and shutdown"""
    # Startup: Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown: cleanup if needed
    await engine.dispose()

app = FastAPI(
    title='LuxeHomes API',
    description='AI-Powered Real Estate Platform API',
    version='1.0.0',
    lifespan=lifespan
)

allowed_origins = [
    origin.strip().rstrip('/')
    for origin in settings.FRONTEND_URL.split(',')
    if origin.strip()
]
if settings.DEBUG:
    allowed_origins.extend([
        'http://localhost:3000',
        'http://127.0.0.1:3000',
    ])

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Include routers
app.include_router(auth.router, prefix='/api')
app.include_router(chat.router, prefix='/api')
app.include_router(properties.router, prefix='/api')
app.include_router(leads.router, prefix='/api')
app.include_router(admin.router, prefix='/api')
app.include_router(voice.router, prefix='/api')

@app.get('/health')
async def health_check():
    """Health check endpoint"""
    return {
        'status': 'ok',
        'service': 'LuxeHomes API',
        'version': '1.0.0'
    }

@app.get('/')
async def root():
    """Root endpoint"""
    return {
        'message': 'LuxeHomes Pakistan API',
        'docs': '/docs',
        'health': '/health'
    }
