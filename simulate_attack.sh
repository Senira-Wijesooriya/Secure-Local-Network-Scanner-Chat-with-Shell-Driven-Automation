#!/bin/bash
# simulate_attack.sh
#
# It uses netcat (nc) to connect to the server port
# and send a stream of junk, non-encrypted data.
#
# This version uses 'nc -w 3' which is compatible
# with the 'Ncat' version on CentOS 9.

HOST="127.0.0.1"
PORT=9999

echo "--- [Attack Simulator] ---"
echo "Sending 10 lines of junk (non-encrypted) data to $HOST:$PORT..."
echo "Run ./monitor_logs.sh in another terminal to see the alert."

# Create a stream of 10 lines of junk data
# 'head -n 10': Take the first 10 lines
# 'nc -w 3 $HOST $PORT': Pipe this data to the server
#   -w 3: Wait max 3 seconds for the connection and then quit
#         (This replaces the incompatible '-q' flag)
yes "This is junk data and is not encrypted" | head -n 10 | nc -w 3 $HOST $PORT

if [ $? -eq 0 ]; then
    echo "Attack complete. Server was listening."
    echo "Check the server log for 'DECRYPTION FAILED' errors."
else
    echo "Attack failed. Could not connect to $HOST:$PORT."
    echo "Is the server running?"
fi

echo "--- [Simulation Finished] ---"


