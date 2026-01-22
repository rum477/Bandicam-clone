"""
Bandicam Clone - Desktop Screen Recorder
Records screen video and system audio on Windows
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import queue
import time
import os
from datetime import datetime
import cv2
import numpy as np
import mss
import pyaudiowpatch as pyaudio
from PIL import Image, ImageTk


class ScreenRecorder:
    """Handles screen and audio recording"""

    def __init__(self):
        self.recording = False
        self.paused = False
        self.video_writer = None
        self.audio_frames = []
        self.video_frames_queue = queue.Queue()
        self.audio = None
        self.audio_stream = None
        self.output_file = None
        self.temp_video_file = None
        self.temp_audio_file = None
        self.fps = 30
        self.monitor = None

    def get_audio_devices(self):
        """Get list of audio output devices (for recording system audio)"""
        audio = pyaudio.PyAudio()
        devices = []

        try:
            # Get default WASAPI info
            wasapi_info = audio.get_host_api_info_by_type(pyaudio.paWASAPI)

            # Get all devices
            for i in range(audio.get_device_count()):
                dev_info = audio.get_device_info_by_index(i)

                # Look for loopback devices (these capture system audio)
                if dev_info.get('maxInputChannels') > 0:
                    devices.append({
                        'index': i,
                        'name': dev_info.get('name'),
                        'channels': dev_info.get('maxInputChannels'),
                        'sample_rate': int(dev_info.get('defaultSampleRate'))
                    })
        finally:
            audio.terminate()

        return devices

    def get_default_speakers(self):
        """Get the default speakers (for loopback recording)"""
        audio = pyaudio.PyAudio()

        try:
            # Get default WASAPI loopback device
            wasapi_info = audio.get_host_api_info_by_type(pyaudio.paWASAPI)
            default_speakers = audio.get_device_info_by_index(
                wasapi_info["defaultOutputDevice"]
            )

            if not default_speakers.get("isLoopbackDevice"):
                # Find the loopback device for default speakers
                for loopback in audio.get_loopback_device_info_generator():
                    if default_speakers["name"] in loopback["name"]:
                        default_speakers = loopback
                        break

            return default_speakers
        finally:
            audio.terminate()

    def start_recording(self, output_file, monitor_number=1, record_audio=True):
        """Start recording screen and audio"""
        self.recording = True
        self.output_file = output_file
        self.temp_video_file = output_file.replace('.mp4', '_temp_video.avi')
        self.temp_audio_file = output_file.replace('.mp4', '_temp_audio.wav')

        # Get monitor
        with mss.mss() as sct:
            self.monitor = sct.monitors[monitor_number]

        # Start video recording thread
        video_thread = threading.Thread(target=self._record_video)
        video_thread.daemon = True
        video_thread.start()

        # Start audio recording thread if enabled
        if record_audio:
            audio_thread = threading.Thread(target=self._record_audio)
            audio_thread.daemon = True
            audio_thread.start()

    def _record_video(self):
        """Record screen video"""
        with mss.mss() as sct:
            # Get screen dimensions
            monitor = sct.monitors[1]  # Primary monitor
            width = monitor["width"]
            height = monitor["height"]

            # Create video writer
            fourcc = cv2.VideoWriter_fourcc(*'XVID')
            self.video_writer = cv2.VideoWriter(
                self.temp_video_file,
                fourcc,
                self.fps,
                (width, height)
            )

            frame_time = 1.0 / self.fps

            while self.recording:
                start_time = time.time()

                if not self.paused:
                    # Capture screen
                    screenshot = sct.grab(monitor)

                    # Convert to numpy array
                    frame = np.array(screenshot)

                    # Convert BGRA to BGR
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

                    # Write frame
                    self.video_writer.write(frame)

                # Maintain frame rate
                elapsed = time.time() - start_time
                sleep_time = max(0, frame_time - elapsed)
                time.sleep(sleep_time)

            # Release video writer
            if self.video_writer:
                self.video_writer.release()

    def _record_audio(self):
        """Record system audio"""
        try:
            # Get default speakers for loopback recording
            default_speakers = self.get_default_speakers()

            self.audio = pyaudio.PyAudio()

            # Open audio stream
            self.audio_stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=default_speakers["maxInputChannels"],
                rate=int(default_speakers["defaultSampleRate"]),
                frames_per_buffer=1024,
                input=True,
                input_device_index=default_speakers["index"]
            )

            self.audio_frames = []

            while self.recording:
                if not self.paused:
                    data = self.audio_stream.read(1024)
                    self.audio_frames.append(data)

            # Stop and close stream
            self.audio_stream.stop_stream()
            self.audio_stream.close()

            # Save audio to file
            if self.audio_frames:
                import wave
                wf = wave.open(self.temp_audio_file, 'wb')
                wf.setnchannels(default_speakers["maxInputChannels"])
                wf.setsampwidth(self.audio.get_sample_size(pyaudio.paInt16))
                wf.setframerate(int(default_speakers["defaultSampleRate"]))
                wf.writeframes(b''.join(self.audio_frames))
                wf.close()

        except Exception as e:
            print(f"Audio recording error: {e}")
        finally:
            if self.audio:
                self.audio.terminate()

    def stop_recording(self):
        """Stop recording and merge audio/video"""
        self.recording = False
        time.sleep(0.5)  # Wait for threads to finish

        # Merge audio and video
        self._merge_audio_video()

        # Clean up temp files
        if os.path.exists(self.temp_video_file):
            os.remove(self.temp_video_file)
        if os.path.exists(self.temp_audio_file):
            os.remove(self.temp_audio_file)

    def _merge_audio_video(self):
        """Merge audio and video files"""
        if os.path.exists(self.temp_audio_file):
            # Use ffmpeg via opencv to merge
            # For simplicity, we'll use a basic approach
            # In production, you'd use ffmpeg-python or subprocess

            # Read video
            video = cv2.VideoCapture(self.temp_video_file)
            fps = video.get(cv2.CAP_PROP_FPS)
            width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

            # Create output video writer (MP4)
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(self.output_file, fourcc, fps, (width, height))

            while True:
                ret, frame = video.read()
                if not ret:
                    break
                out.write(frame)

            video.release()
            out.release()

            # Note: This creates video without audio
            # To properly merge audio, we need ffmpeg command line
            self._merge_with_ffmpeg()
        else:
            # No audio, just rename video file
            if os.path.exists(self.temp_video_file):
                import shutil
                shutil.move(self.temp_video_file, self.output_file)

    def _merge_with_ffmpeg(self):
        """Merge audio and video using ffmpeg"""
        import subprocess

        try:
            # Check if ffmpeg is available
            temp_output = self.output_file.replace('.mp4', '_final.mp4')

            cmd = [
                'ffmpeg',
                '-i', self.temp_video_file,
                '-i', self.temp_audio_file,
                '-c:v', 'copy',
                '-c:a', 'aac',
                '-strict', 'experimental',
                '-y',
                temp_output
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                # Replace output file with merged version
                if os.path.exists(self.output_file):
                    os.remove(self.output_file)
                os.rename(temp_output, self.output_file)
            else:
                # ffmpeg failed, just use video without audio
                print("ffmpeg merge failed, saving video only")

        except FileNotFoundError:
            # ffmpeg not found, just save video
            print("ffmpeg not found, saving video only")
        except Exception as e:
            print(f"Error merging with ffmpeg: {e}")

    def pause_recording(self):
        """Pause recording"""
        self.paused = True

    def resume_recording(self):
        """Resume recording"""
        self.paused = False


class RecorderGUI:
    """Main GUI for the screen recorder"""

    def __init__(self, root):
        self.root = root
        self.root.title("Desktop Recorder")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.recorder = ScreenRecorder()
        self.recording = False
        self.start_time = None
        self.timer_running = False

        self._create_ui()

    def _create_ui(self):
        """Create user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)

        title_label = tk.Label(
            title_frame,
            text="Desktop Screen Recorder",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=15)

        # Main content
        content_frame = tk.Frame(self.root, padx=20, pady=20)
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Settings section
        settings_frame = tk.LabelFrame(
            content_frame,
            text="Recording Settings",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        settings_frame.pack(fill=tk.X, pady=(0, 15))

        # Output folder
        folder_frame = tk.Frame(settings_frame)
        folder_frame.pack(fill=tk.X, pady=5)

        tk.Label(folder_frame, text="Output Folder:", width=12, anchor='w').pack(side=tk.LEFT)

        self.output_folder_var = tk.StringVar(value=os.path.expanduser("~/Videos"))
        folder_entry = tk.Entry(folder_frame, textvariable=self.output_folder_var, width=30)
        folder_entry.pack(side=tk.LEFT, padx=5)

        browse_btn = tk.Button(
            folder_frame,
            text="Browse",
            command=self._browse_folder,
            width=8
        )
        browse_btn.pack(side=tk.LEFT)

        # Audio recording option
        audio_frame = tk.Frame(settings_frame)
        audio_frame.pack(fill=tk.X, pady=5)

        self.record_audio_var = tk.BooleanVar(value=True)
        audio_check = tk.Checkbutton(
            audio_frame,
            text="Record System Audio",
            variable=self.record_audio_var,
            font=("Arial", 9)
        )
        audio_check.pack(anchor='w')

        # FPS selection
        fps_frame = tk.Frame(settings_frame)
        fps_frame.pack(fill=tk.X, pady=5)

        tk.Label(fps_frame, text="Frame Rate:", width=12, anchor='w').pack(side=tk.LEFT)

        self.fps_var = tk.IntVar(value=30)
        fps_combo = ttk.Combobox(
            fps_frame,
            textvariable=self.fps_var,
            values=[15, 24, 30, 60],
            width=10,
            state='readonly'
        )
        fps_combo.pack(side=tk.LEFT)
        fps_combo.current(2)

        # Status section
        status_frame = tk.LabelFrame(
            content_frame,
            text="Status",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        status_frame.pack(fill=tk.X, pady=(0, 15))

        # Status indicator
        indicator_frame = tk.Frame(status_frame)
        indicator_frame.pack(fill=tk.X, pady=5)

        self.status_canvas = tk.Canvas(indicator_frame, width=20, height=20)
        self.status_canvas.pack(side=tk.LEFT, padx=(0, 10))
        self.status_indicator = self.status_canvas.create_oval(2, 2, 18, 18, fill="gray")

        self.status_label = tk.Label(
            indicator_frame,
            text="Ready",
            font=("Arial", 10),
            anchor='w'
        )
        self.status_label.pack(side=tk.LEFT)

        # Timer
        self.timer_label = tk.Label(
            status_frame,
            text="00:00:00",
            font=("Arial", 16, "bold"),
            fg="#2c3e50"
        )
        self.timer_label.pack(pady=10)

        # Control buttons
        button_frame = tk.Frame(content_frame)
        button_frame.pack(fill=tk.X)

        self.record_btn = tk.Button(
            button_frame,
            text="Start Recording",
            command=self._toggle_recording,
            bg="#27ae60",
            fg="white",
            font=("Arial", 12, "bold"),
            height=2,
            cursor="hand2"
        )
        self.record_btn.pack(fill=tk.X, pady=5)

        # Info label
        info_label = tk.Label(
            content_frame,
            text="Recordings will be saved as MP4 files",
            font=("Arial", 8),
            fg="gray"
        )
        info_label.pack(pady=(10, 0))

    def _browse_folder(self):
        """Browse for output folder"""
        folder = filedialog.askdirectory(initialdir=self.output_folder_var.get())
        if folder:
            self.output_folder_var.set(folder)

    def _toggle_recording(self):
        """Toggle recording on/off"""
        if not self.recording:
            self._start_recording()
        else:
            self._stop_recording()

    def _start_recording(self):
        """Start recording"""
        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_folder = self.output_folder_var.get()

        # Create output folder if it doesn't exist
        if not os.path.exists(output_folder):
            try:
                os.makedirs(output_folder)
            except Exception as e:
                messagebox.showerror("Error", f"Could not create output folder: {e}")
                return

        output_file = os.path.join(output_folder, f"recording_{timestamp}.mp4")

        # Update recorder settings
        self.recorder.fps = self.fps_var.get()

        # Start recording
        try:
            self.recorder.start_recording(
                output_file,
                monitor_number=1,
                record_audio=self.record_audio_var.get()
            )

            self.recording = True
            self.start_time = time.time()

            # Update UI
            self.record_btn.config(text="Stop Recording", bg="#e74c3c")
            self.status_canvas.itemconfig(self.status_indicator, fill="red")
            self.status_label.config(text="Recording...")

            # Start timer
            self.timer_running = True
            self._update_timer()

        except Exception as e:
            messagebox.showerror("Error", f"Could not start recording: {e}")

    def _stop_recording(self):
        """Stop recording"""
        self.recording = False
        self.timer_running = False

        # Update UI
        self.record_btn.config(text="Saving...", state='disabled')
        self.status_canvas.itemconfig(self.status_indicator, fill="orange")
        self.status_label.config(text="Saving recording...")

        # Stop recording in a separate thread to avoid freezing UI
        def stop_thread():
            self.recorder.stop_recording()

            # Update UI in main thread
            self.root.after(0, self._recording_stopped)

        thread = threading.Thread(target=stop_thread)
        thread.daemon = True
        thread.start()

    def _recording_stopped(self):
        """Called when recording is fully stopped"""
        self.record_btn.config(text="Start Recording", bg="#27ae60", state='normal')
        self.status_canvas.itemconfig(self.status_indicator, fill="gray")
        self.status_label.config(text="Ready")
        self.timer_label.config(text="00:00:00")

        messagebox.showinfo("Success", "Recording saved successfully!")

    def _update_timer(self):
        """Update recording timer"""
        if self.timer_running and self.start_time:
            elapsed = int(time.time() - self.start_time)
            hours = elapsed // 3600
            minutes = (elapsed % 3600) // 60
            seconds = elapsed % 60

            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.timer_label.config(text=time_str)

            # Schedule next update
            self.root.after(1000, self._update_timer)


def main():
    """Main entry point"""
    root = tk.Tk()
    app = RecorderGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
