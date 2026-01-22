"""
Bandicam Clone - Desktop Screen Recorder
"""

__version__ = '1.0.0'
__author__ = 'Bandicam Clone Project'

from .config import Config
from .screen_capture import ScreenCapture
from .audio_capture import AudioCapture
from .recorder import Recorder
from .gui import RecorderGUI

__all__ = [
    'Config',
    'ScreenCapture',
    'AudioCapture',
    'Recorder',
    'RecorderGUI'
]
