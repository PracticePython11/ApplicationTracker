#!/bin/bash
# Frontend startup script

echo "=========================================="
echo "Job Application Tracker - Frontend Setup"
echo "=========================================="
echo ""

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed!"
    echo "Please install Node.js 20+ using nvm:"
    echo "  curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash"
    echo "  source ~/.bashrc"
    echo "  nvm install 20"
    echo "  nvm use 20"
    exit 1
fi

echo "✓ Node.js version: $(node --version)"
echo "✓ npm version: $(npm --version)"
echo ""

# Navigate to frontend directory
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies (this may take a few minutes)..."
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ npm install failed!"
        exit 1
    fi
    echo "✓ Dependencies installed successfully"
    echo ""
fi

# Check if backend is running
echo "🔍 Checking backend status..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✓ Backend is running on http://localhost:8000"
else
    echo "⚠️  Backend is not running!"
    echo "Please start the backend first:"
    echo "  docker compose up -d backend postgres"
fi
echo ""

# Start the development server
echo "🚀 Starting Angular development server..."
echo "Frontend will be available at: http://localhost:4200"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

npm start
