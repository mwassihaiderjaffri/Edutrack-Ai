# SmartStudentML - Quick Start Guide

## 🚀 Fast Setup (3 Commands)

### Method 1: Using Batch File (Easiest)

Just double-click `setup.bat` or run:

```cmd
setup.bat
```

That's it! The script will:
- Create virtual environment
- Install all dependencies
- Verify everything works

Then run the app:
```cmd
python main.py
```

---

### Method 2: Manual Setup (Step by Step)

#### 1. Open PowerShell/Command Prompt
Navigate to the project folder:
```powershell
cd "d:\Sara's Developed\SmartStudentML"
```

#### 2. Create Virtual Environment
```powershell
python -m venv venv
```

#### 3. Activate Virtual Environment

**On PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**On Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

If you get an error on PowerShell, run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### 4. Install Dependencies
```powershell
pip install -r requirements.txt
```

Or install individually:
```powershell
pip install pandas numpy scikit-learn matplotlib seaborn openpyxl tabulate pytest pytest-cov
```

#### 5. Verify Installation
```powershell
python verify_system.py
```

#### 6. Run the Application
```powershell
python main.py
```

---

## 📋 What You Should See

After running `python main.py`, you should see:

```
======================================================================
          SMARTSTUDENTML
     Student Academic Performance Analysis & Prediction System
======================================================================

INITIALIZING SMARTSTUDENTML SYSTEM
======================================================================

Loading dataset...
✓ Successfully loaded dataset from Sara's_Dataset.csv.xlsx

Validating dataset...
✓ Dataset validated: 500 valid records

Initializing modules...
✓ All modules initialized

======================================================================
SYSTEM READY
======================================================================

======================================================================
SMARTSTUDENTML - MAIN MENU
======================================================================

1.  View All Students
2.  Search Student
3.  Student Performance Analysis
4.  Predict Student CGPA
5.  Identify At-Risk Students
6.  Department-Wise Analysis
7.  Overall Academic Statistics
8.  Data Visualization
9.  Generate and Export Reports
10. Exit

======================================================================

Enter your choice (1-10):
```

---

## 🎯 Try These First

After the app starts, try:

1. **Option 7** - Overall Academic Statistics
   - See institution-wide metrics
   - No input required

2. **Option 1** - View All Students
   - Enter `10` to see first 10 students
   - Shows formatted table

3. **Option 8** - Data Visualization
   - Generates 5 professional charts
   - Saved in `output/visualizations/`

4. **Option 5** - Identify At-Risk Students
   - Shows students needing support
   - See risk factors and recommendations

5. **Option 4** - Predict Student CGPA
   - Enter sample academic data
   - Get ML-based prediction

---

## 🧪 Running Tests

After setup, verify everything works:

```powershell
pytest -v
```

You should see ~30 tests passing:
```
tests/test_data_loader.py::test_data_loader_initialization PASSED
tests/test_data_validator.py::test_validate_all PASSED
tests/test_ml_engine.py::test_train_models PASSED
...
====== 30 passed in X.XX seconds ======
```

---

## 🔧 Troubleshooting

### "python is not recognized"
**Solution:** Use `py` instead of `python`:
```cmd
py -m venv venv
py main.py
```

### "No module named 'pandas'"
**Solution:** Activate virtual environment first:
```powershell
.\venv\Scripts\Activate.ps1
```
Then install dependencies again.

### "Dataset not found"
**Solution:** The Excel file `Sara's_Dataset.csv.xlsx` should be in the parent folder:
```
d:\Sara's Developed\Sara's_Dataset.csv.xlsx
```
The app will auto-convert it to CSV on first run.

### Virtual environment not activating on PowerShell
**Solution:** Allow script execution:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Installation taking too long
**Solution:** Check your internet connection. Installing scikit-learn can take 1-2 minutes.

---

## 📂 File Locations

After running the app:

**Generated Charts:**
```
output/visualizations/
├── department_cgpa_TIMESTAMP.png
├── attendance_vs_cgpa_TIMESTAMP.png
├── cgpa_distribution_TIMESTAMP.png
├── score_comparison_TIMESTAMP.png
└── performance_by_semester_TIMESTAMP.png
```

**Generated Reports:**
```
output/reports/
├── overall_academic_report_TIMESTAMP.txt
├── at_risk_students_TIMESTAMP.csv
├── department_analysis_TIMESTAMP.csv
└── ml_model_evaluation_TIMESTAMP.txt
```

**Dataset (Auto-created):**
```
smartstudentml_students_500.csv
```

---

## 💡 Sample Menu Navigation

### Example 1: View Student Details
```
Main Menu > 2 (Search Student)
Enter Student ID: STU001

[Shows complete student profile]
```

### Example 2: Predict CGPA
```
Main Menu > 4 (Predict Student CGPA)

Enter values:
Attendance Percentage: 85
Study Hours Per Day: 5
Previous CGPA: 3.2
Assignment Score: 80
Quiz Score: 75
Assessment Score: 78
Midterm Score: 76
Final Score: 77
Department: CS
Semester: 3

Output: Predicted CGPA 3.15 / 4.0
```

### Example 3: Generate All Reports
```
Main Menu > 9 (Generate and Export Reports)
> 6 (Generate All Reports)

✓ All reports generated successfully
✓ Reports saved in: output/reports/
```

---

## 🎓 For Academic Submission

Include these files in your submission:
1. The entire `SmartStudentML/` folder
2. `README.md` - Full documentation
3. `PROJECT_REPORT.md` - Completion report
4. Generated reports from `output/reports/`
5. Generated charts from `output/visualizations/`
6. Test results: Run `pytest -v > test_results.txt`

---

## ⏱️ Time Estimates

- **Setup:** 2-3 minutes
- **First run:** 30 seconds (includes model training)
- **Subsequent runs:** Instant
- **Full test suite:** 10-20 seconds
- **Generate all visualizations:** 5-10 seconds
- **Generate all reports:** 2-3 seconds

---

## 🆘 Still Having Issues?

1. **Run the diagnostic:**
   ```powershell
   python verify_system.py
   ```
   This will tell you exactly what's wrong.

2. **Check Python version:**
   ```powershell
   python --version
   ```
   Must be 3.8 or higher.

3. **Check if virtual environment is active:**
   Your prompt should show `(venv)` at the beginning.

4. **Try fresh install:**
   ```powershell
   # Delete venv folder
   Remove-Item -Recurse -Force venv
   
   # Run setup again
   setup.bat
   ```

---

## 🎉 You're Ready!

Once setup completes:
1. Run `python main.py`
2. Explore the 10 menu options
3. Generate some visualizations (option 8)
4. Export reports (option 9)
5. Have fun analyzing student data!

---

**Need more help?** Check:
- `README.md` - Complete documentation
- `INSTALLATION.md` - Detailed installation guide
- `PROJECT_REPORT.md` - Full project details
