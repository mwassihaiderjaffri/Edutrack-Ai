"""
Student management module for SmartStudentML
Handles student record retrieval, search, and display
"""
import pandas as pd
from typing import Optional, List, Dict
from tabulate import tabulate


class StudentManager:
    """Manages student record operations"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
    
    def get_all_students(self, limit: Optional[int] = None) -> pd.DataFrame:
        """
        Get all student records
        
        Args:
            limit: Maximum number of records to return (None for all)
        
        Returns:
            DataFrame with student records
        """
        if limit:
            return self.df.head(limit)
        return self.df
    
    def search_student_by_id(self, student_id: str) -> Optional[pd.Series]:
        """
        Search for a student by Student_ID
        
        Args:
            student_id: The Student ID to search for
        
        Returns:
            Series with student data if found, None otherwise
        """
        result = self.df[self.df['Student_ID'] == student_id]
        if len(result) > 0:
            return result.iloc[0]
        return None
    
    def search_students_by_name(self, name: str, case_sensitive: bool = False) -> pd.DataFrame:
        """
        Search for students by name (partial match)
        
        Args:
            name: Name or partial name to search for
            case_sensitive: Whether search should be case sensitive
        
        Returns:
            DataFrame with matching students
        """
        if case_sensitive:
            mask = self.df['Name'].str.contains(name, na=False)
        else:
            mask = self.df['Name'].str.contains(name, case=False, na=False)
        
        return self.df[mask]
    
    def get_students_by_department(self, department: str) -> pd.DataFrame:
        """
        Get all students from a specific department
        
        Args:
            department: Department name
        
        Returns:
            DataFrame with students from that department
        """
        return self.df[self.df['Department'] == department]
    
    def get_students_by_semester(self, semester: int) -> pd.DataFrame:
        """
        Get all students in a specific semester
        
        Args:
            semester: Semester number
        
        Returns:
            DataFrame with students in that semester
        """
        return self.df[self.df['Semester'] == semester]
    
    def get_student_profile(self, student_id: str) -> Optional[Dict]:
        """
        Get complete academic profile for a student
        
        Args:
            student_id: The Student ID
        
        Returns:
            Dictionary with formatted student profile, None if not found
        """
        student = self.search_student_by_id(student_id)
        
        if student is None:
            return None
        
        profile = {
            'Basic Information': {
                'Student ID': student.get('Student_ID', 'N/A'),
                'Name': student.get('Name', 'N/A'),
                'Age': student.get('Age', 'N/A'),
                'Department': student.get('Department', 'N/A'),
                'Semester': student.get('Semester', 'N/A')
            },
            'Attendance': {
                'Total Lectures': student.get('Total_Lectures', 'N/A'),
                'Attended Lectures': student.get('Attended_Lectures', 'N/A'),
                'Attendance Percentage': f"{student.get('Attendance_Percentage', 0):.2f}%"
            },
            'Study Habits': {
                'Study Hours Per Day': f"{student.get('Study_Hours_Per_Day', 0):.2f} hours"
            },
            'Academic Scores': {
                'Assignment Score': f"{student.get('Assignment_Score', 0):.2f}/100",
                'Quiz Score': f"{student.get('Quiz_Score', 0):.2f}/100",
                'Assessment Score': f"{student.get('Assessment_Score', 0):.2f}/100",
                'Midterm Score': f"{student.get('Midterm_Score', 0):.2f}/100",
                'Final Score': f"{student.get('Final_Score', 0):.2f}/100"
            },
            'CGPA Information': {
                'Previous CGPA': f"{student.get('Previous_CGPA', 0):.2f}/4.0",
                'Last Result': student.get('Last_Result', 'N/A'),
                'Current CGPA': f"{student.get('Current_CGPA', 0):.2f}/4.0",
                'Current Result': student.get('Current_Result', 'N/A')
            }
        }
        
        return profile
    
    def display_students_table(self, df: pd.DataFrame, columns: Optional[List[str]] = None, 
                               max_rows: int = 50) -> str:
        """
        Display students in a formatted table
        
        Args:
            df: DataFrame to display
            columns: List of columns to display (None for key columns)
            max_rows: Maximum number of rows to display
        
        Returns:
            Formatted table string
        """
        if df.empty:
            return "No students found."
        
        # Default display columns if not specified
        if columns is None:
            columns = [
                'Student_ID', 'Name', 'Department', 'Semester',
                'Attendance_Percentage', 'Previous_CGPA', 'Current_CGPA', 'Current_Result'
            ]
        
        # Filter to available columns
        available_columns = [col for col in columns if col in df.columns]
        
        # Limit rows if needed
        display_df = df[available_columns].head(max_rows)
        
        # Format numeric columns
        formatted_df = display_df.copy()
        for col in formatted_df.columns:
            if formatted_df[col].dtype in ['float64', 'float32']:
                formatted_df[col] = formatted_df[col].apply(lambda x: f"{x:.2f}" if pd.notna(x) else "N/A")
        
        # Create table
        table = tabulate(formatted_df, headers='keys', tablefmt='grid', showindex=False)
        
        # Add summary if truncated
        if len(df) > max_rows:
            table += f"\n\n... showing {max_rows} of {len(df)} students"
        
        return table
    
    def display_student_profile(self, profile: Dict) -> str:
        """
        Display student profile in a formatted way
        
        Args:
            profile: Student profile dictionary
        
        Returns:
            Formatted profile string
        """
        if profile is None:
            return "Student not found."
        
        output = []
        output.append("=" * 70)
        output.append("STUDENT ACADEMIC PROFILE")
        output.append("=" * 70)
        
        for section_name, section_data in profile.items():
            output.append(f"\n{section_name}:")
            output.append("-" * 70)
            for key, value in section_data.items():
                output.append(f"  {key:.<40} {value}")
        
        output.append("=" * 70)
        
        return "\n".join(output)
    
    def get_total_students(self) -> int:
        """Get total number of students"""
        return len(self.df)
    
    def get_departments(self) -> List[str]:
        """Get list of unique departments"""
        return sorted(self.df['Department'].unique().tolist())
    
    def get_semesters(self) -> List[int]:
        """Get list of unique semesters"""
        return sorted(self.df['Semester'].unique().tolist())


if __name__ == "__main__":
    # Test the student manager
    from data_loader import load_student_data
    
    print("Testing StudentManager...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        manager = StudentManager(df)
        
        print(f"Total students: {manager.get_total_students()}")
        print(f"Departments: {manager.get_departments()}")
        print(f"Semesters: {manager.get_semesters()}")
        
        print("\n" + "=" * 70)
        print("First 5 students:")
        print("=" * 70)
        print(manager.display_students_table(manager.get_all_students(5)))
        
        # Test search
        print("\n" + "=" * 70)
        print("Testing student search:")
        print("=" * 70)
        first_student_id = df.iloc[0]['Student_ID']
        profile = manager.get_student_profile(first_student_id)
        if profile:
            print(manager.display_student_profile(profile))
    else:
        print(f"Cannot test student manager: {message}")
