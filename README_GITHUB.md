# 🎓 EduTrack-AI

**AI-Powered Student Academic Performance Analysis & Prediction System for Educators**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![ML](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)](https://scikit-learn.org/)
[![Tests](https://img.shields.io/badge/Tests-30%2B-brightgreen.svg)](tests/)

> **EduTrack-AI** helps educators monitor student performance, predict academic outcomes, and identify at-risk students using machine learning - all through an intuitive terminal interface.

---

## 🌟 **Key Features**

### 📊 **Performance Analytics**
- Comprehensive student performance tracking
- Department-wise academic analysis
- Attendance vs performance correlation
- Real-time statistical insights

### 🤖 **Machine Learning**
- **CGPA Prediction** using 5 ML algorithms
- Automatic best model selection
- Cross-validation for accuracy
- Individual student predictions

### ⚠️ **Risk Identification**
- Multi-factor at-risk student detection
- Early intervention recommendations
- Customizable risk thresholds
- Detailed risk factor analysis

### 📈 **Data Visualization**
- 5 professional chart types
- Department comparison graphs
- Attendance-CGPA scatter plots
- Performance distribution histograms

### 📄 **Report Generation**
- Export to CSV and TXT formats
- Overall academic reports
- At-risk student lists
- ML model evaluation reports

---

## 🚀 **Quick Start**

### **Installation**

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/EduTrack-AI.git
cd EduTrack-AI

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### **Run the Application**

```bash
python main.py
```

### **Run Tests**

```bash
pytest -v
```

---

## 📋 **System Requirements**

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: ~500MB for dependencies

---

## 🎯 **Usage Examples**

### **View Overall Statistics**
```
Main Menu > 7 (Overall Academic Statistics)
```
Displays institution-wide metrics including average CGPA, attendance, pass rates, and more.

### **Identify At-Risk Students**
```
Main Menu > 5 (Identify At-Risk Students)
```
Shows students who may need academic support with specific risk factors.

### **Predict Student CGPA**
```
Main Menu > 4 (Predict Student CGPA)
```
Enter student academic data to get an ML-based CGPA prediction.

### **Generate Visualizations**
```
Main Menu > 8 (Data Visualization)
```
Creates 5 professional charts saved in `output/visualizations/`

---

## 🏗️ **Project Structure**

```
EduTrack-AI/
├── main.py                    # Application entry point
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── README.md                  # Documentation
│
├── src/                       # Source code modules
│   ├── data_loader.py         # Dataset loading
│   ├── data_validator.py      # Data validation
│   ├── student_manager.py     # Student operations
│   ├── performance_analyzer.py # Performance analysis
│   ├── ml_engine.py           # Machine learning
│   ├── risk_analyzer.py       # Risk identification
│   ├── visualization.py       # Chart generation
│   ├── report_generator.py    # Report export
│   └── menu.py                # Terminal interface
│
├── tests/                     # Automated tests (30+ cases)
│   ├── test_data_loader.py
│   ├── test_data_validator.py
│   ├── test_ml_engine.py
│   ├── test_risk_analyzer.py
│   └── ...
│
└── output/                    # Generated files
    ├── reports/               # Exported reports
    └── visualizations/        # Generated charts
```

---

## 🤖 **Machine Learning Pipeline**

### **Models Compared**
1. **DummyRegressor** - Baseline model
2. **Linear Regression** - Simple linear relationships
3. **Decision Tree** - Non-linear patterns
4. **Random Forest** - Ensemble learning (usually best)
5. **Gradient Boosting** - Advanced ensemble

### **Evaluation Metrics**
- **MAE** (Mean Absolute Error)
- **RMSE** (Root Mean Squared Error)
- **R² Score** (Coefficient of Determination)

### **Features Used**
- Attendance Percentage
- Study Hours Per Day
- Previous CGPA
- Assignment, Quiz, Assessment Scores
- Midterm & Final Exam Scores
- Department
- Semester

---

## 📊 **Sample Output**

### **At-Risk Students Report**
```
╔════════════╦═══════════╦════════════╦═══════════════════════════╗
║ Student ID ║ Name      ║ Risk Level ║ Risk Factors              ║
╠════════════╬═══════════╬════════════╬═══════════════════════════╣
║ STU042     ║ John Doe  ║ High Risk  ║ Low Attendance;           ║
║            ║           ║            ║ Low Previous CGPA;        ║
║            ║           ║            ║ Weak Assignment Perf      ║
╚════════════╩═══════════╩════════════╩═══════════════════════════╝
```

### **CGPA Prediction**
```
Predicted CGPA: 3.15 / 4.0
Interpretation: Good performance expected
Model: Random Forest Regressor
Confidence (R² Score): 0.892
```

---

## 🧪 **Testing**

The project includes comprehensive automated tests:

```bash
# Run all tests
pytest -v

# Run with coverage
pytest --cov=src tests/ -v

# Run specific test file
pytest tests/test_ml_engine.py -v
```

**Test Coverage**: 30+ test cases across 7 test files

---

## 📈 **Visualization Examples**

| Chart Type | Description |
|------------|-------------|
| **Department CGPA** | Bar chart comparing average CGPA by department |
| **Attendance vs CGPA** | Scatter plot showing correlation |
| **CGPA Distribution** | Histogram of student CGPA distribution |
| **Score Comparison** | Box plot of assignment, quiz, exam scores |
| **Semester Performance** | Line chart of CGPA trends by semester |

---

## 🎓 **Dataset Structure**

The system works with student datasets containing:

| Column | Type | Description |
|--------|------|-------------|
| Student_ID | String | Unique student identifier |
| Name | String | Student name |
| Department | String | Academic department |
| Attendance_Percentage | Float | Attendance rate (0-100) |
| Previous_CGPA | Float | Previous semester CGPA (0-4) |
| Assignment_Score | Float | Assignment score (0-100) |
| Quiz_Score | Float | Quiz score (0-100) |
| Midterm_Score | Float | Midterm exam score (0-100) |
| Final_Score | Float | Final exam score (0-100) |
| Current_CGPA | Float | Current CGPA (target variable) |

**Sample dataset with 500 synthetic student records included for testing.**

---

## ⚙️ **Configuration**

Customize risk thresholds in `config.py`:

```python
RISK_THRESHOLDS = {
    'attendance_low': 75.0,    # Below 75% attendance
    'cgpa_low': 2.0,           # Below 2.0 CGPA
    'assignment_low': 50.0,    # Below 50% assignment score
    'quiz_low': 50.0,          # Below 50% quiz score
    # ... more thresholds
}
```

---

## 🔒 **Data Privacy**

- All student data is processed locally
- No data is sent to external servers
- Synthetic dataset included for testing
- Supports CSV and Excel file formats

---

## 🛠️ **Tech Stack**

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core language |
| **pandas** | Data manipulation |
| **NumPy** | Numerical computing |
| **scikit-learn** | Machine learning |
| **matplotlib** | Visualization |
| **seaborn** | Statistical graphics |
| **pytest** | Testing framework |

---

## 📝 **Documentation**

- **README.md** - Main documentation
- **INSTALLATION.md** - Detailed setup guide
- **QUICKSTART.md** - Fast start guide
- **PROJECT_REPORT.md** - Complete project details
- Inline code documentation with docstrings

---

## 🤝 **Contributing**

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 **Acknowledgments**

- Built for educators to support student success
- Inspired by the need for data-driven academic interventions
- Uses industry-standard ML libraries and best practices

---

## 📧 **Contact**

For questions or support, please open an issue on GitHub.

---

## 🌟 **Star This Repository**

If you find EduTrack-AI helpful, please give it a star! ⭐

---

**Made with ❤️ for Educators**

*Helping teachers identify and support students who need it most.*
