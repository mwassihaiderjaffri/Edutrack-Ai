"""
Configuration settings for SmartStudentML application
"""
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "output"
REPORTS_DIR = OUTPUT_DIR / "reports"
VISUALIZATIONS_DIR = OUTPUT_DIR / "visualizations"

# Dataset configuration
DATASET_FILENAME = "smartstudentml_students_500.csv"
DATASET_PATH = PROJECT_ROOT / DATASET_FILENAME

# Alternative dataset location (Excel file from user)
ALTERNATIVE_DATASET = PROJECT_ROOT.parent / "Sara's_Dataset.csv.xlsx"

# Required dataset columns
REQUIRED_COLUMNS = [
    'Student_ID', 'Name', 'Age', 'Department', 'Semester',
    'Total_Lectures', 'Attended_Lectures', 'Attendance_Percentage',
    'Study_Hours_Per_Day', 'Previous_CGPA', 'Last_Result',
    'Assignment_Score', 'Quiz_Score', 'Assessment_Score',
    'Midterm_Score', 'Final_Score', 'Current_CGPA', 'Current_Result'
]

# Feature configuration for ML
ML_FEATURES = [
    'Attendance_Percentage',
    'Study_Hours_Per_Day',
    'Previous_CGPA',
    'Assignment_Score',
    'Quiz_Score',
    'Assessment_Score',
    'Midterm_Score',
    'Final_Score',
    'Department',
    'Semester'
]

TARGET_VARIABLE = 'Current_CGPA'

CATEGORICAL_FEATURES = ['Department']

# Features to exclude from ML training
EXCLUDED_FEATURES = ['Student_ID', 'Name', 'Current_Result', 'Last_Result', 
                     'Total_Lectures', 'Attended_Lectures']

# Data validation thresholds
CGPA_MIN = 0.0
CGPA_MAX = 4.0
SCORE_MIN = 0
SCORE_MAX = 100
AGE_MIN = 15
AGE_MAX = 50
ATTENDANCE_MIN = 0.0
ATTENDANCE_MAX = 100.0

# At-risk student identification thresholds (configurable)
RISK_THRESHOLDS = {
    'attendance_low': 75.0,          # Below 75% attendance
    'cgpa_low': 2.0,                 # Below 2.0 CGPA
    'assignment_low': 50.0,          # Below 50% assignment score
    'quiz_low': 50.0,                # Below 50% quiz score
    'assessment_low': 50.0,          # Below 50% assessment score
    'midterm_low': 50.0,             # Below 50% midterm score
    'final_low': 50.0                # Below 50% final score
}

# ML Model configuration
RANDOM_SEED = 42
TEST_SIZE = 0.2
CROSS_VALIDATION_FOLDS = 5

# Models to compare
ML_MODELS = [
    'DummyRegressor',
    'LinearRegression',
    'DecisionTreeRegressor',
    'RandomForestRegressor',
    'GradientBoostingRegressor'
]

# Visualization configuration
PLOT_STYLE = 'seaborn-v0_8-darkgrid'
FIGURE_SIZE = (12, 6)
FIGURE_DPI = 100
PLOT_COLOR_PALETTE = 'Set2'

# Display configuration
MAX_DISPLAY_ROWS = 50          # Maximum rows to display in terminal
TABLE_MAX_WIDTH = 150          # Maximum table width in characters

# File naming patterns
TIMESTAMP_FORMAT = "%Y%m%d_%H%M%S"

# Create necessary directories
def create_directories():
    """Create required project directories if they don't exist"""
    directories = [DATA_DIR, MODELS_DIR, OUTPUT_DIR, REPORTS_DIR, VISUALIZATIONS_DIR]
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
    return True

if __name__ == "__main__":
    # Test configuration
    create_directories()
    print("Configuration loaded successfully")
    print(f"Project Root: {PROJECT_ROOT}")
    print(f"Dataset Path: {DATASET_PATH}")
    print(f"Output Directory: {OUTPUT_DIR}")
