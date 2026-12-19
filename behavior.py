import random
from enum import Enum
from PySide6.QtCore import QObject, QTimer

TIMER_STEPS = 16 # ms
DECISION_TIME = 5000 # ms

class State(Enum):
    IDLE = 1
    WALKING = 2
    PURRING = 3
    SLEEPING = 4

class Behavior(QObject):
    
    def __init__(self, window):
        super().__init__(window)
        self.window = window

        self.state = State.IDLE
        self.waitTime = 0

        # Timer setup
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(TIMER_STEPS)

    def tick(self):
        self.waitTime += TIMER_STEPS
        if self.waitTime >= DECISION_TIME:
            if self.state == State.IDLE:
                num = random.random()
                if num < 0.25:
                    num = random.randint(2, len(State))
                    self.state = State(num)
                    self.update()
                else:
                    print("Wait time over, no state change")
            self.waitTime = 0

    def update(self):
        match self.state:
            case State.WALKING:
                self.walk()
            case State.PURRING:
                print("Cat is purring")
                self.state = State.IDLE
            case State.SLEEPING:
                print("Cat is sleeping")
                self.state = State.IDLE

    def walk(self):
        print("Started walking")
        self.state = State.IDLE
