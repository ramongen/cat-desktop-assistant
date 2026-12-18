import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("The purring assistant")
        label = QLabel("Hello world")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self.setCentralWidget(label)

app = QApplication()

window = MainWindow()
window.show()
app.exec()
