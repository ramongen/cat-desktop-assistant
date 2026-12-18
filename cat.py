from PySide6.QtWidgets import QWidget, QVBoxLayout


class Cat(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.square = QWidget()
        self.square.setFixedSize(100, 100)
        self.square.setStyleSheet("background-color: red;")

        layout.addWidget(self.square)

