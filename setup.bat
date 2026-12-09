@echo off
REM SmartStudentML - Quick Setup Batch Script
REM Alternative to PowerShell script for easier execution

echo.
echo ========================================================================
echo           SmartStudentML - Automated Setup Script
echo ========================================================================
echo.

REM Step 1: Create Virtual Environment
echo Step 1: Creating Virtual Environment...
if exist "venv\" (
    echo   Virtual environment already exists. Skipping creation.
) else (
    python -m venv venv
    if errorlevel 1 (
        echo   X Failed to create virtual environment
        pause
        exit /b 1
    )
    echo   + Virtual environment created successfully
)
echo.

REM Step 2: Activate Virtual Environment
echo Step 2: Activating Virtual Environment...
call venv\Scripts\activate.bat
echo   + Virtual environment activated
echo.

REM Step 3: Upgrade pip
echo Step 3: Upgrading pip...
python -m pip install --upgrade pip --quiet
echo   + pip upgraded successfully
echo.

REM Step 4: Install Dependencies
echo Step 4: Installing Dependencies (this may take a minute)...
echo   Installing pandas...
python -m pip install pandas --quiet
echo   Installing numpy...
python -m pip install numpy --quiet
echo   Installing scikit-learn...
python -m pip install scikit-learn --quiet
echo   Installing matplotlib...
python -m pip install matplotlib --quiet
echo   Installing seaborn...
python -m pip install seaborn --quiet
echo   Installing openpyxl...
python -m pip install openpyxl --quiet
echo   Installing tabulate...
python -m pip install tabulate --quiet
echo   Installing pytest...
python -m pip install pytest --quiet
echo   Installing pytest-cov...
python -m pip install pytest-cov --quiet
echo   + All dependencies installed
echo.

REM Step 5: Verify Installation
echo Step 5: Verifying Installation...
python -c "import pandas, numpy, sklearn, matplotlib, seaborn, openpyxl, tabulate, pytest; print('  + All packages imported successfully')"
echo.

REM Step 6: Check Dataset
echo Step 6: Checking Dataset...
if exist "..\Sara's_Dataset.csv.xlsx" (
    echo   + Dataset found: Sara's_Dataset.csv.xlsx
) else if exist "smartstudentml_students_500.csv" (
    echo   + Dataset found: smartstudentml_students_500.csv
) else (
    echo   ! Dataset not found ^(will be needed to run the application^)
)
echo.

echo ========================================================================
echo                     SETUP COMPLETE!
echo ========================================================================
echo.
echo Next Steps:
echo.
echo   1. Run system verification:
echo      python verify_system.py
echo.
echo   2. Start the application:
echo      python main.py
echo.
echo   3. Run tests:
echo      pytest -v
echo.
echo The virtual environment is now active in this window.
echo To use it in a new window, run: venv\Scripts\activate.bat
echo.
pause
