"""
Audio capture module using pyaudio
"""
import pyaudio
import wave
import numpy as np
from threading import Thread, Event
from queue import Queue
import struct


class AudioCapture:
    """Handles audio capture from system and/or microphone"""

    def __init__(self, sample_rate=44100, channels=2, chunk_size=1024):
        """
        Initialize audio capture

        Args:
            sample_rate: Audio sample rate in Hz
            channels: Number of audio channels (1=mono, 2=stereo)
            chunk_size: Number of frames per buffer
        """
        self.sample_rate = sample_rate
        self.channels = channels
        self.chunk_size = chunk_size
        self.audio_queue = Queue()
        self.stop_event = Event()
        self.capture_thread = None

        self.p = pyaudio.PyAudio()
        self.stream = None

    def list_devices(self):
        """List all available audio devices"""
        devices = []
        for i in range(self.p.get_device_count()):
            info = self.p.get_device_info_by_index(i)
            devices.append({
                'index': i,
                'name': info['name'],
                'channels': info['maxInputChannels'],
                'sample_rate': info['defaultSampleRate']
            })
        return devices

    def get_default_device(self):
        """Get default input device"""
        try:
            default_device = self.p.get_default_input_device_info()
            return default_device['index']
        except:
            return None

    def start_capture(self, device_index=None):
        """
        Start capturing audio

        Args:
            device_index: Index of the audio device to use (None for default)
        """
        if self.capture_thread and self.capture_thread.is_alive():
            return

        if device_index is None:
            device_index = self.get_default_device()

        if device_index is None:
            print("No audio input device found")
            return

        self.stop_event.clear()

        try:
            # Open audio stream
            self.stream = self.p.open(
                format=pyaudio.paInt16,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                input_device_index=device_index,
                frames_per_buffer=self.chunk_size,
                stream_callback=self._audio_callback
            )

            self.stream.start_stream()

        except Exception as e:
            print(f"Error starting audio capture: {e}")
            self.stream = None

    def _audio_callback(self, in_data, frame_count, time_info, status):
        """Callback function for audio stream"""
        if not self.stop_event.is_set():
            self.audio_queue.put(in_data)

        return (None, pyaudio.paContinue)

    def get_audio_data(self):
        """Get audio data from queue"""
        if not self.audio_queue.empty():
            return self.audio_queue.get()
        return None

    def stop_capture(self):
        """Stop capturing audio"""
        self.stop_event.set()

        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None

        # Clear the queue
        while not self.audio_queue.empty():
            try:
                self.audio_queue.get_nowait()
            except:
                break

    def is_capturing(self):
        """Check if currently capturing"""
        return self.stream is not None and self.stream.is_active()

    def save_to_wav(self, filename, audio_data):
        """
        Save audio data to WAV file

        Args:
            filename: Output filename
            audio_data: List of audio chunks
        """
        with wave.open(filename, 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(self.p.get_sample_size(pyaudio.paInt16))
            wf.setframerate(self.sample_rate)
            wf.writeframes(b''.join(audio_data))

    def __del__(self):
        """Cleanup when object is destroyed"""
        if self.stream:
            self.stream.close()
        self.p.terminate()
