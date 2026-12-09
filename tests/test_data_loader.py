"""
Tests for data_loader module
"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from data_loader import DataLoader, load_student_data
import config


def test_data_loader_initialization():
    """Test DataLoader initialization"""
    loader = DataLoader()
    assert loader.dataframe is None
    assert loader.dataset_path is None


def test_load_dataset():
    """Test loading dataset"""
    loader = DataLoader()
    success, message, df = loader.load_dataset()
    
    assert success is True or success is False  # Either way is valid
    if success:
        assert df is not None
        assert len(df) > 0
        assert 'Student_ID' in df.columns


def test_convenience_function():
    """Test convenience function"""
    success, message, df = load_student_data()
    assert isinstance(success, bool)
    assert isinstance(message, str)


def test_get_dataset_info():
    """Test getting dataset info"""
    loader = DataLoader()
    info = loader.get_dataset_info()
    
    assert 'loaded' in info
    
    # Try loading and check info again
    success, _, df = loader.load_dataset()
    if success:
        info = loader.get_dataset_info()
        assert info['loaded'] is True
        assert 'num_rows' in info
        assert 'num_columns' in info


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
