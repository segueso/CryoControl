import cryo.core.CryostationComm as cryo
from time import sleep
from cryo.core.commands import get_platform_temperature

cryo_ip = '192.168.88.99'
cryo_port = '7773'

if __name__ == "__main__":

    # establish cryo connection
    try:
        cryo_connection = cryo.CryoComm(cryo_ip, cryo_port)
        print("Successful connection!")
    except:
        print("Failed to establish connection to the cryostation at {0} on port {1}".format(cryo_ip, cryo_port))
        exit(1)

    print("Welcome to the CryoControl test python interface of vartma\nPlease wait")
    print("The current platform temperature is {0}".format(get_platform_temperature(cryo_connection)[1]))
    print("EOF reached\nExiting... please wait")
    sleep(3)
    exit(1)

