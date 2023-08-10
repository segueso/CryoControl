from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton


class InfluxWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        layout.addWidget(QPushButton('Log Data'))
        self.setLayout(layout)