# Desktop Screen Recorder

[![Build Release](https://github.com/rum477/Bandicam-clone/actions/workflows/build-release.yml/badge.svg)](https://github.com/rum477/Bandicam-clone/actions/workflows/build-release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/platform-Windows-blue.svg)](https://github.com/rum477/Bandicam-clone)

A lightweight desktop screen recorder for Windows that captures both video and system audio, similar to Bandicam.

**[📥 Download Latest Release](https://github.com/rum477/Bandicam-clone/releases/latest)**

## Features

- **Screen Recording**: Capture your entire screen at customizable frame rates (15, 24, 30, or 60 FPS)
- **System Audio Recording**: Record audio playing on your PC using Windows WASAPI loopback
  - Captures audio from media players, browsers, games, etc.
  - No separate microphone needed for system sounds
- **Simple GUI**: Easy-to-use interface with start/stop controls
- **Recording Timer**: Real-time display of recording duration
- **MP4 Output**: Saves recordings as MP4 video files
- **Customizable Settings**: Choose output folder, frame rate, and audio options

## System Requirements

- **Operating System**: Windows 10 or later (required for WASAPI audio capture)
- **Python**: 3.8 or higher (for development)
- **FFmpeg**: Optional, for merging audio and video (if not present, video-only recording works)

## Quick Start - Using the Executable

### Option 1: Download Pre-built Executable (Recommended)

1. **[Download DesktopRecorder.exe](https://github.com/rum477/Bandicam-clone/releases/latest)** from the latest release
2. **Run the application** - Double-click `DesktopRecorder.exe`
   - Windows may show a security warning - click "More info" → "Run anyway"
3. **Start recording** - Click the "Start Recording" button
4. **Stop recording** - Click "Stop Recording" when done
5. **Find your video** - Check your Videos folder (`C:\Users\YourName\Videos\`)

**No installation or Python required!** The .exe is completely standalone.

### Option 2: Build from Source

If you want to build the executable yourself:

1. **Install Python 3.8 or higher**
   - Download from https://www.python.org/downloads/

2. **Clone this repository**
   ```bash
   git clone https://github.com/yourusername/Bandicam-clone.git
   cd Bandicam-clone
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Build the executable**
   ```bash
   python build_exe.py
   ```

5. **Find the executable**
   - The built executable will be in the `dist` folder
   - File name: `DesktopRecorder.exe`

## Usage Guide

### Main Interface

1. **Output Folder**: Choose where to save recordings (default: Videos folder)
2. **Record System Audio**: Check to record audio playing on your PC
3. **Frame Rate**: Select recording frame rate (higher = smoother but larger files)
4. **Start Recording**: Begin capturing screen and audio
5. **Stop Recording**: End recording and save the file

### Recording Tips

- **File Size**: Higher frame rates create larger files
  - 30 FPS is recommended for most uses
  - Use 60 FPS for gaming or fast-motion content
  - Use 15-24 FPS for tutorials or presentations

- **Audio Recording**:
  - Ensure audio is playing during recording
  - The system audio option captures ALL system sounds
  - For best results, close unnecessary apps to avoid unwanted audio

- **Performance**:
  - Close unnecessary applications for better performance
  - Recording high resolution screens at 60 FPS requires more CPU

### Output Files

- Files are saved as: `recording_YYYYMMDD_HHMMSS.mp4`
- Example: `recording_20260122_143052.mp4`
- Default location: `C:\Users\YourName\Videos\`

## Advanced: Installing FFmpeg (Optional)

For best results with audio-video merging, install FFmpeg:

1. Download FFmpeg from: https://ffmpeg.org/download.html
2. Extract to a folder (e.g., `C:\ffmpeg`)
3. Add to Windows PATH:
   - Search "Environment Variables" in Windows
   - Edit "Path" in System Variables
   - Add FFmpeg bin folder (e.g., `C:\ffmpeg\bin`)
4. Restart the application

Without FFmpeg, the app will still work but may save video and audio separately in some cases.

## Development

### Project Structure

```
Bandicam-clone/
├── recorder.py           # Main application code
├── requirements.txt      # Python dependencies
├── build_exe.py         # Build script for creating .exe
├── DesktopRecorder.spec # PyInstaller configuration
└── README.md            # This file
```

### Running from Source (Development)

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python recorder.py
```

### Key Dependencies

- **mss**: Fast screen capture
- **opencv-python**: Video encoding
- **pyaudiowpatch**: Windows audio capture (WASAPI loopback)
- **numpy**: Array operations
- **Pillow**: Image processing
- **PyInstaller**: Creating executable

## Troubleshooting

### No Audio in Recording

- **Check audio is playing**: Make sure system audio is actually playing during recording
- **Enable system audio**: Ensure "Record System Audio" is checked
- **Windows audio service**: Restart Windows Audio service if needed
- **Install FFmpeg**: For best audio merging results

### Recording Fails to Start

- **Permissions**: Run as administrator if needed
- **Output folder**: Ensure the output folder exists and is writable
- **Dependencies**: Make sure all requirements are installed

### Poor Performance

- **Lower frame rate**: Try 24 or 30 FPS instead of 60 FPS
- **Close apps**: Close unnecessary applications
- **Check CPU**: High CPU usage can affect recording quality

### Video File Won't Play

- **Install codecs**: Install VLC Media Player or K-Lite Codec Pack
- **Check file size**: Ensure recording completed (file size > 0)
- **Try different player**: Use VLC if Windows Media Player doesn't work

## Technical Details

### Audio Capture Method

Uses Windows WASAPI (Windows Audio Session API) loopback mode to capture system audio:
- Captures audio at the driver level
- Records exactly what the speakers output
- Works with any audio source (browsers, media players, games)

### Video Encoding

- Uses OpenCV for video encoding
- Default codec: XVID (for compatibility)
- Output format: MP4 (for wide compatibility)

### Performance Optimization

- Multithreaded recording (separate threads for video and audio)
- Frame rate control to maintain consistent playback
- Efficient screen capture using mss library

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Credits

Built with Python and the following libraries:
- mss (screen capture)
- OpenCV (video processing)
- PyAudioWPatch (Windows audio capture)
- tkinter (GUI)

## Support

For issues, questions, or feature requests, please open an issue on GitHub.

---

**Note**: This is a desktop recording tool. Please respect privacy and copyright laws when recording content.