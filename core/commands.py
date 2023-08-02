import core.CryostationComm
from decimal import Decimal

# This implementation of the commands available to control the MI cryostation
# was taken from "Cryostation Communication Specification 1.21.pdf"


# Methods to query parameters from the cryostation

def get_alarm_state(connection):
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
    except Exception as err:
        print('Failed to get the alarm state')

    return success, state

def get_chamber_pressure(connection):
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
        except Exception as err:
            print('Failed to read chamber pressure')
    except Exception as err:
        print('Failed to get the chamber pressure')

    return success, pressure

def get_compressor_return_pressure(connection):
    """GCRP - Get Compressor Return Pressure
    Returns the current compressor return pressure in MPa or -0.1 to indicate 
    the compressor return pressure is not available.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GCRP')
        success = True
    except Exception as err:
        print('Failed to get the compressor return pressure')

    return success, reply

def get_compressor_run_state(connection):
    """GCRS - Get Compressor Run State
    Returns the current state 'On/Off' of the compressor
    """
    success = False
    state = ''

    try:
        state = connection.send_command_get_response('GCRS')
        success = True
    except Exception as err:
        print('Failed to get the compressor run state')

    return success, state

def get_compressor_speed(connection):
    """GCS - Get Compressor Speed
    Returns the current compressor speed in Hz or -0.1 to indicate the 
    compressor speed is not available.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GCS')
        success = True
    except Exception as err:
        print('Failed to get the compressor speed')

    return success, reply

def get_compressor_supply_pressure(connection):
    """GCSP - Get Compressor Supply Pressure
    Returns the current compressor supply pressure in MPa or -0.1 to indicate 
    the compressor supply pressure is not available.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GCSP')
        success = True
    except Exception as err:
        print('Failed to get the compressor supply pressure')

    return success, reply

def get_case_valve_state(connection):
    """GCVS - Get Case Valve State
    Returns 'Open' or 'Closed' as the current case valve state.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GCVS')
        success = True
    except Exception as err:
        print('Failed to get the case valve state')

    return success, reply

def get_head_speed(connection):
    """GHS - Get cold Head Speed
    Returns the current cold head speed in Hz or -0.1 to indicate the cold head
    speed is not available.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GHS')
        success = True
    except Exception as err:
        print('Failed to get the cold head speed')

    return success, reply

def get_idle_state(connection):
    """GIS - Get Idle State 
    Returns True if the system is idle. Returns False if the system is in any 
    automatic or error mode.
    """
    success = False
    state = False

    try:
        state = connection.send_command_get_response('GIS').startswith('T')
        success = True
    except Exception as err:
        print('Failed to get the idle state')

    return success, state

def get_platform_heater_power(connection):
    """GPHP - Get Platform Heater Power
    Returns the current platform heater power reading in W or -0.100 to 
    indicate the platform heater power is not available.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GPHP')
        success = True
    except Exception as err:
        print('Failed to get the platform heater power')

    return success, reply

def get_platform_pid_mode(connection):
    """GPP - Get Platform Pid mode
    Returns True if the Platform PID is on. Returns False if the platform PID 
    is off or the state of the platform PID is unknown.
    """
    success = False
    state = False

    try:
        state = connection.send_command_get_response('GPP').startswith('T')
        success = True
    except Exception as err:
        print('Failed to get the platform PID mode')

    return success, state

def get_platform_stability(connection):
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
        except Exception as err:
            print('Failed to read the platform stability')
    except Exception as err:
        print('Failed to get the platform stability')

    return success, stability

def get_platform_temperature(connection):
    """GPT - Get Platform Temperature
    Returns the current platform temperature in Kelvin or -0.10000 to 
    indicate the platform temperature is not available.
    """
    success = False
    reply = ''

    try:
        reply = connection.send_command_get_response('GPT')
        success = True
    except Exception as err:
        print('Failed to get the platform stability')

    return success, reply

def get_stage1_heater_power(connection):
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
        except Exception as err:
            print('Failed to read the stage 1 heater power')
    except Exception as err:
        print('Failed to get the stage 1 heater power')

    return success, power

def get_stage1_temperature(connection):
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
        except Exception as err:
            print('Failed to read the stage 1 temperature')
    except Exception as err:
        print('Failed to get the stage 1 temperature')

    return success, temperature

def get_stage2_heater_power(connection):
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
        except Exception as err:
            print('Failed to read the stage 2 heater power')
    except Exception as err:
        print('Failed to get the stage 2 heater power')

    return success, power

def get_stage1_temperature(connection):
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
        except Exception as err:
            print('Failed to read the stage 2 temperature')
    except Exception as err:
        print('Failed to get the stage 2 temperature')

    return success, temperature

def get_setpoint(connection):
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
        except Exception as err:
            print('Failed to read the current setpoint')
    except Exception as err:
        print('Failed to get the current setpoint')

    return success, setpoint

def get_user_stability(connection):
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
        except Exception as err:
            print('Failed to read the user stability')
    except Exception as err:
        print('Failed to get the user stability')

    return success, stability

def get_user_temperature(connection):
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
        except Exception as err:
            print('Failed to read the user temperature')
    except Exception as err:
        print('Failed to get the user temperature')

    return success, temperature

# method implemented, but not sure if it has effect on our system
def get_user_setpoint(connection):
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
        except Exception as err:
            print('Failed to read the current user setpoint')
    except Exception as err:
        print('Failed to get the current user setpoint')

    return success, setpoint

def get_vacuum_pump_state(connection):
    """GVPS - Get Vacuum Pump State
    Returns the current vacuum pump state, 'On/Off'.
    """
    success = False
    state = ''

    try:
        state = connection.send_command_get_response('GVPS')
        success = True
    except Exception as err:
        print('Failed to get the vacuum pump state')

    return success, state

def get_vent_valve_state(connection):
    """GVVS - Get Vent Valve State
    Returns the current vent valve state, 'Open/Closed'.
    """
    success = False
    state = ''

    try:
        state = connection.send_command_get_response('GVVS')
        success = True
    except Exception as err:
        print('Failed to get the vent valve state')

    return success, state

# Methods to set parameters of the cryostation
