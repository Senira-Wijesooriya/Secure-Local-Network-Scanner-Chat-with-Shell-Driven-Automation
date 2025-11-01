#!/bin/bash
# scan_traffic.sh
#
# --- ETHICAL SCANNING SCRIPT ---
# This script uses 'tcpdump' to capture and display
# network traffic on the localhost interface for our chat port.
#
# The goal is to *prove* that our encryption is working.
# If the output looks like random garbage, it's working!
# If you can read the chat messages, the encryption is broken.
#
# ** Requires sudo to run tcpdump **

INTERFACE="lo"  # 'lo' is the localhost loopback interface
PORT=9999

echo "--- [Traffic Scanner] ---"
if [ "$EUID" -ne 0 ]; then 
  echo "Please run this script with sudo."
  echo "Usage: sudo ./scan_traffic.sh"
  exit 1
fi

echo "Capturing traffic on interface '$INTERFACE' for port $PORT..."
echo "Press Ctrl+C to stop."
echo "---------------------------------"

# -i lo: Listen on the localhost interface
# 'port 9999': Filter for our chat port
# -A: Print the packet content in ASCII.
# You will see that the content is unreadable junk. This is GOOD!
# It means the AES encryption is working.
sudo tcpdump -i $INTERFACE "port $PORT" -A

