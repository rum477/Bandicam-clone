# Desktop Recorder - User Guide

## Quick Start

1. **Download** or build `DesktopRecorder.exe`
2. **Double-click** to launch the application
3. **Click "Start Recording"** when ready
4. **Click "Stop Recording"** when done
5. **Find your video** in the Videos folder

That's it! Your recording is ready to watch.

## Interface Overview

The Desktop Recorder window has four main sections:

### 1. Title Bar
- Shows "Desktop Screen Recorder"
- Standard Windows controls (minimize, maximize, close)

### 2. Recording Settings

**Output Folder**
- Shows where recordings will be saved
- Default: `C:\Users\YourName\Videos\`
- Click "Browse" to change location
- Creates folder automatically if it doesn't exist

**Record System Audio**
- Checkbox to enable/disable audio recording
- Checked = Records all system sounds
- Unchecked = Video only (silent)
- System audio includes:
  - Music/video players
  - Browser audio (YouTube, Netflix, etc.)
  - Game sounds
  - Any sound playing through speakers

**Frame Rate**
- Dropdown menu with options: 15, 24, 30, 60 FPS
- Default: 30 FPS (recommended)
- Higher = smoother video but larger files
- Choose based on content type:
  - **15 FPS**: Presentations, tutorials
  - **24 FPS**: Movies, cinematic content
  - **30 FPS**: General purpose, gaming
  - **60 FPS**: Fast-action gaming, sports

### 3. Status Display

**Status Indicator**
- Gray dot = Ready to record
- Red dot = Currently recording
- Orange dot = Saving recording

**Status Text**
- "Ready" = Waiting to start
- "Recording..." = Active recording
- "Saving recording..." = Processing video

**Timer Display**
- Shows recording duration
- Format: HH:MM:SS
- Updates every second
- Resets after saving

### 4. Control Button

**Start Recording**
- Green button to begin recording
- Changes to red "Stop Recording" when active
- Disabled during save process

**Stop Recording**
- Red button to end recording
- Starts save process
- Shows "Saving..." message

## Recording Workflow

### Starting a Recording

1. **Prepare your screen**
   - Open applications you want to record
   - Arrange windows as needed
   - Start any audio/video playback

2. **Configure settings** (if needed)
   - Select output folder
   - Choose frame rate
   - Enable/disable audio

3. **Click "Start Recording"**
   - Status turns red
   - Timer starts counting
   - Everything on screen is captured

4. **Perform your actions**
   - Application runs in background
   - Timer shows elapsed time
   - Recording continues until stopped

### Stopping a Recording

1. **Click "Stop Recording"**
   - Recording ends immediately
   - Button shows "Saving..."
   - Status shows "Saving recording..."

2. **Wait for processing**
   - Application merges audio and video
   - Usually takes 5-30 seconds
   - Don't close the application

3. **Success message**
   - Popup shows "Recording saved successfully!"
   - Click OK to dismiss
   - Status returns to "Ready"

4. **Find your video**
   - Open output folder
   - Look for: `recording_YYYYMMDD_HHMMSS.mp4`
   - Double-click to play

## File Naming

Recordings are automatically named with timestamp:

**Format**: `recording_YYYYMMDD_HHMMSS.mp4`

**Examples**:
- `recording_20260122_143052.mp4` = Jan 22, 2026 at 2:30:52 PM
- `recording_20260122_091523.mp4` = Jan 22, 2026 at 9:15:23 AM

**Benefits**:
- Never overwrite previous recordings
- Easy to find recent recordings (sorted by name)
- Timestamp shows when recording was made

## Recording Tips

### For Best Quality

1. **Close unnecessary apps**
   - Frees up CPU for recording
   - Reduces unwanted audio
   - Improves performance

2. **Use appropriate frame rate**
   - Don't use 60 FPS if not needed
   - Higher FPS = larger files
   - 30 FPS works for most content

3. **Check audio before recording**
   - Play test audio first
   - Verify system audio is working
   - Adjust volume to comfortable level

4. **Ensure enough disk space**
   - 1 minute at 30 FPS ≈ 50-100 MB
   - 10 minutes ≈ 500 MB - 1 GB
   - Check output drive has space

### For Smaller File Sizes

1. **Lower frame rate**
   - Use 15-24 FPS for static content
   - Reduce from 60 to 30 FPS

2. **Disable audio if not needed**
   - Uncheck "Record System Audio"
   - Saves processing time and space

3. **Record shorter segments**
   - Break long recordings into parts
   - Easier to manage and edit

4. **Use video compression** (after recording)
   - Use HandBrake or similar tools
   - Compress MP4 files further

### For Gaming

1. **Use 60 FPS**
   - Captures smooth gameplay
   - Essential for fast-paced games

2. **Close background apps**
   - Maximize game performance
   - Reduce CPU usage

3. **Test first**
   - Record 30 seconds test
   - Check performance impact
   - Adjust settings if needed

### For Tutorials

1. **Use 24-30 FPS**
   - Sufficient for screen demos
   - Smaller file sizes

2. **Plan your recording**
   - Script what you'll show
   - Prepare windows/apps beforehand
   - Reduces editing needed

3. **Check audio levels**
   - Ensure system audio is audible
   - Not too loud or quiet

## Keyboard Shortcuts

Currently, there are no keyboard shortcuts. Use mouse to click buttons.

**Future versions may include**:
- F9 = Start/Stop recording
- F10 = Pause/Resume
- ESC = Cancel recording

## Troubleshooting

### No Audio in Recording

**Symptoms**: Video plays but no sound

**Solutions**:
1. Verify "Record System Audio" was checked
2. Confirm audio was actually playing during recording
3. Test system audio in Windows (play music)
4. Try recording again with audio enabled
5. Install FFmpeg for better audio support

### Recording Won't Start

**Symptoms**: Click "Start Recording" but nothing happens

**Solutions**:
1. Check output folder exists and is writable
2. Ensure you have disk space
3. Close and restart the application
4. Run as administrator
5. Check antivirus isn't blocking

### Application Freezes

**Symptoms**: Window becomes unresponsive

**Solutions**:
1. Wait 30 seconds (may be processing)
2. Check Task Manager for CPU usage
3. If frozen >1 minute, force close
4. Restart application
5. Try lower frame rate

### Video File Won't Play

**Symptoms**: Recording saved but won't open

**Solutions**:
1. Check file size (should be >0 bytes)
2. Try VLC Media Player instead of default
3. Ensure recording completed (didn't crash mid-save)
4. Verify file extension is .mp4
5. Re-record if file is corrupted

### Poor Video Quality

**Symptoms**: Video looks blurry or choppy

**Solutions**:
1. Increase frame rate (try 60 FPS)
2. Close CPU-intensive apps
3. Check CPU usage during recording
4. Update graphics drivers
5. Try recording smaller screen area (future feature)

### Large File Sizes

**Symptoms**: Recording creates huge files

**Solutions**:
1. Lower frame rate to 24 or 15 FPS
2. Disable audio if not needed
3. Record shorter segments
4. Compress videos after recording
5. Consider different codec (future feature)

## Advanced Tips

### Finding Lost Recordings

1. Check default Videos folder: `C:\Users\YourName\Videos\`
2. Search Windows for `.mp4` files
3. Sort by date modified (newest first)
4. Look for files starting with `recording_`

### Sharing Recordings

1. **Direct share**: Copy .mp4 file to USB or cloud
2. **Email**: May need to compress for size limits
3. **YouTube**: Upload directly as-is
4. **Cloud storage**: Google Drive, Dropbox, OneDrive
5. **Compress first**: Use HandBrake for smaller size

### Editing Recordings

The app saves standard MP4 files that work with:
- **Windows Video Editor** (built into Windows 10/11)
- **DaVinci Resolve** (free, professional)
- **Shotcut** (free, open source)
- **Adobe Premiere Pro** (paid, professional)
- **iMovie** (Mac)

### Batch Recording

For multiple recordings:
1. Set output folder once
2. Record first video, stop, wait for save
3. Record next video immediately
4. Files auto-named with timestamps
5. All saved to same folder

## System Requirements

**Minimum**:
- Windows 10
- 4GB RAM
- Intel Core i3 or equivalent
- 500MB free disk space (for app)
- Additional space for recordings

**Recommended**:
- Windows 10/11
- 8GB RAM
- Intel Core i5 or equivalent
- SSD for output folder
- 50GB+ free space for recordings

## Privacy & Legal

**Remember**:
- Only record content you have rights to record
- Respect copyright and privacy laws
- Get permission before recording others
- Comply with platform terms of service
- Use responsibly and ethically

## Getting Help

If you encounter issues:
1. Check this guide's Troubleshooting section
2. Read the README.md file
3. Check GitHub Issues page
4. Submit a new issue with details

## Feature Requests

Want a new feature? We'd love to hear your ideas:
- Region selection (record part of screen)
- Webcam overlay
- Hotkey support
- Pause/Resume
- Annotations while recording
- Microphone recording

Submit suggestions on GitHub!

---

**Enjoy recording!**
