import cryo.core.cryocomm as cryo

from decimal import Decimal

from cryo.utils.common import check_range

class CryoError(Exception):
    """Exception raised when code failed to set a value or state on the cryo

    Attributes:
        message (str): explanation of the error, returned by cryo
    """
    
    def __init__(self, message: str='Error occurred while executing command'):
        super().__init__(message)


# This implementation of the commands available to control the MI cryostation
# was taken from "Cryostation Communication Specification 1.21.pdf"

# Methods to query parameters from the cryostation

def get_alarm_state(connection: cryo.CryoComm):
    """GAS - Get Alarm State 
    Indicating the presence or absence of a system error

    Args:
        connection (class CryoComm): _description_

    Returns:
        bool: 
    """
    success = False
    state = False

    try:
        state = connection.send_command_get_response('GAS').startswith('T')
        success = True
    except Exception:
        print('Failed to get the alarm state')

    return success, state

def get_chamber_pressure(connection: cryo.CryoComm):
    """GCP - Get Chamber Pressure
    Returns the MI 'chamber pressure' in mTorr or -0.1 to indicate the 
    chamber pressure is not available.
    """
    success = False
    reply = ''
    pressure = 0.0

    try:
        reply = connection.send_command_get_response('GCP')
        try: 
            pressure = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read chamber pressure')
    except Exception:
        print('Failed to get chamber pressure')

    return success, pressure

# user-defined method, not included in communication protocol
def get_chamber_pressure_mbar(connection: cryo.CryoComm):
    """GCP - Get Chamber Pressure
    Returns the MI 'chamber pressure' in mbar or -0.133322 to indicate the 
    chamber pressure is not available.
    """
    success, p_mTorr = get_chamber_pressure(connection)
    conv = Decimal('1.33322')
    return success, conv*p_mTorr


def get_compressor_return_pressure(connection: cryo.CryoComm):
    """GCRP - Get Compressor Return Pressure
    Returns the current compressor return pressure in MPa or -0.1 to indicate 
    the compressor return pressure is not available.
    """
    success = False
    reply = ''
    pressure = 0.0

    try:
        reply = connection.send_command_get_response('GCRP')
        try:
            pressure = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read compressor return pressure')
    except Exception:
        print('Failed to get compressor return pressure')

    return success, pressure

def get_compressor_run_state(connection: cryo.CryoComm):
    """GCRS - Get Compressor Run State
    Returns the current state 'On/Off' of the compressor
    """
    success = False
    state = ''

    try:
        state = connection.send_command_get_response('GCRS')
        success = True
    except Exception:
        print('Failed to get compressor run state')

    return success, state

def get_compressor_speed(connection: cryo.CryoComm):
    """GCS - Get Compressor Speed
    Returns the current compressor speed in Hz or -0.1 to indicate the 
    compressor speed is not available.
    """
    success = False
    reply = ''
    speed = 0.0

    try:
        reply = connection.send_command_get_response('GCS')
        try:
            speed = Decimal(reply) 
            success = True
        except Exception:
            print('Failed to read comressor speed')
    except Exception:
        print('Failed to get compressor speed')

    return success, speed

def get_compressor_supply_pressure(connection: cryo.CryoComm):
    """GCSP - Get Compressor Supply Pressure
    Returns the current compressor supply pressure in MPa or -0.1 to indicate 
    the compressor supply pressure is not available.
    """
    success = False
    reply = ''
    pressure = 0.0

    try:
        reply = connection.send_command_get_response('GCSP')
        try:
            pressure = Decimal(reply) 
            success = True
        except Exception:
            print('Failed to read compressor supply pressure')
    except Exception:
        print('Failed to get compressor supply pressure')

    return success, pressure

def get_case_valve_state(connection: cryo.CryoComm):
    """GCVS - Get Case Valve State
    Returns 'Open' or 'Closed' as the current case valve state.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GCVS')
        success = True
    except Exception:
        print('Failed to get the case valve state')

    return success, reply

def get_head_speed(connection: cryo.CryoComm):
    """GHS - Get cold Head Speed
    Returns the current cold head speed in Hz or -0.1 to indicate the cold head
    speed is not available.
    """
    success = False
    reply = ''
    speed = 0.0

    try:
        reply = connection.send_command_get_response('GHS')
        try:
            speed = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read the cold head speed')
    except Exception:
        print('Failed to get the cold head speed')

    return success, speed

def get_idle_state(connection: cryo.CryoComm):
    """GIS - Get Idle State 
    Returns True if the system is idle. Returns False if the system is in any 
    automatic or error mode.
    """
    success = False
    state = False

    try:
        state = connection.send_command_get_response('GIS').startswith('T')
        success = True
    except Exception:
        print('Failed to get idle state')

    return success, state

def get_platform_heater_power(connection: cryo.CryoComm):
    """GPHP - Get Platform Heater Power
    Returns the current platform heater power reading in W or -0.100 to 
    indicate the platform heater power is not available.
    """
    success = False
    reply = ''
    power = 0.0

    try:
        reply = connection.send_command_get_response('GPHP')
        try:
            power = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read platform heater power')
    except Exception:
        print('Failed to get platform heater power')

    return success, power

def get_platform_pid_mode(connection: cryo.CryoComm):
    """GPP - Get Platform Pid mode
    Returns True if the Platform PID is on. Returns False if the platform PID 
    is off or the state of the platform PID is unknown.
    """
    success = False
    state = False

    try:
        state = connection.send_command_get_response('GPP').startswith('T')
        success = True
    except Exception:
        print('Failed to get platform PID mode')

    return success, state

def get_platform_stability(connection: cryo.CryoComm):
    """GPS - Get Platform Stability
    Returns the current platform stability in Kelvin or -0.10000 to 
    indicate the platform stability is not available.
    """
    success = False
    reply = ''
    stability = 0.0

    try:
        reply = connection.send_command_get_response('GPS')
        try:
            stability = Decimal(reply) 
            success = True
        except Exception:
            print('Failed to read platform stability')
    except Exception:
        print('Failed to get platform stability')

    return success, stability

def get_platform_temperature(connection: cryo.CryoComm):
    """GPT - Get Platform Temperature
    Returns the current platform temperature in Kelvin or -0.10000 to 
    indicate the platform temperature is not available.
    """
    success = False
    reply = ''
    temperature = 0.0

    try:
        reply = connection.send_command_get_response('GPT')
        try:
            temperature = Decimal(reply) 
            success = True
        except Exception:
            print('Failed to get platform stability')
    except Exception:
        print('Failed to get platform stability')

    return success, temperature

def get_stage1_heater_power(connection: cryo.CryoComm):
    """GS1HP - Get Stage 1 Heater Power
    Returns the current stage 1 heater power reading in W or -0.100 to 
    indicate the stage 1 heater power is not available.
    """
    success = False
    reply = ''
    power = 0.0

    try:
        reply = connection.send_command_get_response('GS1HP')
        try:
            power = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read stage 1 heater power')
    except Exception:
        print('Failed to get stage 1 heater power')

    return success, power

def get_stage1_temperature(connection: cryo.CryoComm):
    """GS1T - Get Stage 1 Temperature
    Returns the current stage 1 temperature in Kelvin or -0.100 to 
    indicate the stage 1 temperature is not available.
    """
    success = False
    reply = ''
    temperature = 0.0

    try:
        reply = connection.send_command_get_response('GS1T')
        try:
            temperature = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read stage 1 temperature')
    except Exception:
        print('Failed to get stage 1 temperature')

    return success, temperature

def get_stage2_heater_power(connection: cryo.CryoComm):
    """GS2HP - Get Stage 2 Heater Power
    Returns the current stage 2 heater power reading in W or -0.100 to 
    indicate the stage 2 heater power is not available.
    """
    success = False
    reply = ''
    power = 0.0

    try:
        reply = connection.send_command_get_response('GS2HP')
        try:
            power = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read stage 2 heater power')
    except Exception:
        print('Failed to get stage 2 heater power')

    return success, power

def get_stage2_temperature(connection: cryo.CryoComm):
    """GS2T - Get Stage 2 Temperature
    Returns the current stage 2 temperature in Kelvin or -0.100 to 
    indicate the stage 2 temperature is not available.
    """
    success = False
    reply = ''
    temperature = 0.0

    try:
        reply = connection.send_command_get_response('GS2T')
        try:
            temperature = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read stage 2 temperature')
    except Exception:
        print('Failed to get stage 2 temperature')

    return success, temperature

def get_setpoint(connection: cryo.CryoComm):
    """GTSP - Get Temperature Set Point
    Returns the current temperature set point in Kelvin
    """
    success = False
    reply = ''
    setpoint = 0.0

    try:
        reply = connection.send_command_get_response('GTSP')
        try:
            setpoint = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read the current setpoint')
    except Exception:
        print('Failed to get the current setpoint')

    return success, setpoint

# # Does not work -> ask MI
# def get_user_heater_power(connection: cryo.CryoComm):
#     success = False
#     reply = ''
#     power = 0.0

#     try: 
#         reply = connection.send_command_get_response('GUHP')
#         try:
#             power = Decimal(reply)
#             success = True
#         except Exception:
#             print('Failed to read user heater power')
#     except Exception:
#         print('Failed to get user heater power')

#     return success, power

def get_user_stability(connection: cryo.CryoComm):
    """GUS - Get User Stability
    Returns the current user stability in Kelvin or -0.10000 to indicate the 
    user stability is not available.
    """
    success = False
    reply = ''
    stability = 0.0

    try:
        reply = connection.send_command_get_response('GUS')
        try:
            stability = Decimal(reply) 
            success = True
        except Exception:
            print('Failed to read user temperature stability')
    except Exception :
        print('Failed to get user temperature stability')

    return success, stability

def get_user_temperature(connection: cryo.CryoComm):
    """GUT - Get User Temperature
    Returns the current user temperature in Kelvin or -0.100 to 
    indicate the user temperature is not available.
    """
    success = False
    reply = ''
    temperature = 0.0

    try:
        reply = connection.send_command_get_response('GUT')
        try:
            temperature = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read the user temperature')
    except Exception:
        print('Failed to get the user temperature')

    return success, temperature

# method implemented, but not sure if it has effect on our system
def get_user_setpoint(connection: cryo.CryoComm):
    """GUTSP - Get User Temperature Set Point
    Returns the current User module temperature set point in Kelvin
    """
    success = False
    reply = ''
    setpoint = 0.0

    try:
        reply = connection.send_command_get_response('GUTSP')
        if len(reply) == 81:
            return success, reply
        try:
            setpoint = Decimal(reply)
            success = True
        except Exception:
            print('Failed to read the current user setpoint')
    except Exception:
        print('Failed to get the current user setpoint')

    return success, setpoint

def get_vacuum_pump_state(connection: cryo.CryoComm):
    """GVPS - Get Vacuum Pump State
    Returns the current vacuum pump state, 'On/Off'.
    """
    success = False
    state = ''

    try:
        state = connection.send_command_get_response('GVPS')
        success = True
    except Exception:
        print('Failed to get the vacuum pump state')

    return success, state

def get_vent_valve_state(connection: cryo.CryoComm):
    """GVVS - Get Vent Valve State
    Returns the current vent valve state, 'Open/Closed'.

    Args:
        connection (_type_): _description_

    Returns:
        _type_: _description_
    """
    success = False
    state = ''

    try:
        state = connection.send_command_get_response('GVVS')
        success = True
    except Exception:
        print('Failed to get the vent valve state')

    return success, state


# Methods to set parameters of the cryostation

def set_compressor_speed(connection: cryo.CryoComm, speed: str='0'):
    readback = ''
    success = False
    status = ''

    if check_range(Decimal(speed), Decimal('0'), Decimal('7')):
        try:
            status = connection.send_command_get_response('SCS' + str(speed))
            success = status.startswith('OK')
            # compressor set to valid programm
            if success and Decimal(speed)!=Decimal('0'):
                readback = status[17:]
            # compressor set to off    
            elif success and Decimal(speed)==Decimal('0'):
                readback = status[4:]
            # error
            else:
                raise CryoError(status)
        except Exception:
            print('Failed to set compressor speed')
    else:
        raise ValueError('The speed programm is not valid')
    
    return success, readback

def set_case_valve_state(connection: cryo.CryoComm, state: bool):
    """Set the case valve state

    Args:
        connection (cryo.CryoComm): Cryostation TCP server
        state (bool): open (True) or closed (False)

    Raises:
        CryoError: Error: Invalid case valve state

    Returns:
        bool: success state of executed method
        string: reply from the cryostation
    """
    success = False
    status = ''

    if state:
        try: 
            status = connection.send_command_get_response('SCVO')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to open the case valve')
    else:
        try: 
            status = connection.send_command_get_response('SCVC')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to close the case valve')
    
    return success, status

def set_platform_pid(connection: cryo.CryoComm, state: bool):
    """Set the platform PID mode to the specified state

    Args:
        connection (cryo.CryoComm): Cryostation TCP server
        state (bool): state to set the platform PID

    Returns:
        bool: success state of the executed method
        string: reply form the cryostation
    """
    success = False
    status = ''

    if state:
        try: 
            status = connection.send_command_get_response('SPPT')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to set the platform PID mode to True')
    else:
        try: 
            status = connection.send_command_get_response('SPPF')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to set the platform PID mode to False')
    
    return success, status

def set_platform_setpoint(connection: cryo.CryoComm, setpoint: Decimal):
    readback = Decimal('0.0')
    reply = ''
    success = False

    # check the setpoint value is in allowed range
    if check_range(setpoint, Decimal('2.00'), Decimal('350.00')):
        try:
            reply = connection.send_command_get_response('STSP' + str(setpoint))
            success = reply.startswith('OK')
            # read the set target temperature back
            if success:
                try:
                    readback = Decimal(reply[27:])
                except Exception as err:
                    print('Failed to read back platform target temperature')
        except Exception:
            print('Failed to set platform target temperature')
    else:
        raise ValueError('Setpoint must be in the range 2.00 to 350.00')

    return success, readback

def set_user_pid_d(connection: cryo.CryoComm, time: Decimal):
    # connection.send_command_get_response('SUPDT' + str(time))
    pass

def set_user_pid(connection: cryo.CryoComm, state: bool):
    success = False
    status = ''

    if state:
        try: 
            status = connection.send_command_get_response('SUPT')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to set the user PID mode to True')
    else:
        try: 
            status = connection.send_command_get_response('SUPF')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to set the user PID mode to False')
    
    return success, status

def set_user_pid_i(connection: cryo.CryoComm, freq: Decimal):
    # connection.send_command_get_response('SUPIF' + str(freq))
    pass

def set_user_pid_p(connection: cryo.CryoComm, gain: Decimal):
    # connection.send_command_get_response('SUPPG' + str(gain))
    pass

def set_user_setpoint(connection: cryo.CryoComm, setpoint: Decimal):
    readback = Decimal('0.0')
    reply = ''
    success = False

    # check the setpoint value is in allowed range
    if check_range(setpoint, Decimal('2.00'), Decimal('350.00')):
        try:
            reply = connection.send_command_get_response('SUTSP' + str(setpoint))
            success = reply.startswith('OK')
            # read the set target temperature back
            if success:
                try:
                    readback = Decimal(reply[27:])
                except Exception as err:
                    print('Failed to read back user target temperature')
        except Exception:
            print('Failed to set user target temperature')
    else:
        raise ValueError('Setpoint must be in the range 2.00 to 350.00')

    return success, readback
    

def set_vacuum_pump(connection: cryo.CryoComm, state: bool):
    success = False
    status = ''

    if state:
        try: 
            status = connection.send_command_get_response('SVPR')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to start the vacuum pump')
    else:
        try: 
            status = connection.send_command_get_response('SVPS')
            success = status.startswith('OK')
            if not success:
                raise CryoError(status)
        except Exception:
            print('Failed to stop the vacuum pump')
    
    return success, status


# Methods performing tasks

def start_cooldown(connection: cryo.CryoComm):
    
    success = False
    status = ''

    try: 
        status = connection.send_command_get_response('SCD')
        success = True
        if status != 'OK':
            raise CryoError(status)
    except Exception:
        print('Failed to initiate cooldown')
    
    return success, status

def start_standby(connection: cryo.CryoComm):
    
    success = False
    status = ''

    try: 
        status = connection.send_command_get_response('SSB')
        success = True
        if status != 'OK':
            raise CryoError(status)
    except Exception:
        print('Failed to standby')

    return success, status

def stop_process(connection: cryo.CryoComm):
    
    success = False
    status = ''

    try: 
        status = connection.send_command_get_response('STP')
        success = True
        if status != 'OK':
            raise CryoError(status)
    except Exception:
        print('Failed to stop process')

    return success, status

def start_warmup(connection: cryo.CryoComm):
    success = False
    status = ''

    try: 
        status = connection.send_command_get_response('SWU')
        success = True
        if status != 'OK':
            raise CryoError(status)
    except Exception:
        print('Failed to initiate warmup')
    
    return success, status
