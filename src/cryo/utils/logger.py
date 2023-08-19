import logging
import os

def setupFileHandlers(filePath):
    formatter = logging.Formatter('{asctime} - {name} - {levelname:<8} - {message}', style='{')
    logPath = filePath + '/log.txt'
    debugLogPath = filePath + '/log_debug.txt'

    infoLogger = logging.FileHandler(logPath)
    infoLogger.setLevel(logging.INFO)
    infoLogger.setFormatter(formatter)
    cryo_logger.addHandler(infoLogger)

    debugLogger = logging.FileHandler(debugLogPath)
    debugLogger.setLevel(logging.DEBUG)
    debugLogger.setFormatter(formatter)
    cryo_logger.addHandler(debugLogger)

    logging.debug('Writing logfile to {}'.format(filePath))
    for file in (logPath, debugLogPath):
        size = os.path.getsize(file)
        if size > 10e6:
            logging.warning("The logfile is rather large ({} kiB). Consider deleting some or all of the entries."
                            .format(size // 1024))
            logging.warning(file)


cryo_logger = logging.getLogger('cryo-control')