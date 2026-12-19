from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtGui import QPixmap, QTransform
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

ASSETS = Path(__file__).parent / "assets" / "cat"

# How long each frame stays on screen, per animation (ms)
FRAME_TIMES = {
    "idle": 160,
    "walk": 100,
}


class Cat(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.sprite = QLabel()
        layout.addWidget(self.sprite)

        # Every animation is loaded once, in both directions:
        # self.frames["walk"]["right"] -> list of QPixmap
        self.frames = {}
        for name in FRAME_TIMES:
            right = self.load_frames(name)
            left = [f.transformed(QTransform().scale(-1, 1)) for f in right]
            self.frames[name] = {"right": right, "left": left}

        self.animation = None
        self.direction = "right"
        self.frame = 0

        # Separate timer from Behavior: this one only flips the frames
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_frame)

        self.set_animation("idle")

    def load_frames(self, name):
        files = (ASSETS / name).glob(f"{name}_*.png")
        # sort by the frame number, so idle_10 comes after idle_9
        files = sorted(files, key=lambda f: int(f.stem.split("_")[1]))
        return [QPixmap(str(f)) for f in files]

    def set_animation(self, name):
        if name == self.animation:
            return
        self.animation = name
        self.frame = 0
        self.timer.start(FRAME_TIMES[name])
        self.show_frame()

    def set_facing_left(self, left):
        self.direction = "left" if left else "right"
        self.show_frame()

    def next_frame(self):
        count = len(self.frames[self.animation][self.direction])
        self.frame = (self.frame + 1) % count
        self.show_frame()

    def show_frame(self):
        frames = self.frames[self.animation][self.direction]
        self.sprite.setPixmap(frames[self.frame])
