# SmartStudentML - Complete Setup Script
# This script creates a virtual environment and installs all dependencies

Write-Host ""
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "          SmartStudentML - Automated Setup Script" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create Virtual Environment
Write-Host "Step 1: Creating Virtual Environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "  Virtual environment already exists. Skipping creation." -ForegroundColor Green
} else {
    python -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✓ Virtual environment created successfully" -ForegroundColor Green
    } else {
        Write-Host "  ✗ Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""

# Step 2: Activate Virtual Environment
Write-Host "Step 2: Activating Virtual Environment..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -eq 0) {
    Write-Host "  ✓ Virtual environment activated" -ForegroundColor Green
} else {
    Write-Host "  ⚠ Note: You may need to run this command manually:" -ForegroundColor Yellow
    Write-Host "    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Cyan
}

Write-Host ""

# Step 3: Upgrade pip
Write-Host "Step 3: Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "  ✓ pip upgraded successfully" -ForegroundColor Green
} else {
    Write-Host "  ⚠ pip upgrade failed (continuing anyway)" -ForegroundColor Yellow
}

Write-Host ""

# Step 4: Install Dependencies
Write-Host "Step 4: Installing Dependencies (this may take a minute)..." -ForegroundColor Yellow
Write-Host "  Installing pandas..." -ForegroundColor Cyan
python -m pip install pandas --quiet
Write-Host "  Installing numpy..." -ForegroundColor Cyan
python -m pip install numpy --quiet
Write-Host "  Installing scikit-learn..." -ForegroundColor Cyan
python -m pip install scikit-learn --quiet
Write-Host "  Installing matplotlib..." -ForegroundColor Cyan
python -m pip install matplotlib --quiet
Write-Host "  Installing seaborn..." -ForegroundColor Cyan
python -m pip install seaborn --quiet
Write-Host "  Installing openpyxl..." -ForegroundColor Cyan
python -m pip install openpyxl --quiet
Write-Host "  Installing tabulate..." -ForegroundColor Cyan
python -m pip install tabulate --quiet
Write-Host "  Installing pytest..." -ForegroundColor Cyan
python -m pip install pytest --quiet
Write-Host "  Installing pytest-cov..." -ForegroundColor Cyan
python -m pip install pytest-cov --quiet

Write-Host "  ✓ All dependencies installed" -ForegroundColor Green

Write-Host ""

# Step 5: Verify Installation
Write-Host "Step 5: Verifying Installation..." -ForegroundColor Yellow
python -c "import pandas, numpy, sklearn, matplotlib, seaborn, openpyxl, tabulate, pytest; print('  ✓ All packages imported successfully')"

Write-Host ""

# Step 6: Check Dataset
Write-Host "Step 6: Checking Dataset..." -ForegroundColor Yellow
if (Test-Path "..\Sara's_Dataset.csv.xlsx") {
    Write-Host "  ✓ Dataset found: Sara's_Dataset.csv.xlsx" -ForegroundColor Green
} elseif (Test-Path "smartstudentml_students_500.csv") {
    Write-Host "  ✓ Dataset found: smartstudentml_students_500.csv" -ForegroundColor Green
} else {
    Write-Host "  ⚠ Dataset not found (will be needed to run the application)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "                    SETUP COMPLETE!" -ForegroundColor Green
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host ""
Write-Host "  1. Run system verification:" -ForegroundColor White
Write-Host "     python verify_system.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "  2. Start the application:" -ForegroundColor White
Write-Host "     python main.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "  3. Run tests:" -ForegroundColor White
Write-Host "     pytest -v" -ForegroundColor Cyan
Write-Host ""
Write-Host "To activate the virtual environment later, run:" -ForegroundColor Yellow
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "To deactivate the virtual environment, run:" -ForegroundColor Yellow
Write-Host "  deactivate" -ForegroundColor Cyan
Write-Host ""
