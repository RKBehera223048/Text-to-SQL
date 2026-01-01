# Text to SQL - Setup Script for Windows PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Text to SQL - Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create virtual environment
Write-Host "Step 1: Creating Python 3.12 virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists. Skipping..." -ForegroundColor Green
} else {
    python -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Virtual environment created successfully!" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to create virtual environment. Please ensure Python 3.12 is installed." -ForegroundColor Red
        exit 1
    }
}
Write-Host ""

# Step 2: Activate virtual environment
Write-Host "Step 2: Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Virtual environment activated!" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to activate virtual environment." -ForegroundColor Red
    exit 1
}
Write-Host ""

# Step 3: Upgrade pip
Write-Host "Step 3: Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip
Write-Host "✓ pip upgraded!" -ForegroundColor Green
Write-Host ""

# Step 4: Install llama-cpp-python with CUDA support
Write-Host "Step 4: Installing llama-cpp-python with CUDA support..." -ForegroundColor Yellow
Write-Host "This may take several minutes..." -ForegroundColor Gray
$env:CMAKE_ARGS = "-DLLAMA_CUBLAS=on"
pip install llama-cpp-python --no-cache-dir --force-reinstall --upgrade
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ llama-cpp-python installed with CUDA support!" -ForegroundColor Green
} else {
    Write-Host "⚠ Failed to install llama-cpp-python with CUDA support." -ForegroundColor Yellow
    Write-Host "Installing CPU version as fallback..." -ForegroundColor Yellow
    pip install llama-cpp-python
}
Write-Host ""

# Step 5: Install other dependencies
Write-Host "Step 5: Installing other dependencies from requirements.txt..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ All dependencies installed!" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install dependencies." -ForegroundColor Red
    exit 1
}
Write-Host ""

# Step 6: Create models directory
Write-Host "Step 6: Creating models directory..." -ForegroundColor Yellow
if (!(Test-Path "models")) {
    New-Item -ItemType Directory -Path "models" -Force | Out-Null
    Write-Host "✓ Models directory created!" -ForegroundColor Green
} else {
    Write-Host "Models directory already exists. Skipping..." -ForegroundColor Green
}
Write-Host ""

# Step 7: Download model
Write-Host "Step 7: Model Download" -ForegroundColor Yellow
Write-Host "The Qwen2.5-Coder 7B Q4_K_M model needs to be downloaded (~4GB)." -ForegroundColor Gray
$download = Read-Host "Would you like to download it now? (y/n)"

if ($download -eq "y" -or $download -eq "Y") {
    Write-Host "Installing Hugging Face CLI..." -ForegroundColor Yellow
    pip install huggingface-hub
    
    Write-Host "Downloading model... This will take several minutes..." -ForegroundColor Yellow
    huggingface-cli download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF qwen2.5-coder-7b-instruct-q4_k_m.gguf --local-dir models
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Model downloaded successfully!" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to download model. You can download it manually later." -ForegroundColor Yellow
    }
} else {
    Write-Host "Skipping model download. You can download it later using:" -ForegroundColor Gray
    Write-Host "huggingface-cli download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF qwen2.5-coder-7b-instruct-q4_k_m.gguf --local-dir models" -ForegroundColor Cyan
}
Write-Host ""

# Final message
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To run the application:" -ForegroundColor Yellow
Write-Host "1. Ensure virtual environment is activated: .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "2. Run: streamlit run app.py" -ForegroundColor White
Write-Host ""
Write-Host "For more information, see README.md" -ForegroundColor Gray
Write-Host ""
