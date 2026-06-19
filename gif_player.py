import os
import tkinter as tk

import customtkinter

try:
    from PIL import Image
except Exception:
    Image = None


class GifPlayer:
    def __init__(self, parent, initial_gif_name="Peter.gif"):
        self.parent = parent
        self.current_gif_name = initial_gif_name
        self._gif_frames = []
        self._gif_durations = []
        self._gif_loaded = False
        self._gif_animating = False
        self._gif_source_path = None

        gif_bg = parent.cget("fg_color")
        if isinstance(gif_bg, (tuple, list)):
            gif_bg = gif_bg[0] if customtkinter.get_appearance_mode() == "Light" else gif_bg[1]

        self.label = tk.Label(parent, text="", bg=gif_bg, bd=0, highlightthickness=0)
        self.label.pack(expand=True, padx=10, pady=10)

        initial_gif = self.find_gif(self.current_gif_name)
        if initial_gif and self.load_gif_frames(initial_gif):
            self.show_first_frame()

    def find_gif(self, target_name):
        base = os.path.dirname(__file__)
        try:
            for fname in os.listdir(base):
                if fname.lower() == target_name.lower():
                    return os.path.join(base, fname)
        except Exception:
            return None
        return None

    def set_active_gif(self, gif_name):
        self.current_gif_name = gif_name
        self._gif_loaded = False
        self._gif_source_path = None
        self._gif_animating = False
    def play_gif(self):
        gif_path = self.find_gif(self.current_gif_name)
        self.start_gif(gif_path)

    def start_gif(self, path):
        if Image is None:
            self.label.configure(text="Pillow not installed. See requirements.txt")
            return
        if not path:
            self.label.configure(text=f"{self.current_gif_name} not found in project folder")
            return
        if self._gif_animating:
            return
        if not self._gif_loaded or self._gif_source_path != path:
            if not self.load_gif_frames(path):
                return

        self._gif_animating = True
        self._animate(0)

    def _animate(self, index=0):
        if not self._gif_animating:
            return
        if not self._gif_frames:
            return

        self.label.configure(image=self._gif_frames[index], text="")
        self.label.image = self._gif_frames[index]
        delay = self._gif_durations[index] if self._gif_durations[index] > 0 else 100
        self.parent.after(delay, lambda: self._animate((index + 1) % len(self._gif_frames)))

    def stop_gif(self):
        self._gif_animating = False
        if self._gif_frames:
            first = self._gif_frames[0]
            self.label.configure(image=first, text="")
            self.label.image = first
        else:
            self.label.configure(text="")

    def show_first_frame(self):
        if self._gif_frames:
            first = self._gif_frames[0]
            self.label.configure(image=first, text="")
            self.label.image = first

    def load_gif_frames(self, path):
        if Image is None:
            return False
        if not path:
            return False
        if self._gif_loaded and self._gif_source_path == path:
            return True

        try:
            img = Image.open(path)
        except Exception:
            return False

        frames = []
        durations = []
        n_frames = getattr(img, "n_frames", None)

        if n_frames and n_frames > 1:
            for i in range(n_frames):
                try:
                    img.seek(i)
                    frames.append(tk.PhotoImage(file=path, format=f"gif -index {i}"))
                    durations.append(img.info.get("duration", 100))
                except EOFError:
                    break
        else:
            i = 0
            while True:
                try:
                    frames.append(tk.PhotoImage(file=path, format=f"gif -index {i}"))
                    durations.append(100)
                    i += 1
                except tk.TclError:
                    break

        if not frames:
            return False

        self._gif_frames = frames
        self._gif_durations = durations
        self._gif_loaded = True
        self._gif_source_path = path
        return True
