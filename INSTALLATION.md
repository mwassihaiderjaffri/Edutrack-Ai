# SmartStudentML Installation Guide

## Quick Start Instructions

### Step 1: Navigate to Project Directory

Open PowerShell and navigate to the project folder:

```powershell
cd "d:\Sara's Developed\SmartStudentML"
```

### Step 2: Install Dependencies

**Option A - Using requirements.txt:**
```powershell
pip install -r requirements.txt
```

**Option B - Install individually:**
```powershell
pip install pandas numpy scikit-learn matplotlib seaborn openpyxl tabulate pytest pytest-cov
```

**Option C - Use installation script:**
```powershell
.\install_deps.ps1
```

### Step 3: Verify Installation

Run the verification script to test all components:

```powershell
python verify_system.py
```

This will check:
- All dependencies are installed
- All modules import correctly
- Dataset can be loaded
- All features are functional

### Step 4: Run the Application

Start the main application:

```powershell
python main.py
```

You should see the SmartStudentML main menu.

### Step 5: Run Automated Tests (Optional)

Execute the test suite:

```powershell
pytest -v
```

For coverage report:

```powershell
pytest --cov=src tests/ -v
```

## Troubleshooting

### Issue: "No module named 'pandas'" (or other package)

**Solution:** Install the missing package:
```powershell
pip install pandas
```

### Issue: "Dataset not found"

**Solution:** The system will automatically convert the Excel file `Sara's_Dataset.csv.xlsx` to CSV format on first run. Ensure this file is in the parent directory (`d:\Sara's Developed\`).

### Issue: PowerShell execution policy error

**Solution:** Allow script execution:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Python not recognized

**Solution:** Ensure Python is in your PATH. Try using `py` instead of `python`:
```powershell
py main.py
```

## System Requirements

- **Python:** 3.8 or higher
- **Operating System:** Windows 10/11
- **RAM:** Minimum 4GB (8GB recommended)
- **Disk Space:** ~500MB for dependencies

## Project Structure After Installation

```
SmartStudentML/
├── main.py                          # Run this to start the application
├── config.py                        # Configuration settings
├── requirements.txt                 # Dependencies list
├── README.md                        # Full documentation
├── INSTALLATION.md                  # This file
├── verify_system.py                 # System verification script
├── smartstudentml_students_500.csv  # Dataset (auto-created)
├── src/                             # Source modules
├── tests/                           # Test files
├── models/                          # Saved ML models (auto-created)
└── output/                          # Generated reports & charts (auto-created)
    ├── reports/
    └── visualizations/
```

## First Run Workflow

1. **Install dependencies** (Step 2 above)
2. **Run verify_system.py** to confirm everything works
3. **Run main.py** to start the application
4. **Navigate through the menu** to explore features
5. **Generate visualizations** (Menu Option 8)
6. **Export reports** (Menu Option 9)

## Testing Workflow

1. **Install pytest** (included in requirements.txt)
2. **Run pytest -v** to execute all tests
3. **Review test results** - all should pass
4. **Run verify_system.py** for integration check

## Common Commands

| Task | Command |
|------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Run application | `python main.py` |
| Run tests | `pytest -v` |
| Verify system | `python verify_system.py` |
| Test coverage | `pytest --cov=src tests/ -v` |

## Need Help?

If you encounter issues:

1. Run `python verify_system.py` to diagnose problems
2. Check that all dependencies are installed
3. Ensure you're in the correct directory
4. Verify Python version: `python --version` (should be 3.8+)

## Next Steps

After successful installation:

1. Read `README.md` for full documentation
2. Explore the main menu options
3. Try predicting CGPA (Option 4)
4. Generate visualizations (Option 8)
5. Export reports for review (Option 9)

---

**Installation Status Checklist:**

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Verification script passes (`python verify_system.py`)
- [ ] Application runs (`python main.py`)
- [ ] Tests pass (`pytest -v`)

Once all items are checked, your installation is complete!
