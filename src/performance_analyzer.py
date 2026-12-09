"""
Performance analysis module for SmartStudentML
Calculates and analyzes academic performance statistics
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from tabulate import tabulate


class PerformanceAnalyzer:
    """Analyzes student academic performance"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
    
    def calculate_overall_statistics(self) -> Dict:
        """
        Calculate overall academic statistics
        
        Returns:
            Dictionary with comprehensive statistics
        """
        stats = {}
        
        # Calculate averages
        numeric_columns = [
            'Attendance_Percentage', 'Study_Hours_Per_Day', 'Previous_CGPA',
            'Assignment_Score', 'Quiz_Score', 'Assessment_Score',
            'Midterm_Score', 'Final_Score', 'Current_CGPA'
        ]
        
        for col in numeric_columns:
            if col in self.df.columns:
                stats[f'{col}_mean'] = self.df[col].mean()
                stats[f'{col}_median'] = self.df[col].median()
                stats[f'{col}_std'] = self.df[col].std()
                stats[f'{col}_min'] = self.df[col].min()
                stats[f'{col}_max'] = self.df[col].max()
        
        # Count results
        if 'Current_Result' in self.df.columns:
            result_counts = self.df['Current_Result'].value_counts().to_dict()
            stats['pass_count'] = result_counts.get('Pass', 0)
            stats['fail_count'] = result_counts.get('Fail', 0)
            stats['pass_rate'] = (stats['pass_count'] / len(self.df)) * 100 if len(self.df) > 0 else 0
        
        # Department count
        if 'Department' in self.df.columns:
            stats['total_departments'] = self.df['Department'].nunique()
        
        # Semester count
        if 'Semester' in self.df.columns:
            stats['total_semesters'] = self.df['Semester'].nunique()
        
        stats['total_students'] = len(self.df)
        
        return stats
    
    def get_department_statistics(self) -> pd.DataFrame:
        """
        Calculate statistics by department
        
        Returns:
            DataFrame with department-wise statistics
        """
        if 'Department' not in self.df.columns:
            return pd.DataFrame()
        
        dept_stats = self.df.groupby('Department').agg({
            'Student_ID': 'count',
            'Attendance_Percentage': 'mean',
            'Current_CGPA': ['mean', 'min', 'max'],
            'Assignment_Score': 'mean',
            'Quiz_Score': 'mean',
            'Assessment_Score': 'mean',
            'Midterm_Score': 'mean',
            'Final_Score': 'mean'
        }).round(2)
        
        # Flatten multi-level columns
        dept_stats.columns = ['_'.join(col).strip('_') for col in dept_stats.columns.values]
        dept_stats = dept_stats.rename(columns={
            'Student_ID_count': 'Total_Students',
            'Attendance_Percentage_mean': 'Avg_Attendance',
            'Current_CGPA_mean': 'Avg_CGPA',
            'Current_CGPA_min': 'Min_CGPA',
            'Current_CGPA_max': 'Max_CGPA',
            'Assignment_Score_mean': 'Avg_Assignment',
            'Quiz_Score_mean': 'Avg_Quiz',
            'Assessment_Score_mean': 'Avg_Assessment',
            'Midterm_Score_mean': 'Avg_Midterm',
            'Final_Score_mean': 'Avg_Final'
        })
        
        return dept_stats.reset_index()
    
    def get_semester_statistics(self) -> pd.DataFrame:
        """
        Calculate statistics by semester
        
        Returns:
            DataFrame with semester-wise statistics
        """
        if 'Semester' not in self.df.columns:
            return pd.DataFrame()
        
        sem_stats = self.df.groupby('Semester').agg({
            'Student_ID': 'count',
            'Attendance_Percentage': 'mean',
            'Current_CGPA': ['mean', 'min', 'max'],
            'Assignment_Score': 'mean',
            'Final_Score': 'mean'
        }).round(2)
        
        # Flatten multi-level columns
        sem_stats.columns = ['_'.join(col).strip('_') for col in sem_stats.columns.values]
        sem_stats = dept_stats.rename(columns={
            'Student_ID_count': 'Total_Students',
            'Attendance_Percentage_mean': 'Avg_Attendance',
            'Current_CGPA_mean': 'Avg_CGPA',
            'Current_CGPA_min': 'Min_CGPA',
            'Current_CGPA_max': 'Max_CGPA',
            'Assignment_Score_mean': 'Avg_Assignment',
            'Final_Score_mean': 'Avg_Final'
        })
        
        return sem_stats.reset_index()
    
    def get_top_performers(self, n: int = 10, by: str = 'Current_CGPA') -> pd.DataFrame:
        """
        Get top performing students
        
        Args:
            n: Number of top students to return
            by: Column to sort by
        
        Returns:
            DataFrame with top performers
        """
        if by not in self.df.columns:
            return pd.DataFrame()
        
        return self.df.nlargest(n, by)[
            ['Student_ID', 'Name', 'Department', 'Semester', by, 'Attendance_Percentage']
        ]
    
    def get_low_performers(self, n: int = 10, by: str = 'Current_CGPA') -> pd.DataFrame:
        """
        Get lowest performing students
        
        Args:
            n: Number of students to return
            by: Column to sort by
        
        Returns:
            DataFrame with low performers
        """
        if by not in self.df.columns:
            return pd.DataFrame()
        
        return self.df.nsmallest(n, by)[
            ['Student_ID', 'Name', 'Department', 'Semester', by, 'Attendance_Percentage']
        ]
    
    def analyze_attendance_impact(self) -> Dict:
        """
        Analyze the relationship between attendance and CGPA
        
        Returns:
            Dictionary with correlation analysis
        """
        if 'Attendance_Percentage' not in self.df.columns or 'Current_CGPA' not in self.df.columns:
            return {}
        
        correlation = self.df['Attendance_Percentage'].corr(self.df['Current_CGPA'])
        
        # Categorize students by attendance
        high_attendance = self.df[self.df['Attendance_Percentage'] >= 80]
        medium_attendance = self.df[(self.df['Attendance_Percentage'] >= 60) & 
                                     (self.df['Attendance_Percentage'] < 80)]
        low_attendance = self.df[self.df['Attendance_Percentage'] < 60]
        
        analysis = {
            'correlation': correlation,
            'high_attendance_count': len(high_attendance),
            'high_attendance_avg_cgpa': high_attendance['Current_CGPA'].mean() if len(high_attendance) > 0 else 0,
            'medium_attendance_count': len(medium_attendance),
            'medium_attendance_avg_cgpa': medium_attendance['Current_CGPA'].mean() if len(medium_attendance) > 0 else 0,
            'low_attendance_count': len(low_attendance),
            'low_attendance_avg_cgpa': low_attendance['Current_CGPA'].mean() if len(low_attendance) > 0 else 0
        }
        
        return analysis
    
    def display_overall_statistics(self, stats: Dict) -> str:
        """
        Format overall statistics for display
        
        Args:
            stats: Statistics dictionary
        
        Returns:
            Formatted string
        """
        output = []
        output.append("=" * 70)
        output.append("OVERALL ACADEMIC STATISTICS")
        output.append("=" * 70)
        
        output.append(f"\nTotal Students: {stats.get('total_students', 0)}")
        output.append(f"Total Departments: {stats.get('total_departments', 0)}")
        output.append(f"Total Semesters: {stats.get('total_semesters', 0)}")
        
        output.append("\n" + "-" * 70)
        output.append("Current CGPA Statistics:")
        output.append("-" * 70)
        output.append(f"  Average CGPA: {stats.get('Current_CGPA_mean', 0):.2f} / 4.0")
        output.append(f"  Median CGPA: {stats.get('Current_CGPA_median', 0):.2f} / 4.0")
        output.append(f"  Highest CGPA: {stats.get('Current_CGPA_max', 0):.2f} / 4.0")
        output.append(f"  Lowest CGPA: {stats.get('Current_CGPA_min', 0):.2f} / 4.0")
        output.append(f"  Std Deviation: {stats.get('Current_CGPA_std', 0):.2f}")
        
        output.append("\n" + "-" * 70)
        output.append("Attendance Statistics:")
        output.append("-" * 70)
        output.append(f"  Average Attendance: {stats.get('Attendance_Percentage_mean', 0):.2f}%")
        output.append(f"  Median Attendance: {stats.get('Attendance_Percentage_median', 0):.2f}%")
        output.append(f"  Highest Attendance: {stats.get('Attendance_Percentage_max', 0):.2f}%")
        output.append(f"  Lowest Attendance: {stats.get('Attendance_Percentage_min', 0):.2f}%")
        
        output.append("\n" + "-" * 70)
        output.append("Academic Scores (Average):")
        output.append("-" * 70)
        output.append(f"  Assignment Score: {stats.get('Assignment_Score_mean', 0):.2f} / 100")
        output.append(f"  Quiz Score: {stats.get('Quiz_Score_mean', 0):.2f} / 100")
        output.append(f"  Assessment Score: {stats.get('Assessment_Score_mean', 0):.2f} / 100")
        output.append(f"  Midterm Score: {stats.get('Midterm_Score_mean', 0):.2f} / 100")
        output.append(f"  Final Score: {stats.get('Final_Score_mean', 0):.2f} / 100")
        
        output.append("\n" + "-" * 70)
        output.append("Pass/Fail Statistics:")
        output.append("-" * 70)
        output.append(f"  Passed: {stats.get('pass_count', 0)}")
        output.append(f"  Failed: {stats.get('fail_count', 0)}")
        output.append(f"  Pass Rate: {stats.get('pass_rate', 0):.2f}%")
        
        output.append("=" * 70)
        
        return "\n".join(output)
    
    def display_department_statistics(self, dept_stats: pd.DataFrame) -> str:
        """
        Format department statistics for display
        
        Args:
            dept_stats: Department statistics DataFrame
        
        Returns:
            Formatted table string
        """
        if dept_stats.empty:
            return "No department statistics available."
        
        output = []
        output.append("=" * 70)
        output.append("DEPARTMENT-WISE STATISTICS")
        output.append("=" * 70)
        output.append("")
        
        table = tabulate(dept_stats, headers='keys', tablefmt='grid', showindex=False, floatfmt=".2f")
        output.append(table)
        output.append("")
        output.append("=" * 70)
        
        return "\n".join(output)


if __name__ == "__main__":
    # Test the performance analyzer
    from data_loader import load_student_data
    
    print("Testing PerformanceAnalyzer...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        analyzer = PerformanceAnalyzer(df)
        
        # Overall statistics
        stats = analyzer.calculate_overall_statistics()
        print(analyzer.display_overall_statistics(stats))
        
        # Department statistics
        print("\n")
        dept_stats = analyzer.get_department_statistics()
        print(analyzer.display_department_statistics(dept_stats))
        
        # Attendance impact
        print("\nAttendance Impact Analysis:")
        print("=" * 70)
        attendance_analysis = analyzer.analyze_attendance_impact()
        print(f"Correlation between attendance and CGPA: {attendance_analysis.get('correlation', 0):.3f}")
    else:
        print(f"Cannot test performance analyzer: {message}")
