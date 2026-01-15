import sys
import os
from influxdb import InfluxDBClient 

from cryo.core.cryocomm import CryoComm
from cryo.core.commands import get_user_temperature, \
    get_platform_temperature, get_stage1_temperature, \
    get_stage2_temperature, get_stage1_heater_power, get_stage2_heater_power, \
    get_platform_heater_power, get_compressor_run_state, get_compressor_speed, get_head_speed

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, \
    QTableWidget, QTableWidgetItem
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QTimer

cryo_ip = '192.168.88.98'
cryo_port = '7773'


# establish cryo connection
try:
    cryo_connection = CryoComm(cryo_ip, cryo_port)
    print("Successful connection!")
except Exception:
    print("Failed to establish connection to the cryostation at {0} on port {1}".format(cryo_ip, cryo_port))
    exit(1)


def get_temp_data():
    tmp = [str(get_stage1_temperature(cryo_connection)[1]),
            str(get_stage2_temperature(cryo_connection)[1]),
            str(get_platform_temperature(cryo_connection)[1]),
            str(get_user_temperature(cryo_connection)[1])]
    return tmp

def get_heater_data():
    pwr = [str(get_stage1_heater_power(cryo_connection)[1]),
           str(get_stage2_heater_power(cryo_connection)[1]),
           str(get_platform_heater_power(cryo_connection)[1]), 
        #    str(get_user_heater_power(cryo_connection)[1]) -> command not defined. Ask MI
           ]
    return pwr

def get_compr_data():
    comp = [str(get_compressor_speed(cryo_connection)[1]),
            str(get_compressor_run_state(cryo_connection)[1]),
            str(get_head_speed(cryo_connection)[1])]
    return comp

class ServerDataDisplay(QWidget):
    def __init__(self):
        super().__init__()
        self.influx_client = None
        self.table = None
        self.init_ui()

        # Create a QTimer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_and_send_data)
        self.timer.start(int(10e3))  # 10s

    def init_ui(self):
        self.setWindowTitle('vartma - CryoControl')
        self.setGeometry(100, 100, 600, 150)

        script_dir = os.path.dirname(os.path.abspath(__file__))
        icon_dir = os.path.join(script_dir, '..', 'gfx', 'icons', 'CryoControl_icon.png')

        app_icon = QIcon(icon_dir)
        self.setWindowIcon(app_icon)

        layout = QVBoxLayout()

        # self.data_label = QLabel("No data from the server yet.")
        # layout.addWidget(self.data_label)

        self.table = QTableWidget(1, 4)  # 1 row and 4 columns
        self.table.setHorizontalHeaderLabels(['Stage1', 'Stage2', 'Platform', 'Sample'])
        layout.addWidget(self.table)

        self.heater_table = QTableWidget(1, 4)
        self.heater_table.setHorizontalHeaderLabels(['Stage1', 'Stage2', 'Platform', 'Sample'])
        layout.addWidget(self.heater_table)

        self.compr_table = QTableWidget(1, 3)
        self.compr_table.setHorizontalHeaderLabels(['Compressor_speed', 'Run_State', 'Head_speed'])
        layout.addWidget(self.compr_table)

        # update_button = QPushButton("Get current temperatures")
        # update_button.clicked.connect(self.update_data)
        # layout.addWidget(update_button)

        self.setLayout(layout)

        self.influx_client = InfluxDBClient(host='influxdb.phys.ethz.ch',
                                            port=443,
                                            username='degenlab_rw',
                                            password='swtCbAKzbmmzdMdpVtH4xiCorAI1jpua',
                                            database='degenlab_hpt_c3_vartma',
                                            ssl=True,
                                            verify_ssl=True,
                                            retries=0,
                                            timeout=5,
                                            )

    def update_and_send_data(self):
        temp = get_temp_data()
        heaters = get_heater_data()
        compressor = get_compr_data()
        self.table.setRowCount(1)  # Clear existing data
        for col, value in enumerate(temp):
            item = QTableWidgetItem(value+' K')
            self.table.setItem(0, col, item)
            self.send_to_influxdb(self.table.horizontalHeaderItem(col).text(), "temperature", float(value))
        for col, value in enumerate(heaters):
            item = QTableWidgetItem(value+' W')
            self.heater_table.setItem(0, col, item)
            self.send_to_influxdb(self.heater_table.horizontalHeaderItem(col).text(), "heater_power", float(value))
        for col, value in enumerate(compressor):
            item = QTableWidgetItem(value)
            self.compr_table.setItem(0, col, item)
            self.send_to_influxdb(self.compr_table.horizontalHeaderItem(col).text(), "compressor", value)

    def send_to_influxdb(self, measurement, field: str, value):
        data_point = {
            "measurement": measurement,
            "fields": {
                field: value
            }
        }
        self.influx_client.write_points([data_point])


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    window = ServerDataDisplay()
    window.show()
    sys.exit(app.exec_())
