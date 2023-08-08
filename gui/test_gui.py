import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtGui import QIcon

# Dummy function to simulate server data retrieval
def get_server_data():
    # Replace this with your actual code to fetch data from the server
    return "Sample Server Data"

class ServerDataDisplay(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('vartma - CryoControl')
        self.setGeometry(100, 100, 300, 150)

        app_icon = QIcon(os.path.abspath('gfx/icons/CryoControl_icon.png'))
        self.setWindowIcon(app_icon)

        layout = QVBoxLayout()

        self.data_label = QLabel("No data from the server yet.")
        layout.addWidget(self.data_label)

        update_button = QPushButton("Update Data")
        update_button.clicked.connect(self.update_data)
        layout.addWidget(update_button)

        self.setLayout(layout)

    def update_data(self):
        data = get_server_data()
        self.data_label.setText(data)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ServerDataDisplay()
    window.show()
    sys.exit(app.exec_())
