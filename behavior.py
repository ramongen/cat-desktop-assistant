from PySide6.QtCore import QObject, QTimer

class Behavior(QObject):
    
    def __init__(self, window):
        super().__init__(window)
        self.window = window

        self.state = None

        # Timer setup
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(5000)

    def tick(self):
        print("tick")
