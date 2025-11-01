#!/bin/bash
# monitor_logs.sh
#
# --- DEFENSIVE MONITORING SCRIPT ---
# This script actively monitors the 'chat.log' file for
# suspicious activity, specifically decryption failures,
# which could indicate an attack.

LOGFILE="logs/chat.log"

echo "--- [Log Monitor Started] ---"
echo "Watching $LOGFILE for suspicious activity..."
echo "Keywords: 'DECRYPTION FAILED', 'ERROR'"
echo "---------------------------------"

# Use 'tail -f' to follow the log file in real-time
# Pipe the output to 'grep'
# '--line-buffered' ensures grep outputs lines immediately
# 'E' enables extended regex to search for multiple patterns
# 'i' makes it case-insensitive
tail -f $LOGFILE | grep --line-buffered -E -i "DECRYPTION FAILED|ERROR" | \
while read -r line ; do
    # When grep finds a match, print a highly visible alert
    echo
    echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
    echo "   !!! ALERT: SUSPICIOUS ACTIVITY DETECTED !!!"
    echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
    echo "$line"
    echo "---------------------------------"
done

