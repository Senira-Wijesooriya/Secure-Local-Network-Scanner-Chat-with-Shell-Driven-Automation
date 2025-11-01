# client.py
# Connects to the server.
# Runs two threads: one for sending, one for receiving.

import socket
import threading
import crypto
import sys

HOST = '127.0.0.1'
PORT = 9999

def receive_messages(client_socket: socket.socket):
    """
    Listens for incoming messages from the server,
    decrypts them, and prints them.
    """
    while True:
        try:
            encrypted_message = client_socket.recv(4096)
            if not encrypted_message:
                print("\n[Disconnected from server]")
                break
            
            message = crypto.decrypt_message(encrypted_message)
            if message:
                # Print the message
                # Use \r to move cursor to start of line,
                # then clear the line to not mess up user's input
                sys.stdout.write('\r' + ' ' * 60 + '\r') 
                print(message)
                sys.stdout.write("You: ")
                sys.stdout.flush()
            
        except Exception as e:
            print(f"\n[Error receiving message: {e}]")
            client_socket.close()
            break

def send_messages(client_socket: socket.socket, username: str):
    """
    Reads user input, encrypts it, and sends it to the server.
    """
    # First, send the username (encrypted)
    try:
        client_socket.send(crypto.encrypt_message(username))
    except Exception as e:
        print(f"Error sending username: {e}")
        return

    # Then, start the message loop
    while True:
        try:
            message = input("You: ")
            if message:
                encrypted_message = crypto.encrypt_message(message)
                client_socket.send(encrypted_message)
        except EOFError:
            # User pressed Ctrl+D
            break
        except Exception as e:
            print(f"\n[Error sending message: {e}]")
            client_socket.close()
            break

def start_client():
    """Main function to start the client."""
    
    # Get username
    username = input("Enter your username: ")
    if not username:
        print("Username cannot be empty.")
        return

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((HOST, PORT))
        print(f"--- Connected to chat server as {username} ---")
        print("--- Type and press Enter to send messages ---")
    except Exception as e:
        print(f"Failed to connect to {HOST}:{PORT}. Is the server running?")
        print(f"Error: {e}")
        return

    # Start a thread for receiving messages
    recv_thread = threading.Thread(target=receive_messages, args=(client_socket,), daemon=True)
    recv_thread.start()

    # Start a thread for sending messages (runs in main thread)
    send_messages(client_socket, username)

    # If send_messages loop breaks (e.g., Ctrl+D), close the socket
    client_socket.close()
    print("--- Disconnected ---")

if __name__ == "__main__":
    start_client()

