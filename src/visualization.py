"""
Visualization module for SmartStudentML
Generates charts and graphs for academic analysis
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path
from typing import Optional, Tuple
from datetime import datetime

import config


class Visualizer:
    """Generates visualizations for academic data"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe
        
        # Set style
        try:
            plt.style.use(config.PLOT_STYLE)
        except:
            plt.style.use('default')
        
        sns.set_palette(config.PLOT_COLOR_PALETTE)
        
        # Create output directory
        config.create_directories()
    
    def _save_figure(self, filename: str) -> Tuple[bool, str, Optional[Path]]:
        """
        Save current figure to file
        
        Args:
            filename: Base filename for the chart
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            timestamp = datetime.now().strftime(config.TIMESTAMP_FORMAT)
            filepath = config.VISUALIZATIONS_DIR / f"{filename}_{timestamp}.png"
            
            plt.tight_layout()
            plt.savefig(filepath, dpi=config.FIGURE_DPI, bbox_inches='tight')
            plt.close()
            
            return True, f"Chart saved to {filepath}", filepath
        
        except Exception as e:
            plt.close()
            return False, f"Error saving chart: {str(e)}", None
    
    def plot_department_cgpa(self) -> Tuple[bool, str, Optional[Path]]:
        """
        Plot average CGPA by department
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            if 'Department' not in self.df.columns or 'Current_CGPA' not in self.df.columns:
                return False, "Required columns not found", None
            
            dept_cgpa = self.df.groupby('Department')['Current_CGPA'].mean().sort_values(ascending=False)
            
            fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
            dept_cgpa.plot(kind='bar', ax=ax, color=sns.color_palette(config.PLOT_COLOR_PALETTE, len(dept_cgpa)))
            
            ax.set_title('Average CGPA by Department', fontsize=16, fontweight='bold')
            ax.set_xlabel('Department', fontsize=12)
            ax.set_ylabel('Average CGPA', fontsize=12)
            ax.set_ylim(0, 4.0)
            ax.grid(axis='y', alpha=0.3)
            
            # Add value labels on bars
            for container in ax.containers:
                ax.bar_label(container, fmt='%.2f', padding=3)
            
            plt.xticks(rotation=45, ha='right')
            
            return self._save_figure('department_cgpa')
        
        except Exception as e:
            plt.close()
            return False, f"Error creating department CGPA chart: {str(e)}", None
    
    def plot_attendance_vs_cgpa(self) -> Tuple[bool, str, Optional[Path]]:
        """
        Plot attendance percentage vs CGPA (scatter plot)
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            if 'Attendance_Percentage' not in self.df.columns or 'Current_CGPA' not in self.df.columns:
                return False, "Required columns not found", None
            
            fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
            
            # Scatter plot
            scatter = ax.scatter(
                self.df['Attendance_Percentage'],
                self.df['Current_CGPA'],
                alpha=0.6,
                s=50,
                c=self.df['Current_CGPA'],
                cmap='viridis'
            )
            
            # Add trend line
            z = np.polyfit(self.df['Attendance_Percentage'], self.df['Current_CGPA'], 1)
            p = np.poly1d(z)
            ax.plot(self.df['Attendance_Percentage'], p(self.df['Attendance_Percentage']), 
                   "r--", alpha=0.8, linewidth=2, label=f'Trend Line')
            
            ax.set_title('Attendance vs CGPA Relationship', fontsize=16, fontweight='bold')
            ax.set_xlabel('Attendance Percentage (%)', fontsize=12)
            ax.set_ylabel('Current CGPA', fontsize=12)
            ax.set_xlim(0, 100)
            ax.set_ylim(0, 4.0)
            ax.grid(True, alpha=0.3)
            ax.legend()
            
            # Add colorbar
            cbar = plt.colorbar(scatter, ax=ax)
            cbar.set_label('CGPA', fontsize=10)
            
            # Add correlation coefficient
            corr = self.df['Attendance_Percentage'].corr(self.df['Current_CGPA'])
            ax.text(0.05, 0.95, f'Correlation: {corr:.3f}', 
                   transform=ax.transAxes, fontsize=12,
                   verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
            
            return self._save_figure('attendance_vs_cgpa')
        
        except Exception as e:
            plt.close()
            return False, f"Error creating attendance vs CGPA chart: {str(e)}", None
    
    def plot_cgpa_distribution(self) -> Tuple[bool, str, Optional[Path]]:
        """
        Plot CGPA distribution histogram
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            if 'Current_CGPA' not in self.df.columns:
                return False, "Current_CGPA column not found", None
            
            fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
            
            # Histogram
            n, bins, patches = ax.hist(
                self.df['Current_CGPA'],
                bins=20,
                edgecolor='black',
                alpha=0.7,
                color='skyblue'
            )
            
            # Add mean line
            mean_cgpa = self.df['Current_CGPA'].mean()
            ax.axvline(mean_cgpa, color='red', linestyle='dashed', linewidth=2, 
                      label=f'Mean: {mean_cgpa:.2f}')
            
            # Add median line
            median_cgpa = self.df['Current_CGPA'].median()
            ax.axvline(median_cgpa, color='green', linestyle='dashed', linewidth=2,
                      label=f'Median: {median_cgpa:.2f}')
            
            ax.set_title('Student CGPA Distribution', fontsize=16, fontweight='bold')
            ax.set_xlabel('CGPA', fontsize=12)
            ax.set_ylabel('Number of Students', fontsize=12)
            ax.set_xlim(0, 4.0)
            ax.grid(axis='y', alpha=0.3)
            ax.legend()
            
            return self._save_figure('cgpa_distribution')
        
        except Exception as e:
            plt.close()
            return False, f"Error creating CGPA distribution chart: {str(e)}", None
    
    def plot_score_comparison(self) -> Tuple[bool, str, Optional[Path]]:
        """
        Plot comparison of different academic scores (box plot)
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            score_columns = ['Assignment_Score', 'Quiz_Score', 'Assessment_Score', 
                           'Midterm_Score', 'Final_Score']
            
            available_scores = [col for col in score_columns if col in self.df.columns]
            
            if len(available_scores) == 0:
                return False, "No score columns found", None
            
            fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
            
            # Prepare data for box plot
            data_to_plot = [self.df[col].dropna() for col in available_scores]
            labels = [col.replace('_', ' ') for col in available_scores]
            
            # Box plot
            bp = ax.boxplot(data_to_plot, labels=labels, patch_artist=True, 
                           showmeans=True, meanline=True)
            
            # Color boxes
            colors = sns.color_palette(config.PLOT_COLOR_PALETTE, len(available_scores))
            for patch, color in zip(bp['boxes'], colors):
                patch.set_facecolor(color)
                patch.set_alpha(0.7)
            
            ax.set_title('Academic Scores Comparison', fontsize=16, fontweight='bold')
            ax.set_ylabel('Score (out of 100)', fontsize=12)
            ax.set_ylim(0, 100)
            ax.grid(axis='y', alpha=0.3)
            
            plt.xticks(rotation=45, ha='right')
            
            return self._save_figure('score_comparison')
        
        except Exception as e:
            plt.close()
            return False, f"Error creating score comparison chart: {str(e)}", None
    
    def plot_performance_by_semester(self) -> Tuple[bool, str, Optional[Path]]:
        """
        Plot average CGPA by semester
        
        Returns:
            Tuple of (success: bool, message: str, filepath: Optional[Path])
        """
        try:
            if 'Semester' not in self.df.columns or 'Current_CGPA' not in self.df.columns:
                return False, "Required columns not found", None
            
            semester_cgpa = self.df.groupby('Semester')['Current_CGPA'].mean().sort_index()
            
            fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
            
            ax.plot(semester_cgpa.index, semester_cgpa.values, marker='o', 
                   linewidth=2, markersize=8, color='blue')
            
            ax.set_title('Average CGPA by Semester', fontsize=16, fontweight='bold')
            ax.set_xlabel('Semester', fontsize=12)
            ax.set_ylabel('Average CGPA', fontsize=12)
            ax.set_ylim(0, 4.0)
            ax.grid(True, alpha=0.3)
            
            # Add value labels
            for x, y in zip(semester_cgpa.index, semester_cgpa.values):
                ax.annotate(f'{y:.2f}', (x, y), textcoords="offset points", 
                          xytext=(0,10), ha='center', fontsize=9)
            
            return self._save_figure('performance_by_semester')
        
        except Exception as e:
            plt.close()
            return False, f"Error creating semester performance chart: {str(e)}", None
    
    def generate_all_visualizations(self) -> dict:
        """
        Generate all available visualizations
        
        Returns:
            Dictionary with results for each visualization
        """
        results = {}
        
        print("Generating visualizations...")
        print("-" * 70)
        
        # Department CGPA
        success, msg, path = self.plot_department_cgpa()
        results['department_cgpa'] = {'success': success, 'message': msg, 'path': path}
        print(f"Department CGPA: {msg}")
        
        # Attendance vs CGPA
        success, msg, path = self.plot_attendance_vs_cgpa()
        results['attendance_vs_cgpa'] = {'success': success, 'message': msg, 'path': path}
        print(f"Attendance vs CGPA: {msg}")
        
        # CGPA Distribution
        success, msg, path = self.plot_cgpa_distribution()
        results['cgpa_distribution'] = {'success': success, 'message': msg, 'path': path}
        print(f"CGPA Distribution: {msg}")
        
        # Score Comparison
        success, msg, path = self.plot_score_comparison()
        results['score_comparison'] = {'success': success, 'message': msg, 'path': path}
        print(f"Score Comparison: {msg}")
        
        # Performance by Semester
        success, msg, path = self.plot_performance_by_semester()
        results['performance_by_semester'] = {'success': success, 'message': msg, 'path': path}
        print(f"Performance by Semester: {msg}")
        
        print("-" * 70)
        
        success_count = sum(1 for r in results.values() if r['success'])
        print(f"\nGenerated {success_count} out of {len(results)} visualizations successfully")
        
        return results


if __name__ == "__main__":
    # Test the visualizer
    from data_loader import load_student_data
    
    print("Testing Visualizer...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        visualizer = Visualizer(df)
        results = visualizer.generate_all_visualizations()
        
        print("\n" + "=" * 70)
        print("Visualization Test Complete")
        print("=" * 70)
    else:
        print(f"Cannot test visualizer: {message}")
