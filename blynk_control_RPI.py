"""
Blynk LED Controller for Raspberry Pi (Hardware Version)
========================================================
This script controls 4 physical LEDs connected to a Raspberry Pi via the Blynk app.
When you toggle switches in the Blynk mobile app, the corresponding LEDs light up!

What this does:
- Connects to Blynk cloud service
- Listens for commands from your phone (via virtual pins V0-V3)
- Turns physical LEDs ON/OFF based on those commands
- Saves LED states to a file so the Adafruit monitor can read them

Hardware Setup:
- 4 LEDs connected to GPIO pins 17, 27, 22, and 10 (BCM numbering)
- Make sure to use appropriate resistors with your LEDs!
"""

#define BLYNK_TEMPLATE_ID "TMPL2QoYJMsPm"
#define BLYNK_TEMPLATE_NAME "Bonus Task"
#define BLYNK_AUTH_TOKEN "NNDg3l_4LNsNaE48_jBaGncxbI_3JeSi"

import BlynkLib
import json
import RPi.GPIO as GPIO  # Library to control Raspberry Pi GPIO pins

# Import configuration from secure config file
from config import (
    BLYNK_TEMPLATE_ID,
    BLYNK_TEMPLATE_NAME,
    BLYNK_AUTH_TOKEN,
    BLYNK_SERVER,
    LED_TOP,
    LED_RIGHT,
    LED_BOTTOM,
    LED_LEFT,
    IPC_FILE
)

# ========================================
# GPIO PIN ASSIGNMENTS (BCM NUMBERING)
# ========================================
# Pin assignments are now loaded from config.py
# Check config.py to modify which GPIO pins are used


# ========================================
# INITIALIZE GPIO PINS
# ========================================
# Configure the GPIO system to use BCM pin numbering
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)  # Suppress warnings if pins are already in use

# Set all LED pins as OUTPUT pins (so we can send signals to them)
GPIO.setup(LED_TOP, GPIO.OUT)
GPIO.setup(LED_RIGHT, GPIO.OUT)
GPIO.setup(LED_BOTTOM, GPIO.OUT)
GPIO.setup(LED_LEFT, GPIO.OUT)

# ========================================
# INITIALIZE BLYNK CONNECTION
# ========================================
# Create a connection to the Blynk cloud server
# This lets your phone app communicate with this Raspberry Pi
blynk = BlynkLib.Blynk(BLYNK_AUTH_TOKEN, server=BLYNK_SERVER)

# ========================================
# INTER-PROCESS COMMUNICATION (IPC)
# ========================================
# This JSON file acts as a "shared notebook" between this script
# and the Adafruit monitor. When LEDs change here, Adafruit reads it!
# IPC_FILE is now loaded from config.py

# Dictionary to keep track of whether each LED is ON (1) or OFF (0)
led_states = {
    "top": 0,      # Top LED starts OFF
    "right": 0,    # Right LED starts OFF
    "bottom": 0,   # Bottom LED starts OFF
    "left": 0      # Left LED starts OFF
}

def update_ipc_file():
    """
    Save the current LED states to a JSON file.
    
    This function writes our LED states to a file so that the Adafruit
    monitor script can read it and sync the data to the cloud.
    Think of it as saving your game progress!
    """
    try:
        with open(IPC_FILE, 'w') as f:
            json.dump(led_states, f)
    except Exception as e:
        print(f"Oops! Couldn't save LED states to file: {e}")

# ========================================
# BLYNK EVENT HANDLERS
# ========================================
# These functions are called automatically when you press buttons
# in the Blynk app. Each virtual pin (V0-V3) controls one LED.

# Virtual Pin V0 controls the TOP LED
@blynk.VIRTUAL_WRITE(0)
def write_handler_pin_v0(value):
    """Handle commands from Blynk app for the TOP LED (V0)"""
    # Get the button state from the app (1 = ON, 0 = OFF)
    status = int(value[0])
    led_states["top"] = status
    
    # Turn the physical LED on or off
    GPIO.output(LED_TOP, GPIO.HIGH if status == 1 else GPIO.LOW)
    
    # Log what happened to the console
    print(f"[HARDWARE] TOP LED (GPIO Pin {LED_TOP}) turned {'ON' if status == 1 else 'OFF'}")
    
    # Save the new state to the shared file
    update_ipc_file()

# Virtual Pin V1 controls the RIGHT LED
@blynk.VIRTUAL_WRITE(1)
def write_handler_pin_v1(value):
    """Handle commands from Blynk app for the RIGHT LED (V1)"""
    status = int(value[0])
    led_states["right"] = status
    
    # Turn the physical LED on or off
    GPIO.output(LED_RIGHT, GPIO.HIGH if status == 1 else GPIO.LOW)
    
    # Log the action
    print(f"[HARDWARE] RIGHT LED (GPIO Pin {LED_RIGHT}) turned {'ON' if status == 1 else 'OFF'}")
    
    # Update the shared file
    update_ipc_file()

# Virtual Pin V2 controls the BOTTOM LED
@blynk.VIRTUAL_WRITE(2)
def write_handler_pin_v2(value):
    """Handle commands from Blynk app for the BOTTOM LED (V2)"""
    status = int(value[0])
    led_states["bottom"] = status
    
    # Turn the physical LED on or off
    GPIO.output(LED_BOTTOM, GPIO.HIGH if status == 1 else GPIO.LOW)
    
    # Log the action
    print(f"[HARDWARE] BOTTOM LED (GPIO Pin {LED_BOTTOM}) turned {'ON' if status == 1 else 'OFF'}")
    
    # Update the shared file
    update_ipc_file()

# Virtual Pin V3 controls the LEFT LED
@blynk.VIRTUAL_WRITE(3)
def write_handler_pin_v3(value):
    """Handle commands from Blynk app for the LEFT LED (V3)"""
    status = int(value[0])
    led_states["left"] = status
    
    # Turn the physical LED on or off
    GPIO.output(LED_LEFT, GPIO.HIGH if status == 1 else GPIO.LOW)
    
    # Log the action
    print(f"[HARDWARE] LEFT LED (GPIO Pin {LED_LEFT}) turned {'ON' if status == 1 else 'OFF'}")
    
    # Update the shared file
    update_ipc_file()

# ========================================
# MAIN PROGRAM LOOP
# ========================================
print("🚀 Blynk Hardware Controller Started!")
print("   Waiting for commands from your phone...")

# Save the initial state (all LEDs OFF) to the file
update_ipc_file() 

try:
    while True:
        # This keeps the connection to Blynk alive and processes incoming commands
        # Think of it as constantly checking your mailbox for new messages
        blynk.run()
except KeyboardInterrupt:
    # If you press Ctrl+C, clean up and exit gracefully
    print("\n👋 Shutting down... Cleaning up GPIO pins")
    GPIO.cleanup()

except KeyboardInterrupt:
    GPIO.cleanup() # Clean exit