import sys
from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QVBoxLayout
from PySide6.QtCore import Qt, QTimer
from cat import Cat
from behavior import Behavior

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.setWindowTitle("The purring assistant")
        self.resize(200, 200)

        cat = Cat()

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addWidget(cat, alignment=Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(container)

        behavior = Behavior(self)


app = QApplication()
window = MainWindow()

window.show()
app.exec()
