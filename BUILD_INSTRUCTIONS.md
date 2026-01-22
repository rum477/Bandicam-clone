# Building Desktop Recorder Executable

This guide will help you build the DesktopRecorder.exe file from source.

## Prerequisites

1. **Windows 10 or later**
2. **Python 3.8 or higher** - Download from https://python.org
3. **Git** (optional) - For cloning the repository

## Step-by-Step Build Instructions

### Step 1: Get the Code

**Option A: Clone with Git**
```bash
git clone https://github.com/yourusername/Bandicam-clone.git
cd Bandicam-clone
```

**Option B: Download ZIP**
- Download the repository as ZIP
- Extract to a folder
- Open Command Prompt in that folder

### Step 2: Install Python Dependencies

Open Command Prompt or PowerShell in the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- mss (screen capture)
- opencv-python (video encoding)
- pyaudiowpatch (Windows audio capture)
- numpy (array operations)
- Pillow (image processing)
- pyinstaller (for building exe)

**Installation should take 2-5 minutes depending on your internet speed.**

### Step 3: Build the Executable

#### Method 1: Using the Build Script (Recommended)

Simply run:

```bash
python build_exe.py
```

The script will:
- Check all dependencies are installed
- Clean previous builds
- Run PyInstaller
- Show the location of the final .exe

#### Method 2: Using PyInstaller Directly

```bash
pyinstaller DesktopRecorder.spec
```

Or for a one-file build:

```bash
pyinstaller --onefile --windowed --name=DesktopRecorder recorder.py
```

### Step 4: Find Your Executable

After successful build:

```
Bandicam-clone/
└── dist/
    └── DesktopRecorder.exe  <-- This is your executable!
```

The .exe file is standalone and can be:
- Copied to any Windows PC
- Shared with others
- Run without Python installed

## Build Output Folders

- **dist/**: Contains the final executable
- **build/**: Temporary build files (can be deleted)
- **__pycache__/**: Python cache (can be deleted)

## Troubleshooting Build Issues

### "pip is not recognized"

Python is not in your PATH. Either:
- Reinstall Python and check "Add to PATH"
- Or use: `python -m pip install -r requirements.txt`

### "No module named 'PyInstaller'"

PyInstaller didn't install. Try:
```bash
pip install --upgrade pip
pip install pyinstaller
```

### Build fails with "Permission Denied"

- Close any running instances of the app
- Run Command Prompt as Administrator
- Delete `build` and `dist` folders manually

### Antivirus Blocking

Some antivirus software may flag PyInstaller executables:
- This is a false positive
- Add the `dist` folder to your antivirus exceptions
- Or disable antivirus temporarily during build

### Import Errors in Built EXE

If the .exe runs but has import errors:
- Use the .spec file: `pyinstaller DesktopRecorder.spec`
- Check that all hiddenimports are listed in the .spec file

## Optimizing the Build

### Reduce File Size

Add to PyInstaller command:
```bash
pyinstaller --onefile --windowed --strip --exclude-module pytest recorder.py
```

### Include an Icon

1. Create or download an .ico file
2. Update build command:
```bash
pyinstaller --onefile --windowed --icon=icon.ico --name=DesktopRecorder recorder.py
```

### Debug Version

To see console output (for debugging):
```bash
pyinstaller --onefile --name=DesktopRecorder recorder.py
```

(Remove `--windowed` flag)

## Testing the Executable

After building:

1. Navigate to `dist` folder
2. Double-click `DesktopRecorder.exe`
3. The GUI should appear
4. Try recording a short test video
5. Verify the video file is created and playable

## Distribution

To share the application:

1. **Single File Method**:
   - Just share `DesktopRecorder.exe` from the dist folder
   - Recipients can run it directly (no installation needed)

2. **With FFmpeg (for best audio support)**:
   - Include ffmpeg.exe in the same folder
   - Or provide installation instructions for FFmpeg

3. **Create an Installer** (Optional):
   - Use tools like Inno Setup or NSIS
   - Package the .exe with an installer wizard

## Build Environment

Recommended setup:
- **OS**: Windows 10/11 (64-bit)
- **Python**: 3.9 or 3.10 (best compatibility)
- **RAM**: 4GB minimum
- **Disk Space**: 500MB free for build process

## Notes

- Build time: 1-3 minutes on most systems
- Final .exe size: ~80-150MB (includes all dependencies)
- The .exe is portable (no installation required)
- First run may be slower while Windows checks the file

## Getting Help

If you encounter issues:
1. Check the error message carefully
2. Ensure all dependencies installed correctly
3. Try cleaning build folders and rebuilding
4. Check the GitHub Issues page

## Next Steps

After successful build:
- Test thoroughly on your system
- Test on other Windows PCs if possible
- Consider code signing for distribution
- Create an installer for easier deployment

Happy building!
