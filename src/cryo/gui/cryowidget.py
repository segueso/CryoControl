from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton


class CryoWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        layout.addWidget(QPushButton('temperature'))
        layout.addWidget(QPushButton('heater power'))
        self.setLayout(layout)