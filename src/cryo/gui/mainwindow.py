import sys
import typing
from PyQt5 import QtCore

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QAction, QGridLayout, QWidget, QApplication, 
                             QGroupBox)
from PyQt5.QtGui import QIcon

from cryo.gui.cryowidget import CryoWidget
from cryo.gui.graphwidget import GraphWidget
from cryo.gui.influxwidget import InfluxWidget

from cryo.utils.common import icon_path


class MainWindow(QWidget):
    long_name = 'vartma - CryoControl'
    short_name = 'CryoControl'

    def __init__(self):
        super().__init__()
        self.init_ui()

    def _create_widgets(self):
        self.CryoWidget = CryoWidget()
        self.GraphWidget = GraphWidget()
        self.InfluxWidget = InfluxWidget()

    def init_ui(self):
        self._create_widgets()
        self.setWindowTitle(self.long_name)
        self.setGeometry(100, 100, 600, 150)

        icon_dir = icon_path('CryoControl_icon.png')
        app_icon = QIcon(icon_dir)
        self.setWindowIcon(app_icon)

        layout = QGridLayout()
        
        layout.addWidget(self.CryoWidget, 0, 0)
        layout.addWidget(self.GraphWidget, 0, 1, 2, 1)
        layout.addWidget(self.InfluxWidget, 1, 0)

        self.setLayout(layout)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
