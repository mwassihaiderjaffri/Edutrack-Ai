"""
System Verification Script for SmartStudentML
Tests all major components to ensure the system is working correctly
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

print("=" * 80)
print("SMARTSTUDENTML SYSTEM VERIFICATION")
print("=" * 80)
print()

# Test 1: Check dependencies
print("Test 1: Checking Dependencies...")
print("-" * 80)
try:
    import pandas
    print(f"✓ pandas {pandas.__version__}")
except ImportError:
    print("✗ pandas not installed")

try:
    import numpy
    print(f"✓ numpy {numpy.__version__}")
except ImportError:
    print("✗ numpy not installed")

try:
    import sklearn
    print(f"✓ scikit-learn {sklearn.__version__}")
except ImportError:
    print("✗ scikit-learn not installed")

try:
    import matplotlib
    print(f"✓ matplotlib {matplotlib.__version__}")
except ImportError:
    print("✗ matplotlib not installed")

try:
    import seaborn
    print(f"✓ seaborn {seaborn.__version__}")
except ImportError:
    print("✗ seaborn not installed")

try:
    import openpyxl
    print(f"✓ openpyxl {openpyxl.__version__}")
except ImportError:
    print("✗ openpyxl not installed")

try:
    import tabulate
    print(f"✓ tabulate {tabulate.__version__}")
except ImportError:
    print("✗ tabulate not installed")

print()

# Test 2: Module imports
print("Test 2: Testing Module Imports...")
print("-" * 80)
modules_to_test = [
    'config',
    'data_loader',
    'data_validator',
    'student_manager',
    'performance_analyzer',
    'ml_engine',
    'risk_analyzer',
    'visualization',
    'report_generator',
    'menu'
]

import_success = True
for module in modules_to_test:
    try:
        __import__(module)
        print(f"✓ {module}")
    except Exception as e:
        print(f"✗ {module}: {str(e)}")
        import_success = False

print()

# Test 3: Data loading
print("Test 3: Testing Data Loading...")
print("-" * 80)
try:
    from data_loader import load_student_data
    success, message, df = load_student_data()
    
    if success and df is not None:
        print(f"✓ Dataset loaded successfully")
        print(f"  Rows: {len(df)}")
        print(f"  Columns: {len(df.columns)}")
    else:
        print(f"✗ Failed to load dataset: {message}")
except Exception as e:
    print(f"✗ Error loading data: {str(e)}")
    df = None

print()

# Test 4: Data validation
if df is not None:
    print("Test 4: Testing Data Validation...")
    print("-" * 80)
    try:
        from data_validator import DataValidator
        validator = DataValidator(df)
        results = validator.validate_all()
        
        print(f"✓ Validation completed")
        print(f"  Valid: {results['valid']}")
        print(f"  Errors: {len(results['errors'])}")
        print(f"  Warnings: {len(results['warnings'])}")
    except Exception as e:
        print(f"✗ Validation error: {str(e)}")
    
    print()
    
    # Test 5: Student Management
    print("Test 5: Testing Student Management...")
    print("-" * 80)
    try:
        from student_manager import StudentManager
        manager = StudentManager(df)
        total = manager.get_total_students()
        departments = manager.get_departments()
        
        print(f"✓ Student manager initialized")
        print(f"  Total students: {total}")
        print(f"  Departments: {len(departments)}")
    except Exception as e:
        print(f"✗ Student manager error: {str(e)}")
    
    print()
    
    # Test 6: Performance Analysis
    print("Test 6: Testing Performance Analysis...")
    print("-" * 80)
    try:
        from performance_analyzer import PerformanceAnalyzer
        analyzer = PerformanceAnalyzer(df)
        stats = analyzer.calculate_overall_statistics()
        
        print(f"✓ Performance analyzer working")
        print(f"  Average CGPA: {stats.get('Current_CGPA_mean', 0):.2f}")
        print(f"  Pass rate: {stats.get('pass_rate', 0):.1f}%")
    except Exception as e:
        print(f"✗ Performance analyzer error: {str(e)}")
    
    print()
    
    # Test 7: ML Engine
    print("Test 7: Testing ML Engine...")
    print("-" * 80)
    try:
        from ml_engine import MLEngine
        engine = MLEngine(df)
        
        success, msg = engine.prepare_data()
        if success:
            print(f"✓ Data preparation: {msg}")
            
            success, msg = engine.train_models()
            if success:
                print(f"✓ Model training: {msg}")
                print(f"  Best model: {engine.best_model_name}")
                best_metrics = engine.evaluation_results[engine.best_model_name]
                print(f"  R² Score: {best_metrics['r2_score']:.3f}")
                print(f"  RMSE: {best_metrics['rmse']:.3f}")
            else:
                print(f"✗ Model training failed: {msg}")
        else:
            print(f"✗ Data preparation failed: {msg}")
    except Exception as e:
        print(f"✗ ML engine error: {str(e)}")
    
    print()
    
    # Test 8: Risk Analysis
    print("Test 8: Testing Risk Analysis...")
    print("-" * 80)
    try:
        from risk_analyzer import RiskAnalyzer
        risk_analyzer = RiskAnalyzer(df)
        at_risk = risk_analyzer.identify_at_risk_students()
        summary = risk_analyzer.get_at_risk_summary(at_risk)
        
        print(f"✓ Risk analysis completed")
        print(f"  At-risk students: {summary['total_at_risk']}")
        print(f"  High risk: {summary['high_risk']}")
        print(f"  Medium risk: {summary['medium_risk']}")
    except Exception as e:
        print(f"✗ Risk analyzer error: {str(e)}")
    
    print()
    
    # Test 9: Visualization
    print("Test 9: Testing Visualization...")
    print("-" * 80)
    try:
        from visualization import Visualizer
        import config
        config.create_directories()
        
        visualizer = Visualizer(df)
        print(f"✓ Visualizer initialized")
        print(f"  Can generate charts (run app to create)")
    except Exception as e:
        print(f"✗ Visualizer error: {str(e)}")
    
    print()
    
    # Test 10: Report Generation
    print("Test 10: Testing Report Generation...")
    print("-" * 80)
    try:
        from report_generator import ReportGenerator
        import config
        config.create_directories()
        
        generator = ReportGenerator(df)
        print(f"✓ Report generator initialized")
        print(f"  Output directory created: {config.REPORTS_DIR}")
    except Exception as e:
        print(f"✗ Report generator error: {str(e)}")

print()
print("=" * 80)
print("VERIFICATION COMPLETE")
print("=" * 80)
print()
print("To run the full application, execute:")
print("  python main.py")
print()
print("To run automated tests, execute:")
print("  pytest -v")
print()
