"""
SmartStudentML - Main Entry Point
Student Academic Performance Analysis and Prediction System
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from menu import Menu


def main():
    """Main application entry point"""
    try:
        menu = Menu()
        menu.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        print("Please contact support or check the logs.")
        sys.exit(1)


if __name__ == "__main__":
    main()
