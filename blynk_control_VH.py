"""
Blynk LED Controller for Virtual Hardware (Testing Version)
===========================================================
This is the VIRTUAL HARDWARE version - perfect for testing without a Raspberry Pi!

What this does:
- Connects to Blynk cloud service (just like the RPI version)
- Listens for commands from your phone (via virtual pins V0-V3)
- Instead of controlling real LEDs, it just prints messages to the console
- Saves LED states to a file so the Adafruit monitor can still sync them

Use this when:
- You want to test your Blynk app without the Raspberry Pi
- You're developing on a laptop or desktop computer
- You want to see if your Blynk configuration is working

The main difference from the RPI version:
- No GPIO library (no physical pins)
- Just logs to console instead of turning on real LEDs
- Perfect for debugging and development!
"""

#define BLYNK_TEMPLATE_ID "TMPL2QoYJMsPm"
#define BLYNK_TEMPLATE_NAME "Bonus Task"
#define BLYNK_AUTH_TOKEN "NNDg3l_4LNsNaE48_jBaGncxbI_3JeSi"

import BlynkLib
import json

# Import configuration from secure config file
from config import (
    BLYNK_TEMPLATE_ID,
    BLYNK_TEMPLATE_NAME,
    BLYNK_AUTH_TOKEN,
    BLYNK_SERVER,
    IPC_FILE
)

# ========================================
# INITIALIZE BLYNK CONNECTION
# ========================================
# Create a connection to the Blynk cloud server
# This lets your phone app communicate with this virtual hardware
blynk = BlynkLib.Blynk(BLYNK_AUTH_TOKEN, server=BLYNK_SERVER)

# ========================================
# INTER-PROCESS COMMUNICATION (IPC)
# ========================================
# This JSON file acts as a "shared notebook" between this script
# and the Adafruit monitor - same as the RPI version!
# IPC_FILE is now loaded from config.py

# Dictionary to keep track of whether each LED is ON (1) or OFF (0)
# Even though these are virtual, we still track their states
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
    Works exactly the same as in the RPI version!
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
# in the Blynk app. Each virtual pin (V0-V3) controls one virtual LED.

# Virtual Pin V0 controls the TOP LED
@blynk.VIRTUAL_WRITE(0)
def write_handler_pin_v0(value):
    """Handle commands from Blynk app for the TOP LED (V0)"""
    # Get the button state from the app (1 = ON, 0 = OFF)
    status = int(value[0])
    led_states["top"] = status
    
    # Since this is virtual hardware, just print to console
    print(f"[VIRTUAL] TOP LED turned {'ON ✨' if status == 1 else 'OFF 💤'}")
    
    # Save the new state to the shared file
    update_ipc_file()

# Virtual Pin V1 controls the RIGHT LED
@blynk.VIRTUAL_WRITE(1)
def write_handler_pin_v1(value):
    """Handle commands from Blynk app for the RIGHT LED (V1)"""
    status = int(value[0])
    led_states["right"] = status
    
    # Just log to console (no physical LED to control)
    print(f"[VIRTUAL] RIGHT LED turned {'ON ✨' if status == 1 else 'OFF 💤'}")
    
    # Update the shared file
    update_ipc_file()

# Virtual Pin V2 controls the BOTTOM LED
@blynk.VIRTUAL_WRITE(2)
def write_handler_pin_v2(value):
    """Handle commands from Blynk app for the BOTTOM LED (V2)"""
    status = int(value[0])
    led_states["bottom"] = status
    
    # Just log to console (no physical LED to control)
    print(f"[VIRTUAL] BOTTOM LED turned {'ON ✨' if status == 1 else 'OFF 💤'}")
    
    # Update the shared file
    update_ipc_file()

# Virtual Pin V3 controls the LEFT LED
@blynk.VIRTUAL_WRITE(3)
def write_handler_pin_v3(value):
    """Handle commands from Blynk app for the LEFT LED (V3)"""
    status = int(value[0])
    led_states["left"] = status
    
    # Just log to console (no physical LED to control)
    print(f"[VIRTUAL] LEFT LED turned {'ON ✨' if status == 1 else 'OFF 💤'}")
    
    # Update the shared file
    update_ipc_file()

# ========================================
# MAIN PROGRAM LOOP
# ========================================
print("🖥️  Blynk Virtual Hardware Controller Started!")
print("   This is the testing version - no real LEDs needed")
print("   Waiting for commands from your phone...")

# Save the initial state (all LEDs OFF) to the file
update_ipc_file() 

try:
    while True:
        # This keeps the connection to Blynk alive and processes incoming commands
        # Think of it as constantly checking your mailbox for new messages
        blynk.run()
except KeyboardInterrupt:
    # If you press Ctrl+C, exit gracefully
    print("\n👋 Shutting down virtual hardware controller...")
