from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTabWidget, 
                             QGridLayout)
from PyQt5.QtCore import QTimer, pyqtSlot

from cryo.core.cryoclient import connect_cryo
from cryo.core.config import ApparatusConfig
import cryo.core.commands as cryo

import numpy as np


# fridge = connect_cryo()

# def get_data(meas: function):
#     return str(meas(fridge)[1])

class CryoWidget(QWidget):
    temp = ['0', '0', '0', '0']

    def __init__(self):
        super().__init__()
        self.init_ui()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_data)
        self.timer.start(200) # 2s

    def _create_tabs(self):
        pass

    def _display_data(self):
        pass

    def init_ui(self):
        self.setGeometry(100, 100, 40, 30)

        layout = QVBoxLayout()
        
        tabs = QTabWidget()
        self.tab1 = QWidget()
        self.tab2 = QWidget()
        self.tab3 = QWidget()
        tabs.addTab(self.tab1, 'Temperature')
        tabs.addTab(self.tab2, 'Compressor')
        tabs.addTab(self.tab3, 'Heaters')
        tabs.resize(300, 200)

        # Content tab 1
        grid = QGridLayout()
        self.col1 = QWidget()
        self.col2 = QWidget()
        grid.addWidget(self.col1, 0, 0)
        grid.addWidget(self.col2, 0, 1)

        names = QVBoxLayout()
        self.names_l1 = QLabel()
        self.names_l2 = QLabel()
        self.names_l3 = QLabel()
        self.names_l4 = QLabel()
        self.names_l1.setText('Stage 1')
        self.names_l2.setText('Stage 2')
        self.names_l3.setText('Platform')
        self.names_l4.setText('Sample')
        names.addWidget(self.names_l1)
        names.addWidget(self.names_l2)
        names.addWidget(self.names_l3)
        names.addWidget(self.names_l4)
        self.col1.setLayout(names)

        vals = QVBoxLayout()
        self.vals_l1 = QLabel()
        self.vals_l2 = QLabel()
        self.vals_l3 = QLabel()
        self.vals_l4 = QLabel()
        self.vals_l1.setText(self.temp[0]+' K')
        self.vals_l2.setText(self.temp[1]+' K')
        self.vals_l3.setText(self.temp[2]+' K')
        self.vals_l4.setText(self.temp[3]+' K')
        vals.addWidget(self.vals_l1)
        vals.addWidget(self.vals_l2)
        vals.addWidget(self.vals_l3)
        vals.addWidget(self.vals_l4)
        self.col2.setLayout(vals)

        self.tab1.setLayout(grid)
        


        layout.addWidget(tabs)
        self.setLayout(layout)
    
    def update_data(self):
        self.vals_l1.setText(str(round(295.2 + np.random.random(), 2))+' K')
        self.vals_l2.setText(str(round(295.2 + np.random.random(), 2))+' K')
        self.vals_l3.setText(str(round(295.2 + np.random.random(), 2))+' K')
        self.vals_l4.setText(str(round(295.2 + np.random.random(), 2))+' K')