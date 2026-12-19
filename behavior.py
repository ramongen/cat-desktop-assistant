import random, math
from enum import Enum
from PySide6.QtCore import QObject, QTimer, QPropertyAnimation, QPoint

TIMER_STEPS = 16 # ms
DECISION_TIME = 5000 # ms
WALK_SPEED = 3 # px / step

class State(Enum):
    IDLE = 1
    WALKING = 2
    PURRING = 3
    SLEEPING = 4

class Behavior(QObject):
    
    def __init__(self, window, cat):
        super().__init__(window)
        self.window = window
        self.cat = cat
        self.anim = None

        self.state = State.IDLE
        self.waitTime = 0

        # Timer setup
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(TIMER_STEPS)

    def tick(self):
        if (self.state == State.WALKING):
            self.step()

        self.waitTime += TIMER_STEPS
        if self.waitTime >= DECISION_TIME:
            if self.state == State.IDLE:
                num = random.random()
                if num < 0.4:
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
        area = self.window.screen().availableGeometry()

        # keep the whole window on screen
        x = random.randint(area.left(), area.right() - self.window.width())
        y = random.randint(area.top(), area.bottom() - self.window.height())

        start = self.window.pos()
        distance = math.hypot(x - start.x(), y - start.y())

        # look where it's going and play the walk cycle
        self.cat.set_facing_left(x < start.x())
        self.cat.set_animation("walk")

        if self.anim:
            self.anim.stop()

        self.anim = QPropertyAnimation(self.window, b"pos")
        # same speed for every distance: WALK_SPEED px every TIMER_STEPS ms
        self.anim.setDuration(int(distance / WALK_SPEED * TIMER_STEPS))
        self.anim.setEndValue(QPoint(x, y))
        self.anim.finished.connect(lambda: self.cat.set_animation("idle"))
        self.anim.start()

        self.state = State.IDLE
