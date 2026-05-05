#!/bin/bash

echo "=================================================="
echo "  IoT Platform Backend - Setup"
echo "=================================================="
echo ""

# Check Python
echo "1️⃣  Checking Python..."
python3 --version || { echo "❌ Python3 not found"; exit 1; }
echo "✓ Python3 found"
echo ""

# Create virtual environment
echo "2️⃣  Creating virtual environment..."
python3 -m venv venv || { echo "❌ Failed"; exit 1; }
source venv/bin/activate
echo "✓ Virtual environment created"
echo ""

# Install dependencies
echo "3️⃣  Installing dependencies..."
pip install --upgrade pip > /dev/null
pip install -r requirements.txt || { echo "❌ Failed"; exit 1; }
echo "✓ Dependencies installed"
echo ""

# Create directories
echo "4️⃣  Creating directories..."
mkdir -p logs
mkdir -p app/routers
mkdir -p app/utils
echo "✓ Directories created"
echo ""

echo "=================================================="
echo "  ✅ Setup Complete!"
echo "=================================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Configure .env:"
echo "   nano .env"
echo ""
echo "2. Activate venv:"
echo "   source venv/bin/activate"
echo ""
echo "3. Run migrations (first time):"
echo "   python -m alembic upgrade head"
echo ""
echo "4. Start backend:"
echo "   python -m uvicorn app.main:app --reload"
echo ""
echo "Or with Docker:"
echo "   docker-compose up"
echo ""