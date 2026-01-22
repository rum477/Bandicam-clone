# Bandicam Clone - Desktop Screen Recorder

A cross-platform desktop screen recorder built with Electron that captures both video and audio, including system audio from applications and web browsers.

## Features

- **Screen Recording**: Capture your entire screen or individual windows
- **System Audio Capture**: Record audio playing on your PC (videos, music, games, etc.)
- **Microphone Recording**: Optionally include microphone input
- **Real-time Preview**: See what you're recording in real-time
- **Recording Timer**: Track your recording duration
- **Simple UI**: Easy-to-use interface with visual feedback
- **WebM Output**: High-quality video output in WebM format

## Requirements

- Node.js (v16 or higher)
- npm or yarn
- Windows, macOS, or Linux

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Bandicam-clone
```

2. Install dependencies:
```bash
npm install
```

## Usage

1. Start the application:
```bash
npm start
```

2. For development with DevTools:
```bash
npm run dev
```

## How to Record

1. **Select Source**: Click "Choose Screen/Window" and select what you want to record
2. **Configure Audio**:
   - Check "Capture System Audio" to record audio playing on your PC
   - Check "Capture Microphone" to include microphone input
3. **Start Recording**: Click "Start Recording" button
4. **Stop Recording**: Click "Stop Recording" when done
5. **Save**: Choose where to save your recording

## Important Notes

### System Audio Capture

- **Windows**: System audio capture works out of the box
- **macOS**: May require additional permissions or audio routing software
- **Linux**: Works with PulseAudio or PipeWire

### Permissions

The application requires permission to:
- Access your screen
- Access system audio
- Access microphone (if enabled)
- Save files to your file system

Your browser/system will prompt for these permissions on first use.

## Project Structure

```
Bandicam-clone/
├── src/
│   ├── main.js          # Electron main process
│   ├── renderer.js      # Recording logic and UI control
│   ├── index.html       # Application UI
│   └── styles.css       # Styling
├── package.json
└── README.md
```

## Technical Details

- **Framework**: Electron
- **Screen Capture**: `navigator.mediaDevices.getUserMedia()` with chromeMediaSource
- **Recording**: MediaRecorder API with VP9 codec
- **Output Format**: WebM (video/webm; codecs=vp9)

## Troubleshooting

### System audio not capturing

1. Make sure "Capture System Audio" is checked
2. Select the correct screen/window that has audio playing
3. Some systems may require additional audio routing software

### Recording not starting

1. Make sure you've selected a source first
2. Check that you've granted necessary permissions
3. Try restarting the application

### File not saving

1. Ensure you have write permissions in the save location
2. Check available disk space
3. Try saving to a different location

## Development

To modify or extend the application:

1. Edit source files in the `src/` directory
2. Test changes with `npm run dev`
3. The DevTools will open automatically in dev mode

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.
