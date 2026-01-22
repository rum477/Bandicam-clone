"""
Main entry point for the Bandicam Clone application
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.gui import RecorderGUI


def main():
    """Main function to run the application"""
    print("=" * 50)
    print("Bandicam Clone - Desktop Screen Recorder")
    print("=" * 50)
    print("Starting application...")

    try:
        # Create and run GUI
        app = RecorderGUI()
        app.run()
        app.cleanup()

    except KeyboardInterrupt:
        print("\nApplication terminated by user")
        sys.exit(0)

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
