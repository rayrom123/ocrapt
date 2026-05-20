#!/bin/bash
set -e

echo "=========================================================="
echo "          OCR-APT Automated Environment Setup"
echo "=========================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 is not installed or not in PATH."
    exit 1
fi

# Check if Conda is installed
if command -v conda &> /dev/null; then
    echo "[INFO] Conda detected. Checking env-ocrapt..."
    if conda env list | grep -q "env-ocrapt"; then
        echo "[INFO] Conda environment 'env-ocrapt' already exists."
    else
        echo "[INFO] Creating conda environment 'env-ocrapt' (Python 3.9)..."
        conda create -n env-ocrapt python=3.9 -y
        
        # Activate environment for script execution
        eval "$(conda shell.bash hook)"
        conda activate env-ocrapt
        
        echo "[INFO] Installing PyTorch and dependencies..."
        cd bash_src
        bash create_env.sh
        cd ..
    fi
else
    echo "[WARNING] Conda not found. Proceeding with standard Python."
fi

# Run Python setup script
echo "[INFO] Running dataset and configuration setup..."
python3 setup.py "$@"

echo "=========================================================="
echo "Setup execution complete."
echo "=========================================================="
