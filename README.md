# Bandicam Clone - Desktop Screen Recorder

A powerful, open-source desktop screen recorder for Windows 11 that captures both video and audio. This application provides Bandicam-like functionality with a clean, user-friendly interface.

## Features

- **High-Quality Screen Recording**: Capture your desktop at up to 60 FPS
- **Audio Recording**: Record system audio and microphone simultaneously
- **Multiple FPS Options**: Choose from 15, 24, 30, or 60 FPS
- **MP4 Output**: Recordings saved in widely compatible MP4 format with H.264 encoding
- **Recording Indicator**: On-screen indicator shows when recording is active
- **Simple GUI**: Easy-to-use interface with recording timer
- **Customizable Output**: Choose your output directory
- **Lightweight**: Minimal system resource usage

## System Requirements

- **Operating System**: Windows 11 (also compatible with Windows 10)
- **Python**: 3.8 or higher
- **FFmpeg**: Required for video encoding (installation instructions below)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: Sufficient space for video recordings

## Installation

### Step 1: Install Python

Download and install Python 3.8 or higher from [python.org](https://www.python.org/downloads/)

Make sure to check "Add Python to PATH" during installation.

### Step 2: Install FFmpeg

FFmpeg is required for video encoding:

1. Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract the archive to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to your system PATH:
   - Open System Properties > Environment Variables
   - Edit the "Path" variable
   - Add `C:\ffmpeg\bin`
   - Click OK to save

Verify FFmpeg installation:
```bash
ffmpeg -version
```

### Step 3: Install Python Dependencies

Open Command Prompt or PowerShell in the project directory and run:

```bash
pip install -r requirements.txt
```

**Note for PyAudio**: If you encounter issues installing PyAudio on Windows:

1. Download the appropriate wheel file from [Unofficial Windows Binaries](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
2. Install using: `pip install PyAudio-0.2.14-cpXX-cpXX-win_amd64.whl` (replace XX with your Python version)

## Usage

### Running the Application

Navigate to the project directory and run:

```bash
python main.py
```

### Using the Recorder

1. **Configure Settings**:
   - Select desired FPS (15, 24, 30, or 60)
   - Enable/disable audio recording
   - Choose output directory

2. **Start Recording**:
   - Click the "Start Recording" button
   - A recording indicator will appear in the top-right corner of your screen
   - The timer will show elapsed recording time

3. **Stop Recording**:
   - Click the "Stop Recording" button
   - Wait for the video to be processed
   - Your recording will be saved to the output directory

### Output Files

Recordings are saved as:
- **Format**: MP4 (H.264 video codec, AAC audio codec)
- **Filename**: `recording_YYYYMMDD_HHMMSS.mp4`
- **Default Location**: `./recordings/` directory

## Keyboard Shortcuts

- **Close Application**: Alt+F4 or click the window close button

## Troubleshooting

### Audio Not Recording

1. Check that your microphone/audio device is connected
2. Verify Windows audio settings
3. Run the application as Administrator
4. Check that audio is enabled in the application settings

### Poor Video Quality

- Increase the FPS setting (30 or 60 recommended)
- Ensure sufficient disk space
- Close other resource-intensive applications

### FFmpeg Not Found

If you see "ffmpeg not found" errors:
1. Verify FFmpeg is installed: `ffmpeg -version`
2. Ensure FFmpeg bin folder is in your system PATH
3. Restart your terminal/command prompt after PATH changes

### PyAudio Installation Issues

On Windows, PyAudio may require Visual C++ build tools:
1. Download the pre-built wheel file (see installation instructions above)
2. Or install Microsoft Visual C++ 14.0 or greater

## Project Structure

```
Bandicam-clone/
├── src/
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration settings
│   ├── screen_capture.py    # Screen capture module
│   ├── audio_capture.py     # Audio capture module
│   ├── recorder.py          # Main recorder logic
│   └── gui.py              # GUI interface
├── recordings/              # Output directory for recordings
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Technical Details

### Libraries Used

- **mss**: Fast screen capture
- **OpenCV (cv2)**: Video processing and encoding
- **PyAudio**: Audio capture from system devices
- **Tkinter**: GUI framework (built-in with Python)
- **NumPy**: Array processing for video frames
- **FFmpeg**: Video/audio encoding and muxing

### Performance

- Screen capture runs in a separate thread for optimal performance
- Audio capture uses callback-based streaming
- Frame queue buffering prevents dropped frames
- Asynchronous video writing minimizes recording lag

## Known Limitations

- Currently captures the primary monitor only
- No area selection (full screen recording only)
- No webcam overlay support
- No pause/resume functionality (planned for future versions)

## Future Enhancements

- Multi-monitor support
- Area selection tool
- Webcam overlay
- Pause/resume recording
- Hotkey support
- Video annotations
- Custom watermarks
- Compression presets

## License

This project is open-source and available for educational and personal use.

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## Disclaimer

This is an educational project created as a Bandicam alternative. It is not affiliated with or endorsed by Bandicam Company.