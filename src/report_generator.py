"""
Report generation module for SmartStudentML
Generates and exports various academic reports
"""
import pandas as pd
from pathlib import Path
from typing import Tuple, Optional
from datetime import datetime

import config


class ReportGenerator:
    """Generates various academic reports"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
        config.create_directories()
    
    def _get_report_path(self, report_name: str, extension: str = 'txt') -> Path:
        """Generate report filepath with timestamp"""
        timestamp = datetime.now().strftime(config.TIMESTAMP_FORMAT)
        return config.REPORTS_DIR / f"{report_name}_{timestamp}.{extension}"
    
    def export_overall_report(self, stats: dict) -> Tuple[bool, str, Optional[Path]]:
        """
        Export overall academic report
        
        Args:
            stats: Dictionary with overall statistics
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            filepath = self._get_report_path('overall_academic_report', 'txt')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("=" * 80 + "\n")
                f.write("OVERALL ACADEMIC REPORT\n")
                f.write("=" * 80 + "\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total Students: {stats.get('total_students', 0)}\n")
                f.write("\n")
                
                f.write("-" * 80 + "\n")
                f.write("CGPA STATISTICS\n")
                f.write("-" * 80 + "\n")
                f.write(f"Average CGPA: {stats.get('Current_CGPA_mean', 0):.2f} / 4.0\n")
                f.write(f"Median CGPA: {stats.get('Current_CGPA_median', 0):.2f} / 4.0\n")
                f.write(f"Highest CGPA: {stats.get('Current_CGPA_max', 0):.2f} / 4.0\n")
                f.write(f"Lowest CGPA: {stats.get('Current_CGPA_min', 0):.2f} / 4.0\n")
                f.write("\n")
                
                f.write("-" * 80 + "\n")
                f.write("ATTENDANCE STATISTICS\n")
                f.write("-" * 80 + "\n")
                f.write(f"Average Attendance: {stats.get('Attendance_Percentage_mean', 0):.2f}%\n")
                f.write(f"Median Attendance: {stats.get('Attendance_Percentage_median', 0):.2f}%\n")
                f.write("\n")
                
                f.write("-" * 80 + "\n")
                f.write("PASS/FAIL STATISTICS\n")
                f.write("-" * 80 + "\n")
                f.write(f"Passed: {stats.get('pass_count', 0)}\n")
                f.write(f"Failed: {stats.get('fail_count', 0)}\n")
                f.write(f"Pass Rate: {stats.get('pass_rate', 0):.2f}%\n")
                f.write("=" * 80 + "\n")
            
            return True, f"Overall report saved to {filepath}", filepath
        
        except Exception as e:
            return False, f"Error exporting overall report: {str(e)}", None
    
    def export_at_risk_report(self, at_risk_df: pd.DataFrame) -> Tuple[bool, str, Optional[Path]]:
        """
        Export at-risk students report
        
        Args:
            at_risk_df: DataFrame with at-risk students
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            filepath = self._get_report_path('at_risk_students', 'csv')
            
            # Select relevant columns
            export_columns = [
                'Student_ID', 'Name', 'Department', 'Semester',
                'Risk_Category', 'Risk_Count', 'Risk_Factors',
                'Attendance_Percentage', 'Previous_CGPA', 'Current_CGPA'
            ]
            available_columns = [col for col in export_columns if col in at_risk_df.columns]
            
            at_risk_df[available_columns].to_csv(filepath, index=False)
            
            return True, f"At-risk students report saved to {filepath}", filepath
        
        except Exception as e:
            return False, f"Error exporting at-risk report: {str(e)}", None
    
    def export_department_report(self, dept_stats: pd.DataFrame) -> Tuple[bool, str, Optional[Path]]:
        """
        Export department-wise report
        
        Args:
            dept_stats: DataFrame with department statistics
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            filepath = self._get_report_path('department_analysis', 'csv')
            dept_stats.to_csv(filepath, index=False)
            
            return True, f"Department report saved to {filepath}", filepath
        
        except Exception as e:
            return False, f"Error exporting department report: {str(e)}", None
    
    def export_student_list(self, students_df: pd.DataFrame, report_name: str = 'student_list') -> Tuple[bool, str, Optional[Path]]:
        """
        Export student list
        
        Args:
            students_df: DataFrame with students
            report_name: Name for the report file
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            filepath = self._get_report_path(report_name, 'csv')
            students_df.to_csv(filepath, index=False)
            
            return True, f"Student list saved to {filepath}", filepath
        
        except Exception as e:
            return False, f"Error exporting student list: {str(e)}", None
    
    def export_ml_evaluation_report(self, evaluation_text: str) -> Tuple[bool, str, Optional[Path]]:
        """
        Export ML model evaluation report
        
        Args:
            evaluation_text: Formatted evaluation text
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            filepath = self._get_report_path('ml_model_evaluation', 'txt')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(evaluation_text)
            
            return True, f"ML evaluation report saved to {filepath}", filepath
        
        except Exception as e:
            return False, f"Error exporting ML evaluation report: {str(e)}", None


if __name__ == "__main__":
    # Test the report generator
    from data_loader import load_student_data
    from performance_analyzer import PerformanceAnalyzer
    
    print("Testing ReportGenerator...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        generator = ReportGenerator(df)
        analyzer = PerformanceAnalyzer(df)
        
        # Generate overall stats report
        stats = analyzer.calculate_overall_statistics()
        success, msg, path = generator.export_overall_report(stats)
        print(f"Overall Report: {msg}")
        
        # Export student list
        success, msg, path = generator.export_student_list(df.head(10), 'sample_students')
        print(f"Student List: {msg}")
        
        print("\n" + "=" * 70)
        print("Report Generator Test Complete")
        print("=" * 70)
    else:
        print(f"Cannot test report generator: {message}")
