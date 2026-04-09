import socket
import os

# Server setup configurations
HOST = '127.0.0.1'  # Localhost
PORT = 5000  # The port we will listen on
STORAGE_DIR = 'server_storage'  # Folder to store encrypted files


def start_server():
    # Create the storage folder if it doesn't exist yet
    if not os.path.exists(STORAGE_DIR):
        os.makedirs(STORAGE_DIR)

    # Set up the network socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print(f"[*] Server is running and listening on {HOST}:{PORT}")

    while True:
        # Wait for the client (our next step) to connect
        client_socket, address = server_socket.accept()
        print(f"[+] Connection accepted from {address}")

        # 1. Receive the filename first
        filename = client_socket.recv(1024).decode()

        # Send a quick acknowledgment back so client knows it can send the file
        client_socket.send(b"ACK")

        print(f"[*] Receiving encrypted file: {filename}...")

        # 2. Receive the encrypted file data in chunks
        encrypted_data = b""
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break  # Break when the client stops sending
            encrypted_data += chunk

        # 3. Save the ENCRYPTED file to disk
        filepath = os.path.join(STORAGE_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(encrypted_data)

        print(f"[+] Success! Encrypted file securely saved to {filepath}\n")

        # Close the connection and wait for the next one
        client_socket.close()


if __name__ == "__main__":
    start_server()