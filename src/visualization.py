"""
Visualization module for SmartStudentML
Generates terminal-based charts and graphs for academic analysis
"""
import pandas as pd
import numpy as np
from typing import Optional, List
try:
    import plotext as plt
    plx = plt.figure  # Create shorthand alias
except ImportError:
    plt = None
    plx = None


class Visualizer:
    """Generates terminal-based visualizations for academic data"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
        if plt is None:
            print("Warning: plotext not installed. Install with: pip install plotext")
    
    def plot_cgpa_distribution(self):
        """Plot CGPA distribution histogram in terminal"""
        if plx is None or 'Current_CGPA' not in self.df.columns:
            return
        
        cgpa_data = self.df['Current_CGPA'].dropna().tolist()
        
        plx.clear()
        plx.hist(cgpa_data, bins=20)
        plx.title("CGPA Distribution")
        plx.show()
    
    def plot_attendance_distribution(self):
        """Plot attendance distribution histogram in terminal"""
        if plx is None or 'Attendance_Percentage' not in self.df.columns:
            return
        
        attendance_data = self.df['Attendance_Percentage'].dropna().tolist()
        
        plx.clear()
        plx.hist(attendance_data, bins=20)
        plx.title("Attendance Distribution")
        plx.show()
    
    def plot_score_comparison(self):
        """Plot comparison of academic scores as grouped bars"""
        if plx is None:
            return
        
        score_columns = ['Assignment_Score', 'Quiz_Score', 'Assessment_Score', 
                        'Midterm_Score', 'Final_Score']
        available_scores = [col for col in score_columns if col in self.df.columns]
        
        if len(available_scores) == 0:
            return
        
        averages = [self.df[col].mean() for col in available_scores]
        labels = [col.replace('_Score', '') for col in available_scores]
        
        plx.clear()
        plx.bar(labels, averages)
        plx.title("Average Academic Scores")
        plx.show()
    
    def plot_department_cgpa(self, dept_stats: dict):
        """Plot average CGPA by department"""
        if plx is None or not dept_stats:
            return
        
        departments = list(dept_stats.keys())
        cgpa_values = [dept_stats[dept]['avg_cgpa'] for dept in departments]
        
        plx.clear()
        plx.bar(departments, cgpa_values)
        plx.title("Average CGPA by Department")
        plx.show()
    
    def plot_department_attendance(self, dept_stats: dict):
        """Plot average attendance by department"""
        if plx is None or not dept_stats:
            return
        
        departments = list(dept_stats.keys())
        attendance_values = [dept_stats[dept]['avg_attendance'] for dept in departments]
        
        plx.clear()
        plx.bar(departments, attendance_values)
        plx.title("Average Attendance by Department")
        plx.show()
    
    def plot_department_scores(self, dept_stats: dict, score_type: str):
        """Plot average score by department for a specific score type"""
        if plx is None or not dept_stats:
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
        
        plx.clear()
        plx.bar(departments, score_values)
        plx.title(f"Average {title_name} by Department")
        plx.show()
    
    def plot_department_student_count(self, dept_stats: dict):
        """Plot number of students in each department"""
        if plx is None or not dept_stats:
            return
        
        departments = list(dept_stats.keys())
        counts = [dept_stats[dept]['student_count'] for dept in departments]
        
        plx.clear()
        plx.bar(departments, counts)
        plx.title("Number of Students by Department")
        plx.show()
    
    def plot_risk_distribution(self, at_risk_df: pd.DataFrame):
        """Plot at-risk student distribution by category"""
        if plx is None or at_risk_df is None or at_risk_df.empty:
            return
        
        if 'Risk_Category' not in at_risk_df.columns:
            return
        
        risk_counts = at_risk_df['Risk_Category'].value_counts()
        
        # Ensure all categories are present
        categories = ['High Risk', 'Medium Risk', 'Low Risk']
        counts = [risk_counts.get(cat, 0) for cat in categories]
        
        plx.clear()
        plx.bar(categories, counts)
        plx.title("At-Risk Students by Category")
        plx.show()
    
    def plot_at_risk_comparison(self, at_risk_df: pd.DataFrame):
        """Plot at-risk vs normal students comparison"""
        if plx is None:
            return
        
        total_students = len(self.df)
        at_risk_count = len(at_risk_df) if at_risk_df is not None and not at_risk_df.empty else 0
        normal_count = total_students - at_risk_count
        
        plx.clear()
        plx.bar(["Normal", "At-Risk"], [normal_count, at_risk_count])
        plx.title("At-Risk vs Normal Students")
        plx.show()


if __name__ == "__main__":
    # Test the visualizer
    from data_loader import DataLoader
    
    print("Testing Visualizer...")
    print("=" * 70)
    
    loader = DataLoader()
    success, message, df = loader.load_dataset()
    
    if success and df is not None:
        visualizer = Visualizer(df)
        
        print("\nTesting CGPA Distribution:")
        visualizer.plot_cgpa_distribution()
        
        print("\nTesting Attendance Distribution:")
        visualizer.plot_attendance_distribution()
        
        print("\nTesting Score Comparison:")
        visualizer.plot_score_comparison()
    else:
        print(f"Cannot test visualizer: {message}")
