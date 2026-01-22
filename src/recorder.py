"""
Main recorder module that coordinates screen and audio capture
"""
import cv2
import wave
import subprocess
import os
from datetime import datetime
from threading import Thread
import time

from .screen_capture import ScreenCapture
from .audio_capture import AudioCapture
from .config import Config


class Recorder:
    """Main recorder class that handles video and audio recording"""

    def __init__(self, fps=None, audio_enabled=True):
        """
        Initialize the recorder

        Args:
            fps: Frames per second (defaults to Config.FPS)
            audio_enabled: Whether to record audio
        """
        self.fps = fps or Config.FPS
        self.audio_enabled = audio_enabled

        # Initialize capture modules
        self.screen_capture = ScreenCapture(fps=self.fps)
        self.audio_capture = AudioCapture(
            sample_rate=Config.AUDIO_SAMPLE_RATE,
            channels=Config.AUDIO_CHANNELS,
            chunk_size=Config.AUDIO_CHUNK_SIZE
        ) if audio_enabled else None

        self.is_recording = False
        self.video_writer = None
        self.audio_data = []
        self.output_video_path = None
        self.output_audio_path = None
        self.output_final_path = None

        Config.ensure_output_dir()

    def start_recording(self, filename=None):
        """
        Start recording screen and audio

        Args:
            filename: Output filename (without extension)
        """
        if self.is_recording:
            return

        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"recording_{timestamp}"

        # Setup output paths
        self.output_video_path = os.path.join(Config.OUTPUT_DIR, f"{filename}_temp.mp4")
        self.output_audio_path = os.path.join(Config.OUTPUT_DIR, f"{filename}_temp.wav")
        self.output_final_path = os.path.join(Config.OUTPUT_DIR, f"{filename}.mp4")

        # Get screen resolution
        width, height = self.screen_capture.get_resolution()

        # Initialize video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        self.video_writer = cv2.VideoWriter(
            self.output_video_path,
            fourcc,
            self.fps,
            (width, height)
        )

        # Start captures
        self.screen_capture.start_capture()
        if self.audio_enabled and self.audio_capture:
            self.audio_capture.start_capture()

        self.is_recording = True
        self.audio_data = []

        # Start recording thread
        self.recording_thread = Thread(target=self._recording_loop, daemon=True)
        self.recording_thread.start()

        print(f"Recording started: {self.output_final_path}")

    def _recording_loop(self):
        """Main recording loop"""
        while self.is_recording:
            # Get and write video frame
            frame_data = self.screen_capture.get_frame()
            if frame_data:
                frame, timestamp = frame_data
                if self.video_writer:
                    self.video_writer.write(frame)

            # Get and store audio data
            if self.audio_enabled and self.audio_capture:
                audio_chunk = self.audio_capture.get_audio_data()
                if audio_chunk:
                    self.audio_data.append(audio_chunk)

            # Small sleep to prevent busy waiting
            time.sleep(0.001)

    def stop_recording(self):
        """Stop recording and save the file"""
        if not self.is_recording:
            return

        self.is_recording = False

        # Stop captures
        self.screen_capture.stop_capture()
        if self.audio_enabled and self.audio_capture:
            self.audio_capture.stop_capture()

        # Wait for recording thread to finish
        if hasattr(self, 'recording_thread'):
            self.recording_thread.join(timeout=2)

        # Release video writer
        if self.video_writer:
            self.video_writer.release()
            self.video_writer = None

        # Save audio if available
        if self.audio_enabled and self.audio_data:
            self._save_audio()

        # Combine video and audio
        self._combine_video_audio()

        # Clean up temp files
        self._cleanup_temp_files()

        print(f"Recording saved: {self.output_final_path}")
        return self.output_final_path

    def _save_audio(self):
        """Save audio data to WAV file"""
        if not self.audio_data or not self.audio_capture:
            return

        try:
            with wave.open(self.output_audio_path, 'wb') as wf:
                wf.setnchannels(Config.AUDIO_CHANNELS)
                wf.setsampwidth(2)  # 16-bit audio
                wf.setframerate(Config.AUDIO_SAMPLE_RATE)
                wf.writeframes(b''.join(self.audio_data))
        except Exception as e:
            print(f"Error saving audio: {e}")

    def _combine_video_audio(self):
        """Combine video and audio using ffmpeg"""
        try:
            # Check if ffmpeg is available
            subprocess.run(['ffmpeg', '-version'],
                         capture_output=True,
                         check=True)

            if self.audio_enabled and os.path.exists(self.output_audio_path):
                # Combine video and audio
                cmd = [
                    'ffmpeg', '-y',
                    '-i', self.output_video_path,
                    '-i', self.output_audio_path,
                    '-c:v', 'libx264',
                    '-preset', 'fast',
                    '-crf', '22',
                    '-c:a', 'aac',
                    '-b:a', '192k',
                    '-shortest',
                    self.output_final_path
                ]
            else:
                # Just re-encode video
                cmd = [
                    'ffmpeg', '-y',
                    '-i', self.output_video_path,
                    '-c:v', 'libx264',
                    '-preset', 'fast',
                    '-crf', '22',
                    self.output_final_path
                ]

            subprocess.run(cmd, capture_output=True, check=True)

        except subprocess.CalledProcessError as e:
            print(f"Warning: ffmpeg failed, using raw video file")
            # If ffmpeg fails, just rename the temp video file
            if os.path.exists(self.output_video_path):
                os.rename(self.output_video_path, self.output_final_path)

        except FileNotFoundError:
            print("Warning: ffmpeg not found, using raw video file")
            # If ffmpeg not found, just rename the temp video file
            if os.path.exists(self.output_video_path):
                os.rename(self.output_video_path, self.output_final_path)

    def _cleanup_temp_files(self):
        """Remove temporary files"""
        for temp_file in [self.output_video_path, self.output_audio_path]:
            if temp_file and os.path.exists(temp_file):
                try:
                    os.remove(temp_file)
                except:
                    pass

    def get_status(self):
        """Get current recording status"""
        return {
            'is_recording': self.is_recording,
            'fps': self.fps,
            'audio_enabled': self.audio_enabled,
            'output_path': self.output_final_path if self.output_final_path else None
        }
