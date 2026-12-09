"""Quick installer - run this with venv Python"""
import subprocess
import sys

print("Installing SmartStudentML dependencies...")
print("=" * 60)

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

for i, package in enumerate(packages, 1):
    print(f"\n[{i}/{len(packages)}] Installing {package}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package, "-q"])
        print(f"    ✓ {package} installed")
    except:
        print(f"    ✗ {package} failed")

print("\n" + "=" * 60)
print("Installation complete! Testing imports...")
print("=" * 60)

# Test imports
test_packages = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'scikit-learn': 'sklearn',
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    'openpyxl': 'openpyxl',
    'tabulate': 'tabulate',
    'pytest': 'pytest'
}

success = 0
failed = 0
for name, import_name in test_packages.items():
    try:
        __import__(import_name)
        print(f"✓ {name}")
        success += 1
    except:
        print(f"✗ {name}")
        failed += 1

print("=" * 60)
print(f"Summary: {success} successful, {failed} failed")
print("=" * 60)

if failed == 0:
    print("\n🎉 All packages installed successfully!")
    print("\nNext step: Run the application")
    print("    python main.py")
else:
    print(f"\n⚠ {failed} packages failed to install")
    print("Please check the errors above")
