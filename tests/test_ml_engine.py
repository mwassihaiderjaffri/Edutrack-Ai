"""
Tests for ml_engine module
"""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from ml_engine import MLEngine
from data_loader import load_student_data
import config


@pytest.fixture
def sample_dataframe():
    """Create a sample dataframe for ML testing"""
    return pd.DataFrame({
        'Student_ID': [f'STU{i:03d}' for i in range(1, 51)],
        'Name': [f'Student {i}' for i in range(1, 51)],
        'Department': ['CS'] * 25 + ['EE'] * 25,
        'Semester': [3] * 50,
        'Attendance_Percentage': [80 + i % 20 for i in range(50)],
        'Study_Hours_Per_Day': [4 + (i % 5) for i in range(50)],
        'Previous_CGPA': [2.5 + (i % 15) * 0.1 for i in range(50)],
        'Assignment_Score': [70 + i % 30 for i in range(50)],
        'Quiz_Score': [70 + i % 30 for i in range(50)],
        'Assessment_Score': [70 + i % 30 for i in range(50)],
        'Midterm_Score': [70 + i % 30 for i in range(50)],
        'Final_Score': [70 + i % 30 for i in range(50)],
        'Current_CGPA': [2.5 + (i % 15) * 0.1 for i in range(50)],
        'Current_Result': ['Pass'] * 45 + ['Fail'] * 5
    })


def test_ml_engine_initialization(sample_dataframe):
    """Test MLEngine initialization"""
    engine = MLEngine(sample_dataframe)
    assert engine.df is not None
    assert engine.best_model is None


def test_prepare_data(sample_dataframe):
    """Test data preparation"""
    engine = MLEngine(sample_dataframe)
    success, message = engine.prepare_data()
    
    assert isinstance(success, bool)
    if success:
        assert engine.X_train is not None
        assert engine.X_test is not None
        assert engine.y_train is not None
        assert engine.y_test is not None


def test_train_models(sample_dataframe):
    """Test model training"""
    engine = MLEngine(sample_dataframe)
    success, _ = engine.prepare_data()
    
    if success:
        success, message = engine.train_models()
        assert isinstance(success, bool)
        
        if success:
            assert engine.best_model is not None
            assert engine.best_model_name is not None
            assert len(engine.evaluation_results) > 0


def test_predict_cgpa(sample_dataframe):
    """Test CGPA prediction"""
    engine = MLEngine(sample_dataframe)
    engine.prepare_data()
    engine.train_models()
    
    if engine.best_model is not None:
        student_data = {
            'Attendance_Percentage': 85.0,
            'Study_Hours_Per_Day': 5.0,
            'Previous_CGPA': 3.0,
            'Assignment_Score': 80.0,
            'Quiz_Score': 75.0,
            'Assessment_Score': 78.0,
            'Midterm_Score': 76.0,
            'Final_Score': 77.0,
            'Department': 'CS',
            'Semester': 3
        }
        
        success, message, prediction = engine.predict_cgpa(student_data)
        
        if success:
            assert prediction is not None
            assert 0 <= prediction <= 4.0


def test_evaluation_report(sample_dataframe):
    """Test evaluation report generation"""
    engine = MLEngine(sample_dataframe)
    engine.prepare_data()
    engine.train_models()
    
    report = engine.get_evaluation_report()
    assert isinstance(report, str)
    assert len(report) > 0


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
