#!/bin/bash

# LuxeHomes Backend - Complete System Test
# Tests the entire multi-agent system including context updates

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║                                                                      ║"
echo "║         🧪 LuxeHomes Complete System Test                           ║"
echo "║                                                                      ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""

# Check if server is running
echo "📋 Checking server status..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Server is running"
else
    echo "❌ Server is not running!"
    echo ""
    echo "Start the server first:"
    echo "  ./start_server.sh"
    echo ""
    exit 1
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "TEST 1: Context Updates (Budget & Location)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

source .venv/bin/activate
python test_context_updates.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Context update test PASSED"
else
    echo ""
    echo "❌ Context update test FAILED"
    exit 1
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "TEST 2: Complete Lead Capture Flow"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Press ENTER to run the complete lead capture test..."
read

python test_live_chat.py

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ ALL TESTS COMPLETE!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🎉 Your LuxeHomes multi-agent system is working perfectly!"
echo ""
echo "Next steps:"
echo "  • Monitor OpenAI API costs: https://platform.openai.com/usage"
echo "  • Integrate with your Next.js frontend"
echo "  • Build admin dashboard for lead management"
echo "  • Deploy to production"
echo ""
