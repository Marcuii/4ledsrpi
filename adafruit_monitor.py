"""
Adafruit IO Monitor - Cloud Data Synchronization
================================================
This script is the "bridge" between your Blynk-controlled LEDs and Adafruit IO cloud!

What this does:
- Watches the LED state file (created by the Blynk controller)
- Detects when any LED changes state (ON/OFF)
- Sends those changes to Adafruit IO cloud service
- Makes sure we don't spam the Adafruit API (rate limit protection!)

How it works together:
1. You toggle a switch in the Blynk app
2. The Blynk controller updates the led_state.json file
3. THIS script notices the change and sends it to Adafruit IO
4. Now you can view your LED states on the Adafruit IO dashboard!

Important notes:
- This script runs SEPARATELY from the Blynk controller
- You need to run both scripts at the same time (in different terminals)
- Adafruit IO has API rate limits, so we only send when things actually change
"""

import time
import json
import os
from Adafruit_IO import Client, RequestError

# Import configuration from secure config file
from config import ADAFRUIT_USER, ADAFRUIT_KEY, IPC_FILE, MONITOR_INTERVAL

# ========================================
# INITIALIZE ADAFRUIT IO CLIENT
# ========================================
# Create a connection to Adafruit IO servers
# This is how we'll send our LED data to the cloud
aio = Client(ADAFRUIT_USER, ADAFRUIT_KEY)

# ========================================
# FILE MONITORING SETUP
# ========================================
# This is the file that the Blynk controller writes to
# We'll check this file repeatedly to see if anything changed
# IPC_FILE is now loaded from config.py

# Keep track of what we last sent to Adafruit IO
# This prevents us from sending the same data over and over
# (Adafruit has rate limits - usually 30 requests per minute!)
last_sent_state = {
    "top": 0,      # Last known state of top LED
    "right": 0,    # Last known state of right LED
    "bottom": 0,   # Last known state of bottom LED
    "left": 0      # Last known state of left LED
}

print("📡 Adafruit IO Monitor Started!")
print("   Watching for LED state changes...")
print(f"   Monitoring file: {IPC_FILE}")
print()

# ========================================
# MAIN MONITORING LOOP
# ========================================
while True:
    try:
        # ----------------------------------------
        # STEP 1: Read the LED state file
        # ----------------------------------------
        if os.path.exists(IPC_FILE):
            with open(IPC_FILE, 'r') as f:
                current_state = json.load(f)
            
            # ----------------------------------------
            # STEP 2: Check each LED for changes
            # ----------------------------------------
            # We only send updates when something actually changes
            # This is crucial to avoid hitting Adafruit's API rate limits!
            
            # Check TOP LED
            if current_state["top"] != last_sent_state["top"]:
                print(f"🔵 TOP LED changed to: {'ON' if current_state['top'] == 1 else 'OFF'}")
                aio.send('led-top', current_state["top"])
                last_sent_state["top"] = current_state["top"]
                time.sleep(1)  # Small delay to be gentle on the API
            
            # Check BOTTOM LED
            if current_state["bottom"] != last_sent_state["bottom"]:
                print(f"🟢 BOTTOM LED changed to: {'ON' if current_state['bottom'] == 1 else 'OFF'}")
                aio.send('led-bottom', current_state["bottom"])
                last_sent_state["bottom"] = current_state["bottom"]
                time.sleep(1)  # API-friendly pause

            # Check LEFT LED
            if current_state["left"] != last_sent_state["left"]:
                print(f"🟡 LEFT LED changed to: {'ON' if current_state['left'] == 1 else 'OFF'}")
                aio.send('led-left', current_state["left"])
                last_sent_state["left"] = current_state["left"]
                time.sleep(1)  # API-friendly pause

            # Check RIGHT LED
            if current_state["right"] != last_sent_state["right"]:
                print(f"🟣 RIGHT LED changed to: {'ON' if current_state['right'] == 1 else 'OFF'}")
                aio.send('led-right', current_state["right"])
                last_sent_state["right"] = current_state["right"]
                time.sleep(1)  # API-friendly pause

        # ----------------------------------------
        # STEP 3: Wait before checking again
        # ----------------------------------------
        # Check the file based on MONITOR_INTERVAL setting in config
        time.sleep(MONITOR_INTERVAL)

    except json.JSONDecodeError:
        # This happens if we try to read the file while it's being written
        # Just skip this round and try again in a second
        pass
    
    except KeyboardInterrupt:
        # If you press Ctrl+C, exit gracefully
        print("\n👋 Shutting down Adafruit monitor...")
        break
    
    except Exception as e:
        # Catch any other errors (like network issues)
        print(f"⚠️  Error occurred: {e}")
        print("   Will keep trying...")
        time.sleep(5)  # Wait a bit longer if there's an error
