"""
Build script for creating the Desktop Recorder executable
Run this script to build the .exe file
"""

import os
import sys
import subprocess
import shutil


def main():
    print("=" * 60)
    print("Desktop Recorder - Build Script")
    print("=" * 60)
    print()

    # Check if PyInstaller is installed
    try:
        import PyInstaller
        print("[OK] PyInstaller is installed")
    except ImportError:
        print("[ERROR] PyInstaller is not installed!")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)

    # Check if required modules are installed
    required_modules = ['mss', 'cv2', 'numpy', 'PIL', 'pyaudiowpatch']
    missing = []

    for module in required_modules:
        try:
            __import__(module)
            print(f"[OK] {module} is installed")
        except ImportError:
            missing.append(module)
            print(f"[ERROR] {module} is not installed!")

    if missing:
        print()
        print("Missing modules detected!")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)

    print()
    print("=" * 60)
    print("Building executable...")
    print("=" * 60)
    print()

    # Clean previous builds
    if os.path.exists('build'):
        print("Cleaning build directory...")
        shutil.rmtree('build')

    if os.path.exists('dist'):
        print("Cleaning dist directory...")
        shutil.rmtree('dist')

    # Build command
    cmd = [
        'pyinstaller',
        '--onefile',
        '--windowed',
        '--name=DesktopRecorder',
        '--icon=NONE',
        '--add-data=LICENSE;.' if os.path.exists('LICENSE') else '',
        'recorder.py'
    ]

    # Remove empty strings
    cmd = [c for c in cmd if c]

    print(f"Running: {' '.join(cmd)}")
    print()

    # Run PyInstaller
    result = subprocess.run(cmd)

    if result.returncode == 0:
        print()
        print("=" * 60)
        print("Build successful!")
        print("=" * 60)
        print()
        print(f"Executable location: {os.path.abspath('dist/DesktopRecorder.exe')}")
        print()
        print("You can now run the application from the 'dist' folder")
        print()
    else:
        print()
        print("=" * 60)
        print("Build failed!")
        print("=" * 60)
        sys.exit(1)


if __name__ == "__main__":
    main()
