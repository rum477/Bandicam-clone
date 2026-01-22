# Quick Start Guide

## For Windows 11 Users

### Installation (First Time Only)

1. **Install Python** (if not already installed)
   - Download from https://www.python.org/downloads/
   - During installation, CHECK "Add Python to PATH"

2. **Install FFmpeg**
   - Download from https://ffmpeg.org/download.html
   - Extract to `C:\ffmpeg`
   - Add `C:\ffmpeg\bin` to system PATH

3. **Run Setup**
   - Double-click `setup.bat`
   - Wait for all dependencies to install

### Running the Application

Simply double-click `run.bat` or run:
```bash
python main.py
```

### Quick Recording

1. Open the application
2. Click "Start Recording"
3. Do your screen activity
4. Click "Stop Recording"
5. Find your video in the `recordings` folder

### Settings

- **FPS**: Higher = smoother (but larger file)
  - 30 FPS: Good for most use cases
  - 60 FPS: Best for gaming/fast motion

- **Audio**: Enable to record system audio and microphone

- **Output Directory**: Where recordings are saved

### Tips

- Close unnecessary programs before recording for best performance
- Ensure you have enough disk space (1 minute ≈ 50-100 MB)
- For gaming: Use 60 FPS
- For tutorials: 30 FPS is sufficient

### Troubleshooting

**Application won't start?**
- Run `setup.bat` again
- Check that Python is installed: `python --version`

**No audio in recording?**
- Check that "Record Audio" is enabled
- Verify your microphone is connected
- Try running as Administrator

**Video quality is poor?**
- Increase FPS to 60
- Close other running programs

**FFmpeg error?**
- Install FFmpeg (see installation steps above)
- Verify: `ffmpeg -version` in Command Prompt

### Need Help?

Check the full README.md for detailed documentation.
