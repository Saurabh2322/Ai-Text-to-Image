#!/bin/bash

# AI Image Generator - Setup Script
# This script automates the setup process

echo "=================================="
echo "AI Image Generator - Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

# Check if Python version is 3.8+
if python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
    echo "✓ Python version is compatible"
else
    echo "✗ Python 3.8+ is required"
    exit 1
fi

echo ""

# Check for CUDA
echo "Checking for CUDA..."
if command -v nvcc &> /dev/null; then
    cuda_version=$(nvcc --version | grep "release" | awk '{print $5}' | cut -c 2-)
    echo "✓ CUDA $cuda_version detected"
    USE_CUDA=true
else
    echo "⚠ CUDA not found - will use CPU mode"
    USE_CUDA=false
fi

echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "⚠ Virtual environment already exists"
fi

echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

echo ""

# Install PyTorch
echo "Installing PyTorch..."
if [ "$USE_CUDA" = true ]; then
    echo "Installing PyTorch with CUDA support..."
    pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
else
    echo "Installing PyTorch (CPU version)..."
    pip install torch torchvision
fi

echo ""

# Install other dependencies
echo "Installing other dependencies..."
pip install -r requirements.txt

echo ""

# Create output directory
echo "Creating output directory..."
mkdir -p generated_images
echo "✓ Output directory created"

echo ""

# Test imports
echo "Testing installation..."
python3 -c "import torch; import diffusers; import streamlit; print('✓ All imports successful')"

echo ""
echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the app: streamlit run app.py"
echo ""

if [ "$USE_CUDA" = false ]; then
    echo "⚠ Note: Running in CPU mode. Generation will be slower."
    echo "   For GPU acceleration, install CUDA toolkit."
    echo ""
fi

echo "For first run, the model (~5GB) will be downloaded automatically."
echo ""