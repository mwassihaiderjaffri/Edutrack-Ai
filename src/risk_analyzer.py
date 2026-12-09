"""
Risk analysis module for SmartStudentML
Identifies students who may need academic support
"""
import pandas as pd
from typing import List, Dict, Tuple
from tabulate import tabulate
import config


class RiskAnalyzer:
    """Analyzes and identifies at-risk students"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()
        self.risk_thresholds = config.RISK_THRESHOLDS
    
    def identify_at_risk_students(self, custom_thresholds: Dict = None) -> pd.DataFrame:
        """
        Identify students who may need academic support
        
        Args:
            custom_thresholds: Optional custom risk thresholds
        
        Returns:
            DataFrame with at-risk students and their risk factors
        """
        thresholds = custom_thresholds if custom_thresholds else self.risk_thresholds
        
        # Create a copy for analysis
        risk_df = self.df.copy()
        
        # Initialize risk columns
        risk_df['Risk_Factors'] = ''
        risk_df['Risk_Count'] = 0
        risk_df['Risk_Category'] = 'Normal'
        
        # Check each risk factor
        risk_factors_list = []
        
        # Low attendance
        if 'Attendance_Percentage' in risk_df.columns:
            low_attendance = risk_df['Attendance_Percentage'] < thresholds['attendance_low']
            risk_df.loc[low_attendance, 'Risk_Count'] += 1
            risk_df.loc[low_attendance, 'Risk_Factors'] += 'Low Attendance; '
        
        # Low previous CGPA
        if 'Previous_CGPA' in risk_df.columns:
            low_cgpa = risk_df['Previous_CGPA'] < thresholds['cgpa_low']
            risk_df.loc[low_cgpa, 'Risk_Count'] += 1
            risk_df.loc[low_cgpa, 'Risk_Factors'] += 'Low Previous CGPA; '
        
        # Low assignment score
        if 'Assignment_Score' in risk_df.columns:
            low_assignment = risk_df['Assignment_Score'] < thresholds['assignment_low']
            risk_df.loc[low_assignment, 'Risk_Count'] += 1
            risk_df.loc[low_assignment, 'Risk_Factors'] += 'Weak Assignment Performance; '
        
        # Low quiz score
        if 'Quiz_Score' in risk_df.columns:
            low_quiz = risk_df['Quiz_Score'] < thresholds['quiz_low']
            risk_df.loc[low_quiz, 'Risk_Count'] += 1
            risk_df.loc[low_quiz, 'Risk_Factors'] += 'Low Quiz Scores; '
        
        # Low assessment score
        if 'Assessment_Score' in risk_df.columns:
            low_assessment = risk_df['Assessment_Score'] < thresholds['assessment_low']
            risk_df.loc[low_assessment, 'Risk_Count'] += 1
            risk_df.loc[low_assessment, 'Risk_Factors'] += 'Poor Assessment Performance; '
        
        # Low midterm score
        if 'Midterm_Score' in risk_df.columns:
            low_midterm = risk_df['Midterm_Score'] < thresholds['midterm_low']
            risk_df.loc[low_midterm, 'Risk_Count'] += 1
            risk_df.loc[low_midterm, 'Risk_Factors'] += 'Low Midterm Score; '
        
        # Low final score
        if 'Final_Score' in risk_df.columns:
            low_final = risk_df['Final_Score'] < thresholds['final_low']
            risk_df.loc[low_final, 'Risk_Count'] += 1
            risk_df.loc[low_final, 'Risk_Factors'] += 'Low Final Score; '
        
        # Categorize risk level
        risk_df.loc[risk_df['Risk_Count'] >= 4, 'Risk_Category'] = 'High Risk'
        risk_df.loc[(risk_df['Risk_Count'] >= 2) & (risk_df['Risk_Count'] < 4), 'Risk_Category'] = 'Medium Risk'
        risk_df.loc[(risk_df['Risk_Count'] == 1), 'Risk_Category'] = 'Low Risk'
        
        # Filter only at-risk students
        at_risk = risk_df[risk_df['Risk_Count'] > 0].copy()
        
        # Clean up risk factors string
        at_risk['Risk_Factors'] = at_risk['Risk_Factors'].str.rstrip('; ')
        
        # Sort by risk level
        at_risk = at_risk.sort_values('Risk_Count', ascending=False)
        
        return at_risk
    
    def get_at_risk_summary(self, at_risk_df: pd.DataFrame) -> Dict:
        """
        Get summary statistics for at-risk students
        
        Args:
            at_risk_df: DataFrame with at-risk students
        
        Returns:
            Dictionary with summary statistics
        """
        if at_risk_df.empty:
            return {
                'total_at_risk': 0,
                'high_risk': 0,
                'medium_risk': 0,
                'low_risk': 0,
                'percentage_at_risk': 0.0
            }
        
        total_students = len(self.df)
        
        summary = {
            'total_at_risk': len(at_risk_df),
            'high_risk': len(at_risk_df[at_risk_df['Risk_Category'] == 'High Risk']),
            'medium_risk': len(at_risk_df[at_risk_df['Risk_Category'] == 'Medium Risk']),
            'low_risk': len(at_risk_df[at_risk_df['Risk_Category'] == 'Low Risk']),
            'percentage_at_risk': (len(at_risk_df) / total_students * 100) if total_students > 0 else 0
        }
        
        return summary
    
    def get_improvement_recommendations(self, student_risk_factors: str) -> List[str]:
        """
        Get improvement recommendations based on risk factors
        
        Args:
            student_risk_factors: String containing risk factors
        
        Returns:
            List of recommendations
        """
        recommendations = []
        
        if 'Low Attendance' in student_risk_factors:
            recommendations.append("Improve class attendance - aim for 80%+ attendance rate")
        
        if 'Low Previous CGPA' in student_risk_factors or 'Low CGPA' in student_risk_factors:
            recommendations.append("Seek academic counseling to improve overall performance")
            recommendations.append("Consider tutoring or study groups")
        
        if 'Weak Assignment Performance' in student_risk_factors:
            recommendations.append("Focus on completing assignments on time and with quality")
            recommendations.append("Ask instructors for feedback on assignments")
        
        if 'Low Quiz Scores' in student_risk_factors:
            recommendations.append("Review quiz topics regularly and practice more problems")
            recommendations.append("Form study groups to prepare for quizzes together")
        
        if 'Poor Assessment Performance' in student_risk_factors:
            recommendations.append("Develop better test-taking strategies")
            recommendations.append("Review assessment criteria and rubrics carefully")
        
        if 'Low Midterm Score' in student_risk_factors:
            recommendations.append("Intensive review of first-half course material needed")
            recommendations.append("Meet with instructor to discuss midterm performance")
        
        if 'Low Final Score' in student_risk_factors:
            recommendations.append("Comprehensive review of all course material required")
            recommendations.append("Attend exam preparation sessions if available")
        
        # General recommendations
        if len(recommendations) >= 3:
            recommendations.append("Consider reducing course load next semester if struggling")
            recommendations.append("Utilize campus academic support resources")
        
        return recommendations
    
    def display_at_risk_students(self, at_risk_df: pd.DataFrame, max_rows: int = 50) -> str:
        """
        Format at-risk students for display
        
        Args:
            at_risk_df: DataFrame with at-risk students
            max_rows: Maximum rows to display
        
        Returns:
            Formatted string
        """
        if at_risk_df.empty:
            return "No at-risk students identified."
        
        output = []
        output.append("=" * 70)
        output.append("AT-RISK STUDENTS IDENTIFICATION REPORT")
        output.append("=" * 70)
        
        # Summary
        summary = self.get_at_risk_summary(at_risk_df)
        output.append(f"\nTotal Students: {len(self.df)}")
        output.append(f"At-Risk Students: {summary['total_at_risk']} ({summary['percentage_at_risk']:.1f}%)")
        output.append(f"  - High Risk: {summary['high_risk']}")
        output.append(f"  - Medium Risk: {summary['medium_risk']}")
        output.append(f"  - Low Risk: {summary['low_risk']}")
        
        # Risk thresholds used
        output.append("\n" + "-" * 70)
        output.append("Risk Identification Thresholds:")
        output.append("-" * 70)
        output.append(f"  Attendance < {self.risk_thresholds['attendance_low']}%")
        output.append(f"  Previous CGPA < {self.risk_thresholds['cgpa_low']}")
        output.append(f"  Assignment Score < {self.risk_thresholds['assignment_low']}")
        output.append(f"  Quiz Score < {self.risk_thresholds['quiz_low']}")
        output.append(f"  Assessment Score < {self.risk_thresholds['assessment_low']}")
        output.append(f"  Midterm Score < {self.risk_thresholds['midterm_low']}")
        output.append(f"  Final Score < {self.risk_thresholds['final_low']}")
        
        # Display students
        output.append("\n" + "=" * 70)
        output.append("AT-RISK STUDENTS LIST")
        output.append("=" * 70)
        
        display_columns = [
            'Student_ID', 'Name', 'Department', 'Risk_Category',
            'Risk_Count', 'Attendance_Percentage', 'Previous_CGPA', 'Current_CGPA'
        ]
        available_columns = [col for col in display_columns if col in at_risk_df.columns]
        
        display_df = at_risk_df[available_columns].head(max_rows)
        
        # Format
        formatted_df = display_df.copy()
        for col in formatted_df.columns:
            if formatted_df[col].dtype in ['float64', 'float32']:
                formatted_df[col] = formatted_df[col].apply(lambda x: f"{x:.2f}" if pd.notna(x) else "N/A")
        
        table = tabulate(formatted_df, headers='keys', tablefmt='grid', showindex=False)
        output.append(table)
        
        if len(at_risk_df) > max_rows:
            output.append(f"\n... showing {max_rows} of {len(at_risk_df)} at-risk students")
        
        output.append("\n" + "=" * 70)
        
        return "\n".join(output)
    
    def display_student_risk_detail(self, student_id: str) -> str:
        """
        Display detailed risk analysis for a specific student
        
        Args:
            student_id: Student ID to analyze
        
        Returns:
            Formatted string with detailed analysis
        """
        at_risk_df = self.identify_at_risk_students()
        student = at_risk_df[at_risk_df['Student_ID'] == student_id]
        
        if student.empty:
            # Check if student exists but is not at risk
            if student_id in self.df['Student_ID'].values:
                return f"Student {student_id} is not identified as at-risk."
            else:
                return f"Student {student_id} not found."
        
        student = student.iloc[0]
        
        output = []
        output.append("=" * 70)
        output.append(f"RISK ANALYSIS FOR STUDENT: {student.get('Name', 'N/A')}")
        output.append("=" * 70)
        
        output.append(f"\nStudent ID: {student.get('Student_ID', 'N/A')}")
        output.append(f"Department: {student.get('Department', 'N/A')}")
        output.append(f"Semester: {student.get('Semester', 'N/A')}")
        output.append(f"\nRisk Category: {student.get('Risk_Category', 'N/A')}")
        output.append(f"Number of Risk Factors: {student.get('Risk_Count', 0)}")
        
        output.append("\n" + "-" * 70)
        output.append("Identified Risk Factors:")
        output.append("-" * 70)
        risk_factors = student.get('Risk_Factors', '').split('; ')
        for factor in risk_factors:
            if factor:
                output.append(f"  • {factor}")
        
        output.append("\n" + "-" * 70)
        output.append("Current Academic Metrics:")
        output.append("-" * 70)
        output.append(f"  Attendance: {student.get('Attendance_Percentage', 0):.2f}%")
        output.append(f"  Previous CGPA: {student.get('Previous_CGPA', 0):.2f}/4.0")
        output.append(f"  Current CGPA: {student.get('Current_CGPA', 0):.2f}/4.0")
        output.append(f"  Assignment Score: {student.get('Assignment_Score', 0):.2f}/100")
        output.append(f"  Quiz Score: {student.get('Quiz_Score', 0):.2f}/100")
        output.append(f"  Midterm Score: {student.get('Midterm_Score', 0):.2f}/100")
        output.append(f"  Final Score: {student.get('Final_Score', 0):.2f}/100")
        
        # Recommendations
        recommendations = self.get_improvement_recommendations(student.get('Risk_Factors', ''))
        output.append("\n" + "-" * 70)
        output.append("Recommended Improvement Areas:")
        output.append("-" * 70)
        for i, rec in enumerate(recommendations, 1):
            output.append(f"  {i}. {rec}")
        
        output.append("\n" + "=" * 70)
        
        return "\n".join(output)


if __name__ == "__main__":
    # Test the risk analyzer
    from data_loader import load_student_data
    
    print("Testing RiskAnalyzer...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        analyzer = RiskAnalyzer(df)
        
        # Identify at-risk students
        at_risk = analyzer.identify_at_risk_students()
        
        print(analyzer.display_at_risk_students(at_risk, max_rows=10))
        
        # Show detailed analysis for one student if any at risk
        if len(at_risk) > 0:
            first_at_risk_id = at_risk.iloc[0]['Student_ID']
            print("\n")
            print(analyzer.display_student_risk_detail(first_at_risk_id))
    else:
        print(f"Cannot test risk analyzer: {message}")
