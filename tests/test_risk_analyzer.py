"""
Tests for risk_analyzer module
"""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from risk_analyzer import RiskAnalyzer


@pytest.fixture
def sample_dataframe():
    """Create sample dataframe with at-risk students"""
    return pd.DataFrame({
        'Student_ID': ['STU001', 'STU002', 'STU003', 'STU004'],
        'Name': ['At Risk Student', 'Normal Student', 'High Risk Student', 'Low Risk Student'],
        'Department': ['CS', 'EE', 'ME', 'CS'],
        'Semester': [3, 3, 4, 2],
        'Attendance_Percentage': [65.0, 85.0, 50.0, 90.0],  # STU001 and STU003 low
        'Previous_CGPA': [1.8, 3.0, 1.5, 3.5],  # STU001 and STU003 low
        'Assignment_Score': [45.0, 80.0, 40.0, 85.0],  # STU001 and STU003 low
        'Quiz_Score': [48.0, 75.0, 42.0, 82.0],  # STU001 and STU003 low
        'Assessment_Score': [47.0, 78.0, 41.0, 83.0],
        'Midterm_Score': [46.0, 76.0, 38.0, 80.0],
        'Final_Score': [49.0, 77.0, 39.0, 81.0],
        'Current_CGPA': [1.9, 3.1, 1.6, 3.6],
        'Current_Result': ['Fail', 'Pass', 'Fail', 'Pass']
    })


def test_risk_analyzer_initialization(sample_dataframe):
    """Test RiskAnalyzer initialization"""
    analyzer = RiskAnalyzer(sample_dataframe)
    assert analyzer.df is not None
    assert len(analyzer.df) == 4


def test_identify_at_risk_students(sample_dataframe):
    """Test identifying at-risk students"""
    analyzer = RiskAnalyzer(sample_dataframe)
    at_risk = analyzer.identify_at_risk_students()
    
    assert at_risk is not None
    assert len(at_risk) > 0
    # Should identify at least STU001 and STU003
    assert len(at_risk) >= 2


def test_risk_categorization(sample_dataframe):
    """Test risk category assignment"""
    analyzer = RiskAnalyzer(sample_dataframe)
    at_risk = analyzer.identify_at_risk_students()
    
    if len(at_risk) > 0:
        assert 'Risk_Category' in at_risk.columns
        assert 'Risk_Count' in at_risk.columns
        # Check that high-risk student has multiple risk factors
        high_risk = at_risk[at_risk['Student_ID'] == 'STU003']
        if len(high_risk) > 0:
            assert high_risk.iloc[0]['Risk_Count'] >= 4


def test_get_at_risk_summary(sample_dataframe):
    """Test getting at-risk summary"""
    analyzer = RiskAnalyzer(sample_dataframe)
    at_risk = analyzer.identify_at_risk_students()
    summary = analyzer.get_at_risk_summary(at_risk)
    
    assert 'total_at_risk' in summary
    assert 'high_risk' in summary
    assert 'medium_risk' in summary
    assert 'low_risk' in summary
    assert 'percentage_at_risk' in summary


def test_improvement_recommendations(sample_dataframe):
    """Test getting improvement recommendations"""
    analyzer = RiskAnalyzer(sample_dataframe)
    recommendations = analyzer.get_improvement_recommendations("Low Attendance; Low Previous CGPA")
    
    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_display_at_risk_students(sample_dataframe):
    """Test displaying at-risk students"""
    analyzer = RiskAnalyzer(sample_dataframe)
    at_risk = analyzer.identify_at_risk_students()
    display_text = analyzer.display_at_risk_students(at_risk)
    
    assert isinstance(display_text, str)
    assert len(display_text) > 0


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
