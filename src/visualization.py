"""
Visualization module for SmartStudentML
Generates terminal-based charts and graphs for academic analysis
"""
import pandas as pd
import numpy as np
from typing import Optional, List
try:
    import plotext as plt
except ImportError:
    plt = None


class Visualizer:
    """Generates terminal-based visualizations for academic data"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
        if plt is None:
            print("Warning: plotext not installed. Install with: pip install plotext")
    
    def plot_cgpa_distribution(self):
        """Plot CGPA distribution histogram in terminal"""
        if plt is None or 'Current_CGPA' not in self.df.columns:
            return
        
        cgpa_data = self.df['Current_CGPA'].dropna()
        
        plt.clf()
        plt.hist(cgpa_data.tolist(), bins=20)
        plt.title("CGPA Distribution")
        plt.xlabel("CGPA")
        plt.ylabel("Number of Students")
        plt.show()
    
    def plot_attendance_distribution(self):
        """Plot attendance distribution histogram in terminal"""
        if plt is None or 'Attendance_Percentage' not in self.df.columns:
            return
        
        attendance_data = self.df['Attendance_Percentage'].dropna()
        
        plt.clf()
        plt.hist(attendance_data.tolist(), bins=20)
        plt.title("Attendance Distribution")
        plt.xlabel("Attendance (%)")
        plt.ylabel("Number of Students")
        plt.show()
    
    def plot_score_comparison(self):
        """Plot comparison of academic scores as grouped bars"""
        if plt is None:
            return
        
        score_columns = ['Assignment_Score', 'Quiz_Score', 'Assessment_Score', 
                        'Midterm_Score', 'Final_Score']
        available_scores = [col for col in score_columns if col in self.df.columns]
        
        if len(available_scores) == 0:
            return
        
        averages = [self.df[col].mean() for col in available_scores]
        labels = [col.replace('_Score', '') for col in available_scores]
        
        plt.clf()
        plt.bar(labels, averages)
        plt.title("Average Academic Scores")
        plt.xlabel("Score Type")
        plt.ylabel("Average Score (out of 100)")
        plt.ylim(0, 100)
        plt.show()
    
    def plot_department_cgpa(self, dept_stats: dict):
        """Plot average CGPA by department"""
        if plt is None or not dept_stats:
            return
        
        departments = list(dept_stats.keys())
        cgpa_values = [dept_stats[dept]['avg_cgpa'] for dept in departments]
        
        plt.clf()
        plt.bar(departments, cgpa_values)
        plt.title("Average CGPA by Department")
        plt.xlabel("Department")
        plt.ylabel("Average CGPA")
        plt.ylim(0, 4.0)
        plt.show()
    
    def plot_department_attendance(self, dept_stats: dict):
        """Plot average attendance by department"""
        if plt is None or not dept_stats:
            return
        
        departments = list(dept_stats.keys())
        attendance_values = [dept_stats[dept]['avg_attendance'] for dept in departments]
        
        plt.clf()
        plt.bar(departments, attendance_values)
        plt.title("Average Attendance by Department")
        plt.xlabel("Department")
        plt.ylabel("Average Attendance (%)")
        plt.ylim(0, 100)
        plt.show()
    
    def plot_department_scores(self, dept_stats: dict, score_type: str):
        """Plot average score by department for a specific score type"""
        if plt is None or not dept_stats:
            return
        
        # Map score types to keys in dept_stats
        score_key_map = {
            'Assignment_Score': 'avg_assignment_score',
            'Quiz_Score': 'avg_quiz_score',
            'Assessment_Score': 'avg_assessment_score',
            'Midterm_Score': 'avg_midterm_score',
            'Final_Score': 'avg_final_score'
        }
        
        if score_type not in score_key_map:
            return
        
        score_key = score_key_map[score_type]
        departments = list(dept_stats.keys())
        score_values = [dept_stats[dept].get(score_key, 0) for dept in departments]
        
        # Format title
        title_name = score_type.replace('_', ' ').title()
        
        plt.clf()
        plt.bar(departments, score_values)
        plt.title(f"Average {title_name} by Department")
        plt.xlabel("Department")
        plt.ylabel(f"Average {title_name}")
        plt.ylim(0, 100)
        plt.show()
    
    def plot_department_student_count(self, dept_stats: dict):
        """Plot number of students in each department"""
        if plt is None or not dept_stats:
            return
        
        departments = list(dept_stats.keys())
        counts = [dept_stats[dept]['student_count'] for dept in departments]
        
        plt.clf()
        plt.bar(departments, counts)
        plt.title("Number of Students by Department")
        plt.xlabel("Department")
        plt.ylabel("Number of Students")
        plt.show()
    
    def plot_risk_distribution(self, at_risk_df: pd.DataFrame):
        """Plot at-risk student distribution by category"""
        if plt is None or at_risk_df is None or at_risk_df.empty:
            return
        
        if 'Risk_Category' not in at_risk_df.columns:
            return
        
        risk_counts = at_risk_df['Risk_Category'].value_counts()
        
        # Ensure all categories are present
        categories = ['High Risk', 'Medium Risk', 'Low Risk']
        counts = [risk_counts.get(cat, 0) for cat in categories]
        
        plt.clf()
        plt.bar(categories, counts)
        plt.title("At-Risk Students by Category")
        plt.xlabel("Risk Category")
        plt.ylabel("Number of Students")
        plt.show()
    
    def plot_at_risk_comparison(self, at_risk_df: pd.DataFrame):
        """Plot at-risk vs normal students comparison"""
        if plt is None:
            return
        
        total_students = len(self.df)
        at_risk_count = len(at_risk_df) if at_risk_df is not None and not at_risk_df.empty else 0
        normal_count = total_students - at_risk_count
        
        plt.clf()
        plt.bar(["Normal", "At-Risk"], [normal_count, at_risk_count])
        plt.title("At-Risk vs Normal Students")
        plt.xlabel("Status")
        plt.ylabel("Number of Students")
        plt.show()
    
    def plot_attendance_vs_cgpa_scatter(self):
        """Plot attendance vs CGPA scatter plot"""
        if plt is None or 'Attendance_Percentage' not in self.df.columns or 'Current_CGPA' not in self.df.columns:
            return
        
        attendance = self.df['Attendance_Percentage'].dropna()
        cgpa = self.df.loc[attendance.index, 'Current_CGPA'].dropna()
        
        # Align indices
        common_idx = attendance.index.intersection(cgpa.index)
        attendance = attendance.loc[common_idx]
        cgpa = cgpa.loc[common_idx]
        
        plt.clf()
        plt.scatter(attendance.tolist(), cgpa.tolist())
        plt.title("Attendance vs CGPA")
        plt.xlabel("Attendance (%)")
        plt.ylabel("CGPA")
        plt.ylim(0, 4.0)
        plt.xlim(0, 100)
        plt.show()


if __name__ == "__main__":
    # Test the visualizer
    from data_loader import load_student_data
    
    print("Testing Visualizer...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        visualizer = Visualizer(df)
        
        print("\nTesting CGPA Distribution:")
        visualizer.plot_cgpa_distribution()
        
        print("\nTesting Department CGPA:")
        visualizer.plot_department_cgpa()
    else:
        print(f"Cannot test visualizer: {message}")
