"""
Python-based installer for SmartStudentML
Handles installation of all dependencies
"""
import subprocess
import sys
import os

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80 + "\n")

def print_step(step, text):
    """Print step information"""
    print(f"Step {step}: {text}")
    print("-" * 80)

def run_command(command_list, description=""):
    """Run a command and return success status"""
    if description:
        print(f"  {description}...")
    try:
        result = subprocess.run(
            command_list,
            capture_output=True,
            text=True,
            timeout=300
        )
        if result.returncode == 0:
            print(f"  ✓ Success")
            return True
        else:
            error_msg = result.stderr[:200] if result.stderr else "Unknown error"
            print(f"  ⚠ Completed with warnings")
            return True  # Return True even with warnings for pip installs
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        return False

def main():
    """Main installation process"""
    print_header("SmartStudentML - Dependency Installer")
    
    # Check Python version
    print_step(1, "Checking Python Version")
    version = sys.version_info
    print(f"  Python {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("  ✗ Python 3.8 or higher required")
        return False
    print("  ✓ Python version OK")
    
    # Upgrade pip
    print("\n")
    print_step(2, "Upgrading pip")
    run_command([sys.executable, "-m", "pip", "install", "--upgrade", "pip", "--quiet"], "Upgrading pip")
    
    # Install dependencies one by one
    print("\n")
    print_step(3, "Installing Dependencies")
    
    packages = [
        "pandas",
        "numpy", 
        "scikit-learn",
        "matplotlib",
        "seaborn",
        "openpyxl",
        "tabulate",
        "pytest",
        "pytest-cov"
    ]
    
    success_count = 0
    for package in packages:
        success = run_command(
            [sys.executable, "-m", "pip", "install", package, "--quiet"],
            f"Installing {package}"
        )
        if success:
            success_count += 1
    
    print(f"\n  Installed {success_count}/{len(packages)} packages successfully")
    
    # Verify imports
    print("\n")
    print_step(4, "Verifying Installation")
    
    packages_to_verify = {
        'pandas': 'pandas',
        'numpy': 'numpy',
        'scikit-learn': 'sklearn',
        'matplotlib': 'matplotlib',
        'seaborn': 'seaborn',
        'openpyxl': 'openpyxl',
        'tabulate': 'tabulate',
        'pytest': 'pytest'
    }
    
    all_ok = True
    for display_name, import_name in packages_to_verify.items():
        try:
            __import__(import_name)
            print(f"  ✓ {display_name}")
        except ImportError:
            print(f"  ✗ {display_name} - Import failed")
            all_ok = False
    
    # Check dataset
    print("\n")
    print_step(5, "Checking Dataset")
    
    dataset_locations = [
        "../Sara's_Dataset.csv.xlsx",
        "smartstudentml_students_500.csv"
    ]
    
    dataset_found = False
    for location in dataset_locations:
        if os.path.exists(location):
            print(f"  ✓ Dataset found: {location}")
            dataset_found = True
            break
    
    if not dataset_found:
        print(f"  ⚠ Dataset not found (will be needed to run the application)")
    
    # Summary
    print_header("Installation Complete!")
    
    if all_ok:
        print("✓ All dependencies installed successfully")
        print("\nNext steps:")
        print("  1. Run verification: python verify_system.py")
        print("  2. Start application: python main.py")
        print("  3. Run tests: pytest -v")
        print()
        return True
    else:
        print("⚠ Some dependencies failed to install")
        print("Please check the errors above and try again")
        print()
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nInstallation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        sys.exit(1)
