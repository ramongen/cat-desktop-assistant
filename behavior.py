import random
from PySide6.QtCore import QObject, QTimer

TIMER_STEPS = 16 # ms
DECISION_TIME = 5000 # ms

class Behavior(QObject):
    
    def __init__(self, window):
        super().__init__(window)
        self.window = window

        self.state = None
        self.waitTime = 0

        # Timer setup
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(TIMER_STEPS)

    def tick(self):
        self.waitTime += TIMER_STEPS

        if self.waitTime >= DECISION_TIME:
            num = random.random()
            if num <= 0.5:
                print("< 0.5")
            else:
                print("> 0.5")

            self.waitTime = 0

