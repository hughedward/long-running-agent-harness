#!/bin/bash
set -e

echo "🚀 Initializing development environment..."

# Check Node version
node_version=$(node --version)
echo "✓ Node.js: $node_version"

# Install dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm ci
fi

# Set up environment if needed
if [ ! -f ".env.local" ]; then
    echo "⚙️  Creating local environment..."
    if [ -f ".env.example" ]; then
        cp .env.example .env.local
    else
        echo "NEXT_PUBLIC_APP_URL=http://localhost:3000" > .env.local
    fi
fi

# Start development server
echo "🔥 Starting development server..."
npm run dev &
SERVER_PID=$!

# Wait for server to be ready
echo "⏳ Waiting for server (timeout: 60s)..."
for i in {1..60}; do
    if curl -s http://localhost:3000 > /dev/null 2>&1; then
        echo "✅ Development server ready at http://localhost:3000"
        exit 0
    fi
    sleep 1
done

echo "❌ Server failed to start within 60 seconds"
kill $SERVER_PID 2>/dev/null || true
exit 1
