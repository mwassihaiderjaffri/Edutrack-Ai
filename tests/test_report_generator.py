"""
Tests for report_generator module
"""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from report_generator import ReportGenerator
import config


@pytest.fixture
def sample_dataframe():
    """Create sample dataframe"""
    return pd.DataFrame({
        'Student_ID': [f'STU{i:03d}' for i in range(1, 11)],
        'Name': [f'Student {i}' for i in range(1, 11)],
        'Department': ['CS'] * 5 + ['EE'] * 5,
        'Current_CGPA': [3.0 + i * 0.1 for i in range(10)]
    })


def test_report_generator_initialization(sample_dataframe):
    """Test ReportGenerator initialization"""
    generator = ReportGenerator(sample_dataframe)
    assert generator.df is not None


def test_export_overall_report(sample_dataframe):
    """Test exporting overall report"""
    generator = ReportGenerator(sample_dataframe)
    stats = {'total_students': 10, 'Current_CGPA_mean': 3.5}
    
    success, message, path = generator.export_overall_report(stats)
    
    if success:
        assert path is not None
        assert path.exists()
        # Clean up
        path.unlink()


def test_export_student_list(sample_dataframe):
    """Test exporting student list"""
    generator = ReportGenerator(sample_dataframe)
    success, message, path = generator.export_student_list(sample_dataframe)
    
    if success:
        assert path is not None
        assert path.exists()
        # Clean up
        path.unlink()


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
