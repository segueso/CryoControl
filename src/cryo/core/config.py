import json
import os

from cryo.utils import logger


class ApparatusConfig(dict):

    settings = {}
    components = {}

    def __init__(self):
        super().__init__()
        try:
            with open('src/tests/apparatus.json', 'r') as file:
                self.settings = json.load(file)
                try:
                    self.components = self.settings.get('components')
                except Exception:
                    print('ApparatusConfig: No components available in config')
        except Exception:
            print('ApparatusConfig: No config file found')

app = ApparatusConfig() 
print(app.settings.keys())
print(app.components.keys())
