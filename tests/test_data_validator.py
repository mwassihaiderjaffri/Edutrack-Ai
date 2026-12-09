"""
Tests for data_validator module
"""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from data_validator import DataValidator, validate_dataset
from data_loader import load_student_data


@pytest.fixture
def sample_dataframe():
    """Create a sample valid dataframe for testing"""
    return pd.DataFrame({
        'Student_ID': ['STU001', 'STU002', 'STU003'],
        'Name': ['Student A', 'Student B', 'Student C'],
        'Age': [20, 21, 19],
        'Department': ['CS', 'EE', 'ME'],
        'Semester': [3, 4, 2],
        'Total_Lectures': [50, 50, 50],
        'Attended_Lectures': [45, 40, 48],
        'Attendance_Percentage': [90.0, 80.0, 96.0],
        'Study_Hours_Per_Day': [5.0, 4.0, 6.0],
        'Previous_CGPA': [3.5, 3.2, 3.8],
        'Last_Result': ['Pass', 'Pass', 'Pass'],
        'Assignment_Score': [85.0, 75.0, 90.0],
        'Quiz_Score': [80.0, 70.0, 88.0],
        'Assessment_Score': [82.0, 72.0, 89.0],
        'Midterm_Score': [78.0, 68.0, 85.0],
        'Final_Score': [80.0, 70.0, 87.0],
        'Current_CGPA': [3.6, 3.1, 3.9],
        'Current_Result': ['Pass', 'Pass', 'Pass']
    })


def test_validator_initialization(sample_dataframe):
    """Test DataValidator initialization"""
    validator = DataValidator(sample_dataframe)
    assert validator.df is not None
    assert len(validator.df) == 3


def test_validate_all(sample_dataframe):
    """Test validate_all method"""
    validator = DataValidator(sample_dataframe)
    results = validator.validate_all()
    
    assert 'valid' in results
    assert 'errors' in results
    assert 'warnings' in results
    assert 'summary' in results


def test_validate_columns(sample_dataframe):
    """Test column validation"""
    validator = DataValidator(sample_dataframe)
    validator.validate_columns()
    # Should have no errors for valid dataframe
    assert validator.validation_results['valid'] is True


def test_missing_column():
    """Test detection of missing columns"""
    df = pd.DataFrame({'Student_ID': ['STU001'], 'Name': ['Test']})
    validator = DataValidator(df)
    validator.validate_columns()
    # Should have errors for missing columns
    assert len(validator.validation_results['errors']) > 0


def test_duplicate_id_detection():
    """Test duplicate Student_ID detection"""
    df = pd.DataFrame({
        'Student_ID': ['STU001', 'STU001', 'STU002'],
        'Name': ['A', 'B', 'C']
    })
    validator = DataValidator(df)
    validator.validate_duplicate_ids()
    # Should detect duplicates
    assert len(validator.validation_results['errors']) > 0


def test_cgpa_range_validation(sample_dataframe):
    """Test CGPA range validation"""
    # Add invalid CGPA
    df = sample_dataframe.copy()
    df.loc[0, 'Current_CGPA'] = 5.0  # Invalid (> 4.0)
    
    validator = DataValidator(df)
    validator.validate_value_ranges()
    
    # Should detect invalid CGPA
    assert len(validator.validation_results['errors']) > 0


def test_get_cleaned_dataframe(sample_dataframe):
    """Test cleaned dataframe generation"""
    validator = DataValidator(sample_dataframe)
    cleaned_df = validator.get_cleaned_dataframe()
    
    assert cleaned_df is not None
    assert len(cleaned_df) > 0


def test_convenience_function(sample_dataframe):
    """Test convenience function"""
    is_valid, results = validate_dataset(sample_dataframe)
    assert isinstance(is_valid, bool)
    assert isinstance(results, dict)


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
