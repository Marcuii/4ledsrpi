"""
Configuration Template - Example File 📋
=======================================
This is a TEMPLATE file showing what credentials you need.

TO SET UP YOUR PROJECT:
1. Copy this file and rename it to: config.py
2. Fill in your actual credentials (replace the placeholder values)
3. Never share your config.py file!

This example file is safe to commit to GitHub since it has no real secrets.
"""

# ========================================
# BLYNK CONFIGURATION
# ========================================
# Get these from your Blynk project settings
# Login to: https://blynk.cloud/dashboard
BLYNK_TEMPLATE_ID = "YOUR_TEMPLATE_ID_HERE"
BLYNK_TEMPLATE_NAME = "YOUR_PROJECT_NAME_HERE"
BLYNK_AUTH_TOKEN = "YOUR_AUTH_TOKEN_HERE"

# ========================================
# ADAFRUIT IO CONFIGURATION
# ========================================
# Get these from your Adafruit IO account
# Login to: https://io.adafruit.com/
# Click on "My Key" in the top right to find your credentials
ADAFRUIT_USER = "your_username_here"
ADAFRUIT_KEY = "your_adafruit_io_key_here"

# ========================================
# GPIO PIN CONFIGURATION (Raspberry Pi)
# ========================================
# These are the physical GPIO pins (BCM numbering) where your LEDs are connected
# Adjust these based on your actual hardware setup
LED_TOP = 17      # Top LED connected to GPIO 17
LED_RIGHT = 27    # Right LED connected to GPIO 27
LED_BOTTOM = 22   # Bottom LED connected to GPIO 22
LED_LEFT = 10     # Left LED connected to GPIO 10

# ========================================
# GENERAL SETTINGS
# ========================================
# File used for inter-process communication between scripts
IPC_FILE = "led_state.json"

# Blynk server URL (usually you don't need to change this)
BLYNK_SERVER = "blynk.cloud"

# How often to check for updates (in seconds)
MONITOR_INTERVAL = 1
