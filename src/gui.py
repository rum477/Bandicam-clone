"""
GUI module for the screen recorder
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
from datetime import timedelta

from .recorder import Recorder
from .config import Config


class RecorderGUI:
    """Main GUI application for the screen recorder"""

    def __init__(self):
        """Initialize the GUI"""
        self.root = tk.Tk()
        self.root.title(Config.WINDOW_TITLE)
        self.root.geometry(f"{Config.WINDOW_WIDTH}x{Config.WINDOW_HEIGHT}")
        self.root.resizable(False, False)

        # Recorder instance
        self.recorder = None
        self.is_recording = False
        self.recording_start_time = None
        self.timer_thread = None

        # Setup UI
        self._setup_ui()

        # Recording indicator window
        self.indicator_window = None

    def _setup_ui(self):
        """Setup the user interface"""
        # Header
        header_frame = tk.Frame(self.root, bg='#2C3E50', height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="🎬 Screen Recorder",
            font=('Arial', 18, 'bold'),
            bg='#2C3E50',
            fg='white'
        )
        title_label.pack(pady=15)

        # Main content frame
        content_frame = tk.Frame(self.root, padx=20, pady=20)
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Settings section
        settings_label = tk.Label(
            content_frame,
            text="Recording Settings",
            font=('Arial', 12, 'bold')
        )
        settings_label.pack(anchor=tk.W, pady=(0, 10))

        # FPS setting
        fps_frame = tk.Frame(content_frame)
        fps_frame.pack(fill=tk.X, pady=5)

        tk.Label(fps_frame, text="FPS:", width=15, anchor=tk.W).pack(side=tk.LEFT)
        self.fps_var = tk.StringVar(value="30")
        fps_combo = ttk.Combobox(
            fps_frame,
            textvariable=self.fps_var,
            values=['15', '24', '30', '60'],
            state='readonly',
            width=15
        )
        fps_combo.pack(side=tk.LEFT)

        # Audio setting
        audio_frame = tk.Frame(content_frame)
        audio_frame.pack(fill=tk.X, pady=5)

        tk.Label(audio_frame, text="Record Audio:", width=15, anchor=tk.W).pack(side=tk.LEFT)
        self.audio_var = tk.BooleanVar(value=True)
        audio_check = tk.Checkbutton(
            audio_frame,
            variable=self.audio_var,
            text="Enable"
        )
        audio_check.pack(side=tk.LEFT)

        # Output directory
        output_frame = tk.Frame(content_frame)
        output_frame.pack(fill=tk.X, pady=5)

        tk.Label(output_frame, text="Output Directory:", width=15, anchor=tk.W).pack(side=tk.LEFT)
        self.output_dir_var = tk.StringVar(value=Config.OUTPUT_DIR)
        output_entry = tk.Entry(
            output_frame,
            textvariable=self.output_dir_var,
            state='readonly',
            width=20
        )
        output_entry.pack(side=tk.LEFT, padx=(0, 5))

        browse_btn = tk.Button(
            output_frame,
            text="Browse",
            command=self._browse_output_dir,
            width=8
        )
        browse_btn.pack(side=tk.LEFT)

        # Separator
        ttk.Separator(content_frame, orient='horizontal').pack(fill=tk.X, pady=20)

        # Status section
        status_label = tk.Label(
            content_frame,
            text="Status",
            font=('Arial', 12, 'bold')
        )
        status_label.pack(anchor=tk.W, pady=(0, 10))

        # Status text
        self.status_var = tk.StringVar(value="Ready to record")
        status_text = tk.Label(
            content_frame,
            textvariable=self.status_var,
            font=('Arial', 10),
            fg='green'
        )
        status_text.pack(anchor=tk.W)

        # Timer
        self.timer_var = tk.StringVar(value="00:00:00")
        timer_label = tk.Label(
            content_frame,
            textvariable=self.timer_var,
            font=('Arial', 24, 'bold'),
            fg='#E74C3C'
        )
        timer_label.pack(pady=20)

        # Control buttons
        button_frame = tk.Frame(content_frame)
        button_frame.pack(pady=20)

        self.record_btn = tk.Button(
            button_frame,
            text="⏺ Start Recording",
            command=self._toggle_recording,
            bg='#27AE60',
            fg='white',
            font=('Arial', 12, 'bold'),
            width=20,
            height=2,
            cursor='hand2'
        )
        self.record_btn.pack()

        # Footer
        footer_frame = tk.Frame(self.root, bg='#ECF0F1', height=40)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)

        footer_label = tk.Label(
            footer_frame,
            text="Bandicam Clone v1.0 - Press Start to begin recording",
            font=('Arial', 8),
            bg='#ECF0F1',
            fg='#7F8C8D'
        )
        footer_label.pack(pady=10)

    def _browse_output_dir(self):
        """Browse for output directory"""
        if self.is_recording:
            messagebox.showwarning("Warning", "Cannot change directory while recording")
            return

        directory = filedialog.askdirectory(initialdir=self.output_dir_var.get())
        if directory:
            self.output_dir_var.set(directory)
            Config.OUTPUT_DIR = directory

    def _toggle_recording(self):
        """Toggle recording on/off"""
        if not self.is_recording:
            self._start_recording()
        else:
            self._stop_recording()

    def _start_recording(self):
        """Start recording"""
        try:
            # Get settings
            fps = int(self.fps_var.get())
            audio_enabled = self.audio_var.get()

            # Create recorder
            self.recorder = Recorder(fps=fps, audio_enabled=audio_enabled)

            # Start recording
            self.recorder.start_recording()

            # Update UI
            self.is_recording = True
            self.recording_start_time = time.time()
            self.status_var.set("● Recording...")
            self.record_btn.config(
                text="⏹ Stop Recording",
                bg='#E74C3C'
            )

            # Start timer
            self.timer_thread = threading.Thread(target=self._update_timer, daemon=True)
            self.timer_thread.start()

            # Show recording indicator
            self._show_indicator()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to start recording:\n{str(e)}")
            self.is_recording = False

    def _stop_recording(self):
        """Stop recording"""
        try:
            # Stop recorder
            if self.recorder:
                output_path = self.recorder.stop_recording()

                # Update UI
                self.is_recording = False
                self.recording_start_time = None
                self.status_var.set(f"Recording saved!")
                self.timer_var.set("00:00:00")
                self.record_btn.config(
                    text="⏺ Start Recording",
                    bg='#27AE60'
                )

                # Hide indicator
                self._hide_indicator()

                # Show success message
                messagebox.showinfo(
                    "Recording Complete",
                    f"Recording saved to:\n{output_path}"
                )

                self.recorder = None

        except Exception as e:
            messagebox.showerror("Error", f"Failed to stop recording:\n{str(e)}")

    def _update_timer(self):
        """Update recording timer"""
        while self.is_recording and self.recording_start_time:
            elapsed = time.time() - self.recording_start_time
            time_str = str(timedelta(seconds=int(elapsed)))
            self.timer_var.set(time_str)
            time.sleep(1)

    def _show_indicator(self):
        """Show recording indicator overlay"""
        self.indicator_window = tk.Toplevel(self.root)
        self.indicator_window.title("Recording")
        self.indicator_window.attributes('-topmost', True)
        self.indicator_window.attributes('-alpha', 0.9)
        self.indicator_window.overrideredirect(True)

        # Position at top-right corner
        x = self.indicator_window.winfo_screenwidth() - 160
        y = 10
        self.indicator_window.geometry(f"150x50+{x}+{y}")

        # Red background
        frame = tk.Frame(self.indicator_window, bg='#E74C3C')
        frame.pack(fill=tk.BOTH, expand=True)

        # Recording text
        label = tk.Label(
            frame,
            text="⏺ REC",
            font=('Arial', 16, 'bold'),
            bg='#E74C3C',
            fg='white'
        )
        label.pack(expand=True)

        # Blink effect
        self._blink_indicator()

    def _blink_indicator(self):
        """Create blinking effect for indicator"""
        if self.is_recording and self.indicator_window:
            current_alpha = self.indicator_window.attributes('-alpha')
            new_alpha = 0.5 if current_alpha > 0.7 else 0.9
            self.indicator_window.attributes('-alpha', new_alpha)
            self.root.after(500, self._blink_indicator)

    def _hide_indicator(self):
        """Hide recording indicator"""
        if self.indicator_window:
            self.indicator_window.destroy()
            self.indicator_window = None

    def run(self):
        """Run the application"""
        self.root.mainloop()

    def cleanup(self):
        """Cleanup on exit"""
        if self.is_recording and self.recorder:
            self.recorder.stop_recording()
        if self.indicator_window:
            self.indicator_window.destroy()
