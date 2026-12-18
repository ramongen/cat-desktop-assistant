import sys
from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QVBoxLayout
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.setWindowTitle("The purring assistant")
        self.resize(200, 200)

        square = QWidget()
        square.setFixedSize(100, 100)
        square.setStyleSheet("background-color: red;")

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.addWidget(square, alignment=Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(container)

app = QApplication()

window = MainWindow()
window.show()
app.exec()
