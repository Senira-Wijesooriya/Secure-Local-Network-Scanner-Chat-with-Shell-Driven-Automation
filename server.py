# server.py
# Listens for connections, decrypts messages, logs them,
# and broadcasts them to all other clients.

import socket
import threading
import crypto
import sys
import logging

# Setup logging
# This will log to BOTH the console and the file 'logs/chat.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] (%(threadName)s) %(message)s',
    handlers=[
        logging.FileHandler("logs/chat.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

HOST = '127.0.0.1'  # Localhost
PORT = 9999

# Lists to keep track of clients and their usernames
clients = []
usernames = []

def log(message):
    """Helper function to log messages."""
    logging.info(message)

def log_error(message):
    """Helper function to log errors."""
    logging.error(message)

def broadcast(message_bytes: bytes, sender_socket: socket.socket):
    """
    Sends a message to all connected clients except the sender.
    The message is already encrypted by the client, so we just forward it.
    """
    with threading.Lock():
        for client_socket in clients:
            if client_socket != sender_socket:
                try:
                    client_socket.send(message_bytes)
                except:
                    # Client disconnected, remove them
                    remove_client(client_socket)

def remove_client(client_socket: socket.socket):
    """Removes a client from the lists."""
    with threading.Lock():
        if client_socket in clients:
            index = clients.index(client_socket)
            clients.remove(client_socket)
            client_socket.close()
            username = usernames.pop(index)
            log(f"{username} has disconnected.")
            broadcast_msg = f"--- {username} left the chat ---"
            broadcast(crypto.encrypt_message(broadcast_msg), None) # Broadcast to all

def handle_client(client_socket: socket.socket):
    """
    Handles a single client connection.
    Receives, decrypts, logs, and broadcasts messages.
    """
    # Get username first
    try:
        username_encrypted = client_socket.recv(1024)
        username = crypto.decrypt_message(username_encrypted)
        if not username:
            log_error("Failed to decrypt username. Dropping client.")
            client_socket.close()
            return
        
        with threading.Lock():
            clients.append(client_socket)
            usernames.append(username)
        
        log(f"{username} has joined the chat.")
        broadcast_msg = f"--- {username} joined the chat ---"
        broadcast(crypto.encrypt_message(broadcast_msg), client_socket)

    except Exception as e:
        log_error(f"Error getting username: {e}")
        client_socket.close()
        return

    # Main message loop
    while True:
        try:
            encrypted_message = client_socket.recv(4096)
            if not encrypted_message:
                # Client disconnected gracefully
                remove_client(client_socket)
                break
            
            # --- This is the core security check ---
            message = crypto.decrypt_message(encrypted_message)
            
            if message is None:
                # DECRYPTION FAILED! This could be an attack!
                # This is what 'simulate_attack.sh' will trigger.
                log_error(f"DECRYPTION FAILED from {username}. Data may be corrupt or tampered with. Dropping client.")
                remove_client(client_socket)
                break
            
            # If decryption is successful, log and broadcast
            log(f"Received from {username}: {message}")
            
            # Re-format message for broadcast
            broadcast_msg = f"{username}: {message}"
            broadcast_encrypted = crypto.encrypt_message(broadcast_msg)
            broadcast(broadcast_encrypted, client_socket)

        except ConnectionResetError:
            remove_client(client_socket)
            break
        except Exception as e:
            log_error(f"An error occurred with {username}: {e}")
            remove_client(client_socket)
            break

def start_server():
    """Main function to start the chat server."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        log(f"--- Server started on {HOST}:{PORT} ---")
        log("Waiting for connections...")

        while True:
            # Accept a new connection
            client_socket, address = server_socket.accept()
            log(f"New connection from {address[0]}:{address[1]}")
            
            # Start a new thread to handle this client
            thread = threading.Thread(target=handle_client, args=(client_socket,), daemon=True)
            thread.name = f"Client-{address[0]}:{address[1]}"
            thread.start()

    except KeyboardInterrupt:
        log("--- Server shutting down ---")
    except Exception as e:
        log_error(f"Server error: {e}")
    finally:
        server_socket.close()

if __name__ == "__main__":
    start_server()

