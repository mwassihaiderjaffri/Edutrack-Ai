"""
Menu interface module for SmartStudentML
Provides terminal-based user interface
"""
import sys
from typing import Optional
import pandas as pd

from data_loader import DataLoader
from data_validator import DataValidator
from student_manager import StudentManager
from performance_analyzer import PerformanceAnalyzer
from ml_engine import MLEngine
from risk_analyzer import RiskAnalyzer
from visualization import Visualizer
from report_generator import ReportGenerator
import config


class Menu:
    """Terminal menu interface for SmartStudentML"""
    
    def __init__(self):
        self.data_loader = None
        self.df = None
        self.student_manager = None
        self.performance_analyzer = None
        self.ml_engine = None
        self.risk_analyzer = None
        self.visualizer = None
        self.report_generator = None
        self.ml_trained = False
    
    def initialize_system(self) -> bool:
        """Initialize the system by loading and validating data"""
        print("\n" + "=" * 70)
        print("INITIALIZING SMARTSTUDENTML SYSTEM")
        print("=" * 70)
        
        # Load data
        print("\nLoading dataset...")
        self.data_loader = DataLoader()
        success, message, df = self.data_loader.load_dataset()
        
        if not success:
            print(f"ERROR: {message}")
            return False
        
        print(f"✓ {message}")
        
        # Validate data
        print("\nValidating dataset...")
        validator = DataValidator(df)
        results = validator.validate_all()
        
        if results['errors']:
            print(f"\n⚠ Found {len(results['errors'])} error(s):")
            for error in results['errors'][:5]:  # Show first 5 errors
                print(f"  - {error}")
            
            if not results['valid']:
                print("\nDataset validation failed. Please fix errors and try again.")
                return False
        
        if results['warnings']:
            print(f"\n⚠ Found {len(results['warnings'])} warning(s):")
            for warning in results['warnings'][:3]:  # Show first 3 warnings
                print(f"  - {warning}")
        
        # Use cleaned dataframe
        self.df = validator.get_cleaned_dataframe()
        print(f"\n✓ Dataset validated: {len(self.df)} valid records")
        
        # Initialize modules
        print("\nInitializing modules...")
        self.student_manager = StudentManager(self.df)
        self.performance_analyzer = PerformanceAnalyzer(self.df)
        self.ml_engine = MLEngine(self.df)
        self.risk_analyzer = RiskAnalyzer(self.df)
        self.visualizer = Visualizer(self.df)
        self.report_generator = ReportGenerator(self.df)
        print("✓ All modules initialized")
        
        print("\n" + "=" * 70)
        print("SYSTEM READY")
        print("=" * 70)
        
        return True
    
    def display_main_menu(self):
        """Display the main menu"""
        print("\n" + "=" * 70)
        print("SMARTSTUDENTML - MAIN MENU")
        print("=" * 70)
        print("\n1.  View All Students")
        print("2.  Search Student")
        print("3.  Student Performance Analysis")
        print("4.  Predict Student CGPA")
        print("5.  Identify At-Risk Students")
        print("6.  Department-Wise Analysis")
        print("7.  Overall Academic Statistics")
        print("8.  Data Visualization")
        print("9.  Generate and Export Reports")
        print("10. Exit")
        print("\n" + "=" * 70)
    
    def get_menu_choice(self) -> Optional[int]:
        """Get and validate menu choice from user"""
        try:
            choice = input("\nEnter your choice (1-10): ").strip()
            choice_int = int(choice)
            if 1 <= choice_int <= 10:
                return choice_int
            else:
                print("⚠ Please enter a number between 1 and 10")
                return None
        except ValueError:
            print("⚠ Invalid input. Please enter a number.")
            return None
        except KeyboardInterrupt:
            print("\n\nExiting...")
            return 10
    
    def pause(self):
        """Pause and wait for user input"""
        input("\nPress Enter to continue...")
    
    # Menu option handlers
    
    def view_all_students(self):
        """Option 1: View all students"""
        print("\n" + "=" * 70)
        print("VIEW ALL STUDENTS")
        print("=" * 70)
        
        try:
            limit = input("\nEnter number of students to display (press Enter for 50): ").strip()
            limit = int(limit) if limit else 50
        except ValueError:
            limit = 50
        
        students = self.student_manager.get_all_students(limit)
        print(f"\nDisplaying {min(limit, len(students))} out of {len(self.df)} students:\n")
        print(self.student_manager.display_students_table(students, max_rows=limit))
        
        self.pause()
    
    def search_student(self):
        """Option 2: Search student"""
        print("\n" + "=" * 70)
        print("SEARCH STUDENT")
        print("=" * 70)
        
        student_id = input("\nEnter Student ID: ").strip()
        
        if not student_id:
            print("⚠ Student ID cannot be empty")
            self.pause()
            return
        
        profile = self.student_manager.get_student_profile(student_id)
        
        if profile:
            print(self.student_manager.display_student_profile(profile))
        else:
            print(f"\n⚠ Student with ID '{student_id}' not found")
        
        self.pause()
    
    def student_performance_analysis(self):
        """Option 3: Student performance analysis"""
        print("\n" + "=" * 70)
        print("STUDENT PERFORMANCE ANALYSIS")
        print("=" * 70)
        
        stats = self.performance_analyzer.calculate_overall_statistics()
        print(self.performance_analyzer.display_overall_statistics(stats))
        
        # Attendance impact
        print("\n" + "=" * 70)
        print("ATTENDANCE IMPACT ANALYSIS")
        print("=" * 70)
        attendance_analysis = self.performance_analyzer.analyze_attendance_impact()
        print(f"\nCorrelation between Attendance and CGPA: {attendance_analysis.get('correlation', 0):.3f}")
        print(f"\nHigh Attendance (≥80%): {attendance_analysis.get('high_attendance_count', 0)} students")
        print(f"  Average CGPA: {attendance_analysis.get('high_attendance_avg_cgpa', 0):.2f}")
        print(f"\nMedium Attendance (60-80%): {attendance_analysis.get('medium_attendance_count', 0)} students")
        print(f"  Average CGPA: {attendance_analysis.get('medium_attendance_avg_cgpa', 0):.2f}")
        print(f"\nLow Attendance (<60%): {attendance_analysis.get('low_attendance_count', 0)} students")
        print(f"  Average CGPA: {attendance_analysis.get('low_attendance_avg_cgpa', 0):.2f}")
        
        self.pause()
    
    def predict_cgpa(self):
        """Option 4: Predict student CGPA"""
        print("\n" + "=" * 70)
        print("PREDICT STUDENT CGPA")
        print("=" * 70)
        
        # Train model if not already trained
        if not self.ml_trained:
            print("\nTraining machine learning models (this may take a moment)...")
            success, msg = self.ml_engine.prepare_data()
            if not success:
                print(f"ERROR: {msg}")
                self.pause()
                return
            
            success, msg = self.ml_engine.train_models()
            if not success:
                print(f"ERROR: {msg}")
                self.pause()
                return
            
            self.ml_trained = True
            print(f"✓ {msg}\n")
        
        print("\nEnter student academic information:")
        print("-" * 70)
        
        try:
            student_data = {}
            
            # Get inputs
            student_data['Attendance_Percentage'] = float(input("Attendance Percentage (0-100): "))
            student_data['Study_Hours_Per_Day'] = float(input("Study Hours Per Day (0-10): "))
            student_data['Previous_CGPA'] = float(input("Previous CGPA (0-4): "))
            student_data['Assignment_Score'] = float(input("Assignment Score (0-100): "))
            student_data['Quiz_Score'] = float(input("Quiz Score (0-100): "))
            student_data['Assessment_Score'] = float(input("Assessment Score (0-100): "))
            student_data['Midterm_Score'] = float(input("Midterm Score (0-100): "))
            student_data['Final_Score'] = float(input("Final Score (0-100): "))
            student_data['Department'] = input("Department (e.g., CS, EE, ME): ").strip()
            student_data['Semester'] = int(input("Semester (1-8): "))
            
            # Validate inputs
            if not (0 <= student_data['Attendance_Percentage'] <= 100):
                print("⚠ Invalid attendance percentage")
                self.pause()
                return
            
            if not (0 <= student_data['Previous_CGPA'] <= 4):
                print("⚠ Invalid CGPA")
                self.pause()
                return
            
            # Predict
            success, msg, prediction = self.ml_engine.predict_cgpa(student_data)
            
            if success:
                print("\n" + "=" * 70)
                print("PREDICTION RESULT")
                print("=" * 70)
                print(f"\nPredicted CGPA: {prediction:.2f} / 4.0")
                
                # Interpretation
                if prediction >= 3.5:
                    interpretation = "Excellent performance expected"
                elif prediction >= 3.0:
                    interpretation = "Good performance expected"
                elif prediction >= 2.5:
                    interpretation = "Satisfactory performance expected"
                elif prediction >= 2.0:
                    interpretation = "Below average performance - needs improvement"
                else:
                    interpretation = "Poor performance expected - intervention recommended"
                
                print(f"Interpretation: {interpretation}")
                print(f"\nModel Used: {self.ml_engine.best_model_name}")
                print(f"Model Accuracy (R² Score): {self.ml_engine.evaluation_results[self.ml_engine.best_model_name]['r2_score']:.3f}")
                print("\n⚠ Note: This is an experimental prediction based on synthetic training data")
                print("=" * 70)
            else:
                print(f"ERROR: {msg}")
        
        except ValueError:
            print("⚠ Invalid input. Please enter numeric values in the correct format.")
        except KeyboardInterrupt:
            print("\n\nPrediction cancelled")
        
        self.pause()
    
    def identify_at_risk_students(self):
        """Option 5: Identify at-risk students"""
        print("\n" + "=" * 70)
        print("IDENTIFY AT-RISK STUDENTS")
        print("=" * 70)
        
        at_risk = self.risk_analyzer.identify_at_risk_students()
        print(self.risk_analyzer.display_at_risk_students(at_risk, max_rows=30))
        
        # Option to view detailed analysis
        if len(at_risk) > 0:
            view_detail = input("\nView detailed analysis for a student? (y/n): ").strip().lower()
            if view_detail == 'y':
                student_id = input("Enter Student ID: ").strip()
                print("\n")
                print(self.risk_analyzer.display_student_risk_detail(student_id))
        
        self.pause()
    
    def department_analysis(self):
        """Option 6: Department-wise analysis"""
        print("\n" + "=" * 70)
        print("DEPARTMENT-WISE ANALYSIS")
        print("=" * 70)
        
        dept_stats = self.performance_analyzer.get_department_statistics()
        print(self.performance_analyzer.display_department_statistics(dept_stats))
        
        self.pause()
    
    def overall_statistics(self):
        """Option 7: Overall academic statistics"""
        self.student_performance_analysis()
    
    def data_visualization(self):
        """Option 8: Data visualization"""
        print("\n" + "=" * 70)
        print("DATA VISUALIZATION")
        print("=" * 70)
        
        print("\nGenerating visualizations...")
        results = self.visualizer.generate_all_visualizations()
        
        success_count = sum(1 for r in results.values() if r['success'])
        print(f"\n✓ Successfully generated {success_count} visualization(s)")
        print(f"✓ Charts saved in: {config.VISUALIZATIONS_DIR}")
        
        self.pause()
    
    def generate_reports(self):
        """Option 9: Generate and export reports"""
        print("\n" + "=" * 70)
        print("GENERATE AND EXPORT REPORTS")
        print("=" * 70)
        
        print("\n1. Overall Academic Report")
        print("2. At-Risk Students Report")
        print("3. Department-Wise Report")
        print("4. All Students List")
        print("5. ML Model Evaluation Report")
        print("6. Generate All Reports")
        print("7. Back to Main Menu")
        
        try:
            choice = int(input("\nEnter your choice (1-7): ").strip())
            
            if choice == 1:
                stats = self.performance_analyzer.calculate_overall_statistics()
                success, msg, path = self.report_generator.export_overall_report(stats)
                print(f"\n{msg}")
            
            elif choice == 2:
                at_risk = self.risk_analyzer.identify_at_risk_students()
                success, msg, path = self.report_generator.export_at_risk_report(at_risk)
                print(f"\n{msg}")
            
            elif choice == 3:
                dept_stats = self.performance_analyzer.get_department_statistics()
                success, msg, path = self.report_generator.export_department_report(dept_stats)
                print(f"\n{msg}")
            
            elif choice == 4:
                success, msg, path = self.report_generator.export_student_list(self.df)
                print(f"\n{msg}")
            
            elif choice == 5:
                if not self.ml_trained:
                    print("\nTraining ML models first...")
                    self.ml_engine.prepare_data()
                    self.ml_engine.train_models()
                    self.ml_trained = True
                
                report_text = self.ml_engine.get_evaluation_report()
                success, msg, path = self.report_generator.export_ml_evaluation_report(report_text)
                print(f"\n{msg}")
            
            elif choice == 6:
                print("\nGenerating all reports...")
                # Overall
                stats = self.performance_analyzer.calculate_overall_statistics()
                self.report_generator.export_overall_report(stats)
                # At-risk
                at_risk = self.risk_analyzer.identify_at_risk_students()
                self.report_generator.export_at_risk_report(at_risk)
                # Department
                dept_stats = self.performance_analyzer.get_department_statistics()
                self.report_generator.export_department_report(dept_stats)
                # Students
                self.report_generator.export_student_list(self.df)
                # ML
                if not self.ml_trained:
                    self.ml_engine.prepare_data()
                    self.ml_engine.train_models()
                    self.ml_trained = True
                report_text = self.ml_engine.get_evaluation_report()
                self.report_generator.export_ml_evaluation_report(report_text)
                
                print(f"\n✓ All reports generated successfully")
                print(f"✓ Reports saved in: {config.REPORTS_DIR}")
            
            elif choice == 7:
                return
            
            else:
                print("⚠ Invalid choice")
        
        except ValueError:
            print("⚠ Invalid input")
        except Exception as e:
            print(f"⚠ Error: {str(e)}")
        
        self.pause()
    
    def run(self):
        """Main application loop"""
        # Banner
        print("\n" + "=" * 70)
        print(" " * 10 + "SMARTSTUDENTML")
        print(" " * 5 + "Student Academic Performance Analysis & Prediction System")
        print("=" * 70)
        
        # Initialize
        if not self.initialize_system():
            print("\nSystem initialization failed. Exiting...")
            return
        
        # Main loop
        while True:
            self.display_main_menu()
            choice = self.get_menu_choice()
            
            if choice is None:
                continue
            
            if choice == 1:
                self.view_all_students()
            elif choice == 2:
                self.search_student()
            elif choice == 3:
                self.student_performance_analysis()
            elif choice == 4:
                self.predict_cgpa()
            elif choice == 5:
                self.identify_at_risk_students()
            elif choice == 6:
                self.department_analysis()
            elif choice == 7:
                self.overall_statistics()
            elif choice == 8:
                self.data_visualization()
            elif choice == 9:
                self.generate_reports()
            elif choice == 10:
                print("\n" + "=" * 70)
                print("Thank you for using SmartStudentML!")
                print("=" * 70 + "\n")
                break


if __name__ == "__main__":
    menu = Menu()
    menu.run()
