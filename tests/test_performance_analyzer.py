"""
Tests for performance_analyzer module
"""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from performance_analyzer import PerformanceAnalyzer


@pytest.fixture
def sample_dataframe():
    """Create sample dataframe"""
    return pd.DataFrame({
        'Student_ID': [f'STU{i:03d}' for i in range(1, 21)],
        'Department': ['CS'] * 10 + ['EE'] * 10,
        'Semester': [3] * 20,
        'Attendance_Percentage': [80 + i for i in range(20)],
        'Current_CGPA': [2.5 + i * 0.1 for i in range(20)],
        'Previous_CGPA': [2.4 + i * 0.1 for i in range(20)],
        'Assignment_Score': [70 + i for i in range(20)],
        'Quiz_Score': [70 + i for i in range(20)],
        'Assessment_Score': [70 + i for i in range(20)],
        'Midterm_Score': [70 + i for i in range(20)],
        'Final_Score': [70 + i for i in range(20)],
        'Current_Result': ['Pass'] * 18 + ['Fail'] * 2
    })


def test_analyzer_initialization(sample_dataframe):
    """Test PerformanceAnalyzer initialization"""
    analyzer = PerformanceAnalyzer(sample_dataframe)
    assert analyzer.df is not None


def test_calculate_overall_statistics(sample_dataframe):
    """Test calculating overall statistics"""
    analyzer = PerformanceAnalyzer(sample_dataframe)
    stats = analyzer.calculate_overall_statistics()
    
    assert stats is not None
    assert 'total_students' in stats
    assert 'Current_CGPA_mean' in stats
    assert 'Attendance_Percentage_mean' in stats


def test_get_department_statistics(sample_dataframe):
    """Test department statistics"""
    analyzer = PerformanceAnalyzer(sample_dataframe)
    dept_stats = analyzer.get_department_statistics()
    
    assert dept_stats is not None
    assert len(dept_stats) > 0


def test_analyze_attendance_impact(sample_dataframe):
    """Test attendance impact analysis"""
    analyzer = PerformanceAnalyzer(sample_dataframe)
    analysis = analyzer.analyze_attendance_impact()
    
    assert 'correlation' in analysis
    assert isinstance(analysis['correlation'], float)


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
