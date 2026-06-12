#!/bin/bash

# Ω‑OREADOS OS Launcher (macOS/Linux)

cd "$(dirname "$0")"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "🔨 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/update requirements
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt

# Optional: Ollama info
echo ""
echo "ℹ️  To enable dream generation, install Ollama:"
echo "   https://ollama.ai/download"
echo "   Then: ollama pull llama3.2:3b"
echo ""

# Boot the OS
echo "🔥 Booting Ω‑OREADOS OS..."
python app.py
