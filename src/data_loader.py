"""
Data loading module for SmartStudentML
Handles loading and initial preparation of student dataset
"""
import pandas as pd
from pathlib import Path
from typing import Optional, Tuple
import config


class DataLoader:
    """Handles loading student data from CSV or Excel files"""
    
    def __init__(self):
        self.dataset_path: Optional[Path] = None
        self.dataframe: Optional[pd.DataFrame] = None
    
    def load_dataset(self, filepath: Optional[Path] = None) -> Tuple[bool, str, Optional[pd.DataFrame]]:
        """
        Load student dataset from file
        
        Args:
            filepath: Path to dataset file (optional, uses config default if not provided)
        
        Returns:
            Tuple of (success: bool, message: str, dataframe: Optional[pd.DataFrame])
        """
        try:
            # Determine which file to load
            if filepath is None:
                # Try the expected CSV file first
                if config.DATASET_PATH.exists():
                    filepath = config.DATASET_PATH
                # Fall back to the alternative Excel file
                elif config.ALTERNATIVE_DATASET.exists():
                    filepath = config.ALTERNATIVE_DATASET
                else:
                    return False, f"Dataset not found. Expected: {config.DATASET_PATH}", None
            
            # Check if file exists
            if not filepath.exists():
                return False, f"File not found: {filepath}", None
            
            # Load based on file extension
            file_extension = filepath.suffix.lower()
            
            if file_extension == '.csv':
                self.dataframe = pd.read_csv(filepath)
                self.dataset_path = filepath
                message = f"Successfully loaded CSV dataset from {filepath.name}"
            
            elif file_extension in ['.xlsx', '.xls']:
                self.dataframe = pd.read_excel(filepath)
                self.dataset_path = filepath
                message = f"Successfully loaded Excel dataset from {filepath.name}"
                
                # Optionally convert and save as CSV for future use
                csv_path = config.DATASET_PATH
                if not csv_path.exists():
                    self.dataframe.to_csv(csv_path, index=False)
                    message += f"\nConverted and saved as CSV: {csv_path.name}"
            
            else:
                return False, f"Unsupported file format: {file_extension}. Expected .csv, .xlsx, or .xls", None
            
            # Basic check
            if self.dataframe.empty:
                return False, "Dataset is empty", None
            
            return True, message, self.dataframe
        
        except Exception as e:
            return False, f"Error loading dataset: {str(e)}", None
    
    def get_dataframe(self) -> Optional[pd.DataFrame]:
        """
        Get the loaded dataframe
        
        Returns:
            DataFrame if loaded, None otherwise
        """
        return self.dataframe
    
    def get_dataset_info(self) -> dict:
        """
        Get basic information about the loaded dataset
        
        Returns:
            Dictionary with dataset information
        """
        if self.dataframe is None:
            return {"loaded": False}
        
        return {
            "loaded": True,
            "filepath": str(self.dataset_path),
            "num_rows": len(self.dataframe),
            "num_columns": len(self.dataframe.columns),
            "columns": list(self.dataframe.columns),
            "memory_usage": f"{self.dataframe.memory_usage(deep=True).sum() / 1024:.2f} KB"
        }
    
    def reload_dataset(self) -> Tuple[bool, str, Optional[pd.DataFrame]]:
        """
        Reload the dataset from the last used path
        
        Returns:
            Tuple of (success: bool, message: str, dataframe: Optional[pd.DataFrame])
        """
        if self.dataset_path is None:
            return self.load_dataset()
        return self.load_dataset(self.dataset_path)


def load_student_data(filepath: Optional[Path] = None) -> Tuple[bool, str, Optional[pd.DataFrame]]:
    """
    Convenience function to load student data
    
    Args:
        filepath: Optional path to dataset file
    
    Returns:
        Tuple of (success: bool, message: str, dataframe: Optional[pd.DataFrame])
    """
    loader = DataLoader()
    return loader.load_dataset(filepath)


if __name__ == "__main__":
    # Test the data loader
    print("Testing DataLoader...")
    print("=" * 70)
    
    loader = DataLoader()
    success, message, df = loader.load_dataset()
    
    print(message)
    print("=" * 70)
    
    if success and df is not None:
        print(f"\nDataset loaded successfully!")
        print(f"Rows: {len(df)}")
        print(f"Columns: {len(df.columns)}")
        print(f"\nFirst 5 rows:")
        print(df.head())
    else:
        print(f"\nFailed to load dataset")
