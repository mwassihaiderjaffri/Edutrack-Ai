"""
Data validation module for SmartStudentML
Validates dataset structure, data types, and value ranges
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import config


class DataValidator:
    """Validates student dataset for required structure and data quality"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
        self.validation_results = {
            'valid': True,
            'errors': [],
            'warnings': [],
            'summary': {}
        }
    
    def validate_all(self) -> Dict:
        """
        Run all validation checks
        
        Returns:
            Dictionary with validation results
        """
        self.validate_columns()
        self.validate_data_types()
        self.validate_missing_values()
        self.validate_duplicate_ids()
        self.validate_value_ranges()
        self.validate_attendance_calculation()
        
        # Build summary
        self.validation_results['summary'] = {
            'total_records': len(self.df),
            'total_errors': len(self.validation_results['errors']),
            'total_warnings': len(self.validation_results['warnings']),
            'is_valid': self.validation_results['valid']
        }
        
        return self.validation_results
    
    def validate_columns(self) -> None:
        """Validate that all required columns are present"""
        actual_columns = set(self.df.columns)
        required_columns = set(config.REQUIRED_COLUMNS)
        
        missing_columns = required_columns - actual_columns
        extra_columns = actual_columns - required_columns
        
        if missing_columns:
            self.validation_results['valid'] = False
            self.validation_results['errors'].append(
                f"Missing required columns: {', '.join(missing_columns)}"
            )
        
        if extra_columns:
            self.validation_results['warnings'].append(
                f"Extra columns found (will be ignored): {', '.join(extra_columns)}"
            )
    
    def validate_data_types(self) -> None:
        """Validate data types of key columns"""
        # Numeric columns that should be convertible to numeric
        numeric_columns = [
            'Age', 'Semester', 'Total_Lectures', 'Attended_Lectures',
            'Attendance_Percentage', 'Study_Hours_Per_Day', 'Previous_CGPA',
            'Assignment_Score', 'Quiz_Score', 'Assessment_Score',
            'Midterm_Score', 'Final_Score', 'Current_CGPA'
        ]
        
        for col in numeric_columns:
            if col in self.df.columns:
                try:
                    # Try to convert to numeric
                    pd.to_numeric(self.df[col], errors='coerce')
                except:
                    self.validation_results['errors'].append(
                        f"Column '{col}' contains non-numeric values"
                    )
                    self.validation_results['valid'] = False
    
    def validate_missing_values(self) -> None:
        """Check for missing values in critical columns"""
        critical_columns = ['Student_ID', 'Name', 'Department', config.TARGET_VARIABLE]
        
        for col in critical_columns:
            if col in self.df.columns:
                missing_count = self.df[col].isnull().sum()
                if missing_count > 0:
                    self.validation_results['errors'].append(
                        f"Column '{col}' has {missing_count} missing values"
                    )
                    self.validation_results['valid'] = False
        
        # Check other columns for missing values (warning only)
        all_missing = self.df.isnull().sum()
        for col, count in all_missing.items():
            if count > 0 and col not in critical_columns:
                self.validation_results['warnings'].append(
                    f"Column '{col}' has {count} missing values"
                )
    
    def validate_duplicate_ids(self) -> None:
        """Check for duplicate Student IDs"""
        if 'Student_ID' in self.df.columns:
            duplicates = self.df['Student_ID'].duplicated().sum()
            if duplicates > 0:
                duplicate_ids = self.df[self.df['Student_ID'].duplicated()]['Student_ID'].tolist()
                self.validation_results['errors'].append(
                    f"Found {duplicates} duplicate Student_IDs: {duplicate_ids[:5]}"
                )
                self.validation_results['valid'] = False
    
    def validate_value_ranges(self) -> None:
        """Validate that values are within expected ranges"""
        # Validate CGPA ranges
        cgpa_columns = ['Previous_CGPA', 'Current_CGPA']
        for col in cgpa_columns:
            if col in self.df.columns:
                invalid = self.df[
                    (self.df[col].notna()) & 
                    ((self.df[col] < config.CGPA_MIN) | (self.df[col] > config.CGPA_MAX))
                ]
                if len(invalid) > 0:
                    self.validation_results['errors'].append(
                        f"Column '{col}' has {len(invalid)} values outside range [{config.CGPA_MIN}, {config.CGPA_MAX}]"
                    )
                    self.validation_results['valid'] = False
        
        # Validate score ranges (0-100)
        score_columns = ['Assignment_Score', 'Quiz_Score', 'Assessment_Score', 'Midterm_Score', 'Final_Score']
        for col in score_columns:
            if col in self.df.columns:
                invalid = self.df[
                    (self.df[col].notna()) & 
                    ((self.df[col] < config.SCORE_MIN) | (self.df[col] > config.SCORE_MAX))
                ]
                if len(invalid) > 0:
                    self.validation_results['errors'].append(
                        f"Column '{col}' has {len(invalid)} values outside range [{config.SCORE_MIN}, {config.SCORE_MAX}]"
                    )
                    self.validation_results['valid'] = False
        
        # Validate attendance percentage
        if 'Attendance_Percentage' in self.df.columns:
            invalid = self.df[
                (self.df['Attendance_Percentage'].notna()) & 
                ((self.df['Attendance_Percentage'] < config.ATTENDANCE_MIN) | 
                 (self.df['Attendance_Percentage'] > config.ATTENDANCE_MAX))
            ]
            if len(invalid) > 0:
                self.validation_results['errors'].append(
                    f"Attendance_Percentage has {len(invalid)} values outside range [0, 100]"
                )
                self.validation_results['valid'] = False
        
        # Validate age range
        if 'Age' in self.df.columns:
            invalid = self.df[
                (self.df['Age'].notna()) & 
                ((self.df['Age'] < config.AGE_MIN) | (self.df['Age'] > config.AGE_MAX))
            ]
            if len(invalid) > 0:
                self.validation_results['warnings'].append(
                    f"Age has {len(invalid)} values outside typical range [{config.AGE_MIN}, {config.AGE_MAX}]"
                )
    
    def validate_attendance_calculation(self) -> None:
        """Validate that attendance percentage matches attended/total lectures"""
        required_cols = ['Total_Lectures', 'Attended_Lectures', 'Attendance_Percentage']
        
        if all(col in self.df.columns for col in required_cols):
            # Calculate expected attendance percentage
            df_check = self.df[self.df['Total_Lectures'] > 0].copy()
            df_check['Calculated_Attendance'] = (
                (df_check['Attended_Lectures'] / df_check['Total_Lectures']) * 100
            )
            
            # Allow small tolerance for rounding differences
            tolerance = 1.0
            discrepancies = df_check[
                abs(df_check['Calculated_Attendance'] - df_check['Attendance_Percentage']) > tolerance
            ]
            
            if len(discrepancies) > 0:
                self.validation_results['warnings'].append(
                    f"Found {len(discrepancies)} records with attendance calculation discrepancies"
                )
    
    def get_cleaned_dataframe(self) -> pd.DataFrame:
        """
        Return a cleaned version of the dataframe
        Removes duplicates and handles basic issues
        
        Returns:
            Cleaned DataFrame
        """
        df_clean = self.df.copy()
        
        # Remove duplicate Student_IDs (keep first occurrence)
        if 'Student_ID' in df_clean.columns:
            df_clean = df_clean.drop_duplicates(subset=['Student_ID'], keep='first')
        
        # Convert numeric columns
        numeric_columns = [
            'Age', 'Semester', 'Total_Lectures', 'Attended_Lectures',
            'Attendance_Percentage', 'Study_Hours_Per_Day', 'Previous_CGPA',
            'Assignment_Score', 'Quiz_Score', 'Assessment_Score',
            'Midterm_Score', 'Final_Score', 'Current_CGPA'
        ]
        
        for col in numeric_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
        
        return df_clean


def validate_dataset(dataframe: pd.DataFrame) -> Tuple[bool, Dict]:
    """
    Convenience function to validate a dataset
    
    Args:
        dataframe: pandas DataFrame to validate
    
    Returns:
        Tuple of (is_valid: bool, validation_results: dict)
    """
    validator = DataValidator(dataframe)
    results = validator.validate_all()
    return results['valid'], results


if __name__ == "__main__":
    # Test the validator
    from data_loader import load_student_data
    
    print("Testing DataValidator...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        validator = DataValidator(df)
        results = validator.validate_all()
        
        print(f"Validation Results:")
        print(f"Valid: {results['valid']}")
        print(f"Total Records: {results['summary']['total_records']}")
        print(f"Total Errors: {results['summary']['total_errors']}")
        print(f"Total Warnings: {results['summary']['total_warnings']}")
        
        if results['errors']:
            print(f"\nErrors:")
            for error in results['errors']:
                print(f"  - {error}")
        
        if results['warnings']:
            print(f"\nWarnings:")
            for warning in results['warnings']:
                print(f"  - {warning}")
    else:
        print(f"Cannot test validator: {message}")
