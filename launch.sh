#!/bin/bash
# launch.sh
# Starts the server in the background and opens two client terminals.

echo "--- [Secure Chat Launcher] ---"

# Create logs directory if it doesn't exist
mkdir -p logs

echo "[+] Starting server in this terminal..."
echo "[+] The server log will be saved in 'logs/chat.log'"

# Start the server in the current terminal.
# Running it in the foreground makes it easy to stop with Ctrl+C.
python3 server.py &
SERVER_PID=$!

echo "Server PID: $SERVER_PID"
echo "Waiting 2 seconds for server to initialize..."
sleep 2
echo
echo "========================================================"
echo
echo "[+] System is running."
echo
echo "To join the chat, you must MANUALLY open 2 new terminals."
echo
echo "Press Ctrl+C in this terminal (or close it) to stop the server."


# Wait for the server process to exit
wait $SERVER_PID
echo "--- [Server has stopped] ---"

