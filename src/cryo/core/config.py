import collections
import json
import os
import io

from PyQt5.QtCore import pyqtSignal, QObject
from pyqtgraph.parametertree import Parameter

from cryo.utils import logger


class ApparatusConfig(QObject):
    """Class for storing the parameter tree of the cryostation

    Responsible for serializing and deserializing the tree  
    """

    changed = pyqtSignal(object)

    def __init__(self):
        super().__init__()
        self._topParam = Parameter.create(name='top', type='group')

    @property
    def top_param(self):
        """Top tree parameter. Children are different modules"""
        return self._topParam
    
    def load_from_file(self, file_name):
        pass

    def save_to_file(self, file_name, *args):
        raise NotImplementedError

    def clear(self):
        self.top_param.clearChildren()

    def make_default_value(self):
        def set_default_to_value(parameter: Parameter):
            if parameter.hasDefault():
                parameter.setDefault(parameter.value())
            for c in parameter.children():
                set_default_to_value(c)
        set_default_to_value(self.top_param)
