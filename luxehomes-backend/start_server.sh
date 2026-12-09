#!/bin/bash

# LuxeHomes Backend - Start Server Script
# This script starts the FastAPI server with proper environment configuration

cd "$(dirname "$0")"

echo "🚀 Starting LuxeHomes Backend Server"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Activate virtual environment
echo "📦 Activating virtual environment..."
source .venv/bin/activate

# Check if .env file exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file not found"
    echo "   Please copy .env.example to .env and configure it"
    exit 1
fi

# Verify OpenAI API key is set
if ! grep -q "^OPENAI_API_KEY=sk-" .env; then
    echo "⚠️  Warning: OPENAI_API_KEY may not be configured in .env"
fi

echo "✅ Environment configured"
echo ""
echo "🌐 Starting server on http://localhost:8000"
echo "📚 API docs will be available at http://localhost:8000/docs"
echo ""
echo "Press CTRL+C to stop the server"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Start uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
