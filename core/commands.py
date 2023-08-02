# author: Sebastián Guerrero Soriano, guerrers@ethz.ch
import CryostationComm
import time
import os

# This implementation of the commands available to control the MI cryostation
# was taken from "Cryostation Communication Specification 1.21.pdf"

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
        print('Failed toget the compressor run state')
    return success, state
