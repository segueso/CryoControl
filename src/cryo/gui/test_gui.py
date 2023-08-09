import sys
import os
from cryo.core.CryostationComm import CryoComm
from cryo.core.commands import get_user_temperature, get_platform_temperature, get_stage1_temperature
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QTableWidget, QTableWidgetItem
from PyQt5.QtGui import QIcon

cryo_ip = '192.168.88.99'
cryo_port = '7773'

# establish cryo connection
try:
    cryo_connection = CryoComm(cryo_ip, cryo_port)
    print("Successful connection!")
except:
    print("Failed to establish connection to the cryostation at {0} on port {1}".format(cryo_ip, cryo_port))
    exit(1)


# Dummy function to simulate server data retrieval
def get_server_data():
    # Replace this with your actual code to fetch data from the server
    data = [str(get_stage1_temperature(cryo_connection)[1]), '', str(get_platform_temperature(cryo_connection)[1]),
            str(get_user_temperature(cryo_connection)[1])]

    return data


class ServerDataDisplay(QWidget):
    def __init__(self):
        super().__init__()
        self.table = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('vartma - CryoControl')
        self.setGeometry(100, 100, 400, 200)

        script_dir = os.path.dirname(os.path.abspath(__file__))
        icon_dir = os.path.join(script_dir, '..', 'gfx', 'icons', 'CryoControl_icon.png')

        app_icon = QIcon(icon_dir)
        self.setWindowIcon(app_icon)

        layout = QVBoxLayout()

        # self.data_label = QLabel("No data from the server yet.")
        # layout.addWidget(self.data_label)

        self.table = QTableWidget(1, 4)  # 1 row and 4 columns
        layout.addWidget(self.table)

        update_button = QPushButton("Get current temperatures")
        update_button.clicked.connect(self.update_data)
        layout.addWidget(update_button)

        self.setLayout(layout)

    def update_data(self):
        data = get_server_data()
        self.table.setRowCount(1)  # Clear existing data
        for col, value in enumerate(data):
            item = QTableWidgetItem(value)
            self.table.setItem(0, col, item)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ServerDataDisplay()
    window.show()
    sys.exit(app.exec_())
