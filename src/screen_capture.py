"""
Screen capture module using mss library
"""
import mss
import numpy as np
from threading import Thread, Event
from queue import Queue
import time


class ScreenCapture:
    """Handles screen capture operations"""

    def __init__(self, fps=30, monitor=1):
        """
        Initialize screen capture

        Args:
            fps: Frames per second to capture
            monitor: Monitor number to capture (1 = primary)
        """
        self.fps = fps
        self.monitor = monitor
        self.frame_queue = Queue(maxsize=120)  # Buffer up to 4 seconds at 30fps
        self.stop_event = Event()
        self.capture_thread = None
        self.sct = mss.mss()

    def get_monitor_info(self):
        """Get information about available monitors"""
        return self.sct.monitors

    def start_capture(self):
        """Start capturing screen frames"""
        if self.capture_thread and self.capture_thread.is_alive():
            return

        self.stop_event.clear()
        self.capture_thread = Thread(target=self._capture_loop, daemon=True)
        self.capture_thread.start()

    def _capture_loop(self):
        """Main capture loop running in separate thread"""
        frame_interval = 1.0 / self.fps

        with mss.mss() as sct:
            monitor = sct.monitors[self.monitor]

            while not self.stop_event.is_set():
                start_time = time.time()

                # Capture the screen
                screenshot = sct.grab(monitor)

                # Convert to numpy array (BGR format for OpenCV)
                frame = np.array(screenshot)
                frame = frame[:, :, :3]  # Remove alpha channel
                frame = np.ascontiguousarray(frame[:, :, [2, 1, 0]])  # RGB to BGR

                # Add frame to queue if there's space
                if not self.frame_queue.full():
                    self.frame_queue.put((frame, time.time()))

                # Maintain target FPS
                elapsed = time.time() - start_time
                sleep_time = max(0, frame_interval - elapsed)
                if sleep_time > 0:
                    time.sleep(sleep_time)

    def get_frame(self):
        """Get the next captured frame from queue"""
        if not self.frame_queue.empty():
            return self.frame_queue.get()
        return None

    def stop_capture(self):
        """Stop capturing frames"""
        self.stop_event.set()
        if self.capture_thread:
            self.capture_thread.join(timeout=2)

        # Clear the queue
        while not self.frame_queue.empty():
            try:
                self.frame_queue.get_nowait()
            except:
                break

    def get_resolution(self):
        """Get the resolution of the current monitor"""
        monitor = self.sct.monitors[self.monitor]
        return monitor['width'], monitor['height']

    def is_capturing(self):
        """Check if currently capturing"""
        return self.capture_thread is not None and self.capture_thread.is_alive()
