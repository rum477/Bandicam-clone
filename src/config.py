"""
Configuration settings for the screen recorder
"""
import os

class Config:
    """Configuration class for screen recorder settings"""

    # Video settings
    FPS = 30
    CODEC = 'mp4v'  # For MP4 format
    VIDEO_FORMAT = '.mp4'
    QUALITY = 95  # JPEG quality for frames (0-100)

    # Audio settings
    AUDIO_SAMPLE_RATE = 44100
    AUDIO_CHANNELS = 2  # Stereo
    AUDIO_CHUNK_SIZE = 1024
    AUDIO_FORMAT = 'int16'

    # Output settings
    OUTPUT_DIR = 'recordings'

    # UI settings
    WINDOW_TITLE = 'Bandicam Clone - Screen Recorder'
    WINDOW_WIDTH = 400
    WINDOW_HEIGHT = 500

    # Recording indicator
    INDICATOR_SIZE = 150
    INDICATOR_POSITION = (10, 10)  # Top-left corner

    @staticmethod
    def ensure_output_dir():
        """Create output directory if it doesn't exist"""
        if not os.path.exists(Config.OUTPUT_DIR):
            os.makedirs(Config.OUTPUT_DIR)
