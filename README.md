Secure-Local-Network-Scanner-Chat-with-Shell-Driven-Automation PROJECT

This is the final README for the secure chat project, updated to reflect the manual launch process and troubleshooting steps.

NOTE: These instructions assume you are operating as the root user from the /root/secure-chat-project directory.

Project Structure

/root/secure-chat-project/
|
|-- server.py           # Python socket server
|-- client.py           # Python socket client
|-- crypto.py           # Encryption functions (AES-256)
|-- chat.key            # Stores the secret key (auto-generated)
|
|-- setup.sh            # Bash: Installs dependencies
|-- launch.sh           # Bash: Starts server ONLY (Updated)
|-- scan_traffic.sh     # Bash: (Ethical) Capture & show encrypted packets
|-- simulate_attack.sh  # Bash: (Ethical) Send junk data to test server
|-- monitor_logs.sh     # Bash: Tail logs + alert on errors
|
|-- logs/
|   |-- chat.log        # Log file for chat and events
|
`-- README.md           # This file


Final Setup & Run Instructions

This is the complete, working process from start to finish.

Open a Terminal and Become root:

sudo su -


Go to the Project Directory:
(Create it if it doesn't exist: mkdir /root/secure-chat-project)

cd /root/secure-chat-project


Create All Files:
Use VIM <filename> (e.g., VIM setup.sh), then copy and paste the code for each of the files listed below. Press Ctrl+O, Enter, Ctrl+X to save each one.

Make all scripts executable:

chmod +x setup.sh launch.sh scan_traffic.sh simulate_attack.sh monitor_logs.sh


Run the setup script:

./setup.sh

=====================================================================================================================================================

- - - - - - - - - - - -- - - - - -- - wait a little bit - - - - - -- - -- - - - -- - - - - - -  



 1 - Launch the Server:

./launch.sh


Your terminal will now show that the server is running and will wait for you to press Ctrl+C.



 2 - Manually Start Client 1:

Open a NEW Terminal Window.

Become root: sudo su -

Go to the folder: cd /root/secure-chat-project

Run the client: python3 client.py

Enter a username (e.g., Senira) and press Enter.




 3 - Manually Start Client 2:

Open a SECOND NEW Terminal Window.

Become root: sudo su -

Go to the folder: cd /root/secure-chat-project

Run the client: python3 client.py

Enter a different username (e.g., Isidu) and press Enter.

Test the Chat:
You are now running the full system! Type a message in Isdindu's window, and it will appear in Senira's (and vice-versa).




===============================================================================================================================================



Security Test Instructions

 4 - To perform the security tests, you must open additional terminals.

To Monitor Logs:

Open a new terminal.

sudo su -

cd /root/secure-chat-project

./monitor_logs.sh (Leave this running)

 5 - To Simulate Attack:

Open another new terminal.

sudo su -

cd /root/secure-chat-project

./simulate_attack.sh

Watch the "monitor_logs" terminal. You will see a red !!! ALERT !!! message.

 6 - To Scan Traffic:

Open another new terminal.

sudo su -

cd /root/secure-chat-project

./scan_traffic.sh

Send a message in your chat. You will see garbled, encrypted data in the scanner window, proving the encryption works.



===============================================================================================================================================================

Troubleshooting & Project Notes

Problem 1: [Errno 98] Address already in use

Cause: The old server.py process did not shut down correctly.

Solution: Find the process ID (PID) and force-kill it.

# 1. Find the PID
ss -ltnp | grep 9999
# 2. Kill the PID (e.g., if PID was 96060)
kill -9 96060


Problem 2: dbus-launch Error

Cause: Trying to launch graphical terminals (gnome-terminal) as the root user.

Solution: We modified launch.sh to remove this. The final, stable process is to manually open new terminals for each client.
