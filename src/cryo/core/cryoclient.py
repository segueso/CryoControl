from cryo.core.cryocomm import CryoComm

def connect_cryo(ip: str='192.168.88.99', port: int=7773):

    cryo_ip = ip
    cryo_port = port

    try:
        cryo_connection = CryoComm(cryo_ip, cryo_port)
        print("Successful connection to the cryostation!")
    except ConnectionError:
        print("Failed to establish connection to the cryostation at {0} on port {1}".format(cryo_ip, cryo_port))
        exit(1)

    return cryo_connection