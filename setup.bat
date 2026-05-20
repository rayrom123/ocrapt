@echo off
SETLOCAL EnableDelayedExpansion

echo ==========================================================
echo           OCR-APT Automated Environment Setup
echo ==========================================================

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python 3.9+ or Anaconda/Miniconda first.
    exit /b 1
)

:: Check if Conda is installed
where conda >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Conda not found. Proceeding with standard Python.
) else (
    echo [INFO] Conda detected. Checking env-ocrapt...
    call conda env list | findstr "env-ocrapt" >nul 2>&1
    if errorlevel 1 (
        echo [INFO] Creating conda environment 'env-ocrapt' (Python 3.9)...
        call conda create -n env-ocrapt python=3.9 -y
        if errorlevel 0 (
            echo [INFO] Activating environment and installing dependencies...
            call conda activate env-ocrapt
            
            echo [INFO] Installing PyTorch (CPU)...
            pip install torch==2.6.0 torchvision==0.21.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
            
            echo [INFO] Installing PyTorch Geometric and helper libraries...
            pip install torch_geometric==2.6.1
            pip install pyg_lib torch_scatter torch_sparse -f https://data.pyg.org/whl/torch-2.6.0+cpu.html
            
            echo [INFO] Installing standard requirements...
            pip install -r requirements.txt
        ) else (
            echo [WARNING] Failed to create conda environment.
        )
    ) else (
        echo [INFO] Conda environment 'env-ocrapt' already exists.
    )
)

:: Run Python setup script
echo [INFO] Running dataset and configuration setup...
python setup.py %*

echo ==========================================================
echo Setup execution complete.
echo ==========================================================
pause
