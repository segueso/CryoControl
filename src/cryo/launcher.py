from cryo.gui import mainwindow

def main_window_factory(data_path: str, config_path: str):
    print('correct initialization')
    mainwindow.main()


if __name__=='__main__':
    main_window_factory('', '')