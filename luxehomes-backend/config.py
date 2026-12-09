from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str
    DATABASE_URL_SYNC: str

    # Redis
    REDIS_URL: str

    # OpenAI
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = 'gpt-4o'
    OPENAI_REALTIME_MODEL: str = 'gpt-realtime-1.5'

    # Groq API Configuration
    GROQ_API_KEY: str = ''
    GROQ_BASE_URL: str = 'https://api.groq.com/openai/v1'
    GROQ_MODEL: str = 'llama-3.3-70b-versatile'

    # API Provider Selection ('openai' or 'groq')
    API_PROVIDER: str = 'openai'

    # JWT Auth
    SECRET_KEY: str
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Twilio (WhatsApp)
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_WHATSAPP_FROM: str
    AGENT_WHATSAPP_NUMBER: str

    # Resend (Email)
    RESEND_API_KEY: str
    ADMIN_EMAIL: str
    FROM_EMAIL: str

    # App Config
    APP_NAME: str = 'LuxeHomes Pakistan'
    FRONTEND_URL: str = 'http://localhost:3000'
    BACKEND_URL: str = 'http://localhost:8000'
    DEBUG: bool = True
    DRY_RUN: bool = False

    class Config:
        env_file = '.env'

    @property
    def active_api_key(self) -> str:
        """Get the active API key based on provider"""
        if self.API_PROVIDER == 'groq':
            return self.GROQ_API_KEY
        return self.OPENAI_API_KEY

    @property
    def active_base_url(self) -> str | None:
        """Get the active base URL based on provider"""
        if self.API_PROVIDER == 'groq':
            return self.GROQ_BASE_URL
        return None  # OpenAI uses default

    @property
    def active_model(self) -> str:
        """Get the active model based on provider"""
        if self.API_PROVIDER == 'groq':
            return self.GROQ_MODEL
        return self.OPENAI_MODEL

settings = Settings()

# CRITICAL: Set API keys and Base URLs in environment for Agents SDK
# This must happen before any agent imports to ensure they pick up the correct config.
os.environ['OPENAI_API_KEY'] = settings.active_api_key

if settings.API_PROVIDER == 'groq':
    os.environ['OPENAI_BASE_URL'] = settings.GROQ_BASE_URL
    print(f"AI Provider: GROQ (Model: {settings.GROQ_MODEL})")
else:
    # Ensure OPENAI_BASE_URL is NOT set to Groq if we switched back to OpenAI
    if 'OPENAI_BASE_URL' in os.environ:
        del os.environ['OPENAI_BASE_URL']
    print(f"AI Provider: OPENAI (Model: {settings.OPENAI_MODEL})")

if settings.DEBUG:
    print(f"Debug Mode: ON")
    print(f"Database: {settings.DATABASE_URL.split('@')[-1]}") # Log host only for safety
    print(f"Frontend: {settings.FRONTEND_URL}")
