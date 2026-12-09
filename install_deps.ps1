# Installation script for SmartStudentML
Write-Host "Installing SmartStudentML Dependencies..." -ForegroundColor Green

# Install dependencies
python -m pip install pandas numpy scikit-learn matplotlib seaborn openpyxl tabulate pytest pytest-cov --quiet

Write-Host "`nInstallation complete!" -ForegroundColor Green
Write-Host "`nTo run the application, execute:" -ForegroundColor Yellow
Write-Host "  python main.py" -ForegroundColor Cyan
Write-Host "`nTo run tests, execute:" -ForegroundColor Yellow
Write-Host "  pytest -v" -ForegroundColor Cyan
