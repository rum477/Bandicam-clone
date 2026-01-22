# Installation Guide - Desktop Recorder

This guide is for **end users** who want to install and use the Desktop Recorder application.

## For Regular Users (No Programming Required)

### Option 1: Download Pre-built Executable (Easiest)

1. **Download the executable**
   - Go to the [Releases page](https://github.com/yourusername/Bandicam-clone/releases)
   - Download the latest `DesktopRecorder.exe`
   - Save it to your computer (e.g., Desktop or Downloads folder)

2. **Run the application**
   - Double-click `DesktopRecorder.exe`
   - If Windows shows a security warning:
     - Click "More info"
     - Click "Run anyway"
   - The application window will open

3. **Start using**
   - Click "Start Recording" to begin
   - Click "Stop Recording" when done
   - Find your recordings in the Videos folder

**That's it! No installation needed.**

### Option 2: Build from Source (For Developers)

See [BUILD_INSTRUCTIONS.md](BUILD_INSTRUCTIONS.md) for detailed steps.

## First-Time Setup

### Optional: Install FFmpeg (Recommended)

FFmpeg helps merge audio and video properly. Without it, the app still works but may have audio issues.

**Easy Installation**:

1. **Download FFmpeg**
   - Visit: https://ffmpeg.org/download.html
   - Click "Windows" builds
   - Download "ffmpeg-release-full.7z" or .zip

2. **Extract FFmpeg**
   - Extract to: `C:\ffmpeg\`
   - You should have: `C:\ffmpeg\bin\ffmpeg.exe`

3. **Add to Windows PATH**
   - Press `Windows + X` → System
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "System Variables", find "Path"
   - Click "Edit" → "New"
   - Add: `C:\ffmpeg\bin`
   - Click OK on all windows

4. **Verify installation**
   - Open Command Prompt
   - Type: `ffmpeg -version`
   - Should show FFmpeg information

**Alternative**: Use Chocolatey (if installed)
```
choco install ffmpeg
```

Or use Scoop:
```
scoop install ffmpeg
```

## System Requirements

### Minimum Requirements

- **Operating System**: Windows 10 or later (64-bit)
- **RAM**: 4 GB
- **Processor**: Intel Core i3 or equivalent
- **Disk Space**:
  - 200 MB for application
  - Additional space for recordings (varies)
- **Screen**: Any resolution

### Recommended Requirements

- **Operating System**: Windows 10/11 (64-bit, latest updates)
- **RAM**: 8 GB or more
- **Processor**: Intel Core i5 or equivalent
- **Disk Space**:
  - 200 MB for application
  - 50 GB+ for recordings (SSD recommended)
- **Screen**: 1920x1080 or higher

### For Smooth 60 FPS Recording

- **RAM**: 16 GB
- **Processor**: Intel Core i7 or AMD Ryzen 7
- **Disk**: SSD (solid state drive)
- **Graphics**: Dedicated GPU (optional but helpful)

## Windows Permissions

The application needs permission to:
- **Screen capture**: Read screen contents
- **Audio recording**: Access Windows audio subsystem (WASAPI)
- **File system**: Write recordings to disk

**No special permissions required** - works with standard user account.

**Optional**: Run as Administrator if you encounter permission issues.

## Antivirus & Firewall

### Windows Defender

The application may trigger Windows Defender SmartScreen on first run:

1. Windows shows: "Windows protected your PC"
2. Click "More info"
3. Click "Run anyway"

This is normal for unsigned executables. The app is safe.

### Third-Party Antivirus

Some antivirus programs may flag the .exe:

**Why?** PyInstaller executables are sometimes flagged as false positives.

**Solutions**:
1. Add `DesktopRecorder.exe` to antivirus exceptions
2. Disable antivirus temporarily (not recommended)
3. Build from source yourself (see BUILD_INSTRUCTIONS.md)
4. Verify file hash (check GitHub releases page)

### Firewall

The application **does not** require internet access:
- No network connections made
- All processing happens locally
- Recordings stored on your computer

No firewall configuration needed.

## Upgrading

To upgrade to a new version:

1. **Download new version** from Releases page
2. **Close old version** if running
3. **Replace old .exe** with new .exe
4. **Run new version**

Your settings are stored separately and won't be affected.

## Uninstalling

To remove the application:

1. **Delete** `DesktopRecorder.exe`
2. **Delete recordings** (if desired) from Videos folder
3. **Done** - no registry entries or hidden files

The application is portable and doesn't install anything to Windows.

## Multiple Installations

You can:
- Run from USB drive
- Copy to multiple computers
- Have multiple copies in different folders
- Share the .exe file with others

Each instance is independent and portable.

## Default Locations

**Application**: Wherever you placed `DesktopRecorder.exe`

**Recordings**: `C:\Users\YourName\Videos\`
- Can be changed in the application settings
- Recordings named: `recording_YYYYMMDD_HHMMSS.mp4`

**No other files created** by the application.

## Troubleshooting Installation

### "Windows cannot access the specified device, path, or file"

**Cause**: File blocked by Windows or antivirus

**Solution**:
1. Right-click `DesktopRecorder.exe`
2. Properties → General tab
3. Check "Unblock" at bottom
4. Click Apply → OK

### "Missing DLL" or "VCRUNTIME140.dll not found"

**Cause**: Missing Visual C++ Redistributables

**Solution**:
1. Download from: https://aka.ms/vs/17/release/vc_redist.x64.exe
2. Run the installer
3. Restart computer
4. Try running DesktopRecorder.exe again

### Application Won't Start

**Solutions**:
1. Check Windows Event Viewer for errors
2. Run as Administrator
3. Install Visual C++ Redistributables
4. Ensure Windows 10 or later
5. Check disk space available

### Python Error Messages

**If you see Python errors**: You may have accidentally run `recorder.py` instead of `DesktopRecorder.exe`

**Solution**: Make sure you're running the .exe file, not the .py file

## Getting Help

If you need assistance:

1. **Read documentation**:
   - [USAGE.md](USAGE.md) - How to use the app
   - [README.md](README.md) - General information

2. **Check common issues**:
   - See Troubleshooting section above
   - See USAGE.md Troubleshooting section

3. **Report a bug**:
   - Visit GitHub Issues page
   - Describe the problem
   - Include Windows version
   - Include error messages if any

4. **Ask for help**:
   - Create a new GitHub Issue
   - Tag as "question" or "help wanted"

## Privacy

This application:
- **Does not** connect to the internet
- **Does not** send any data anywhere
- **Does not** track usage
- **Does not** collect information
- Works completely offline
- All recordings stay on your computer

## License

This software is free and open source (MIT License).
You may:
- Use it for free
- Share it with others
- Modify the source code
- Use it commercially

See [LICENSE](LICENSE) file for details.

## Support the Project

If you find this useful:
- Star the GitHub repository
- Share with others
- Report bugs or suggest features
- Contribute code improvements

---

**Ready to start?** Download the .exe and start recording!
