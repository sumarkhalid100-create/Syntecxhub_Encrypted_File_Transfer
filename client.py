import socket
import os
from cryptography.fernet import Fernet

# Client setup configurations
HOST = '127.0.0.1'  # Server address (localhost)
PORT = 5000  # Server port


def load_key():
    # Load the key we generated in Step 1
    return open("secret.key", "rb").read()


def upload_file(filepath):
    # 1. Setup Fernet (This handles BOTH AES encryption and HMAC integrity!)
    key = load_key()
    f_crypto = Fernet(key)

    # 2. Read the original file
    if not os.path.exists(filepath):
        print(f"[-] File {filepath} does not exist.")
        return

    print(f"[*] Reading {filepath}...")
    with open(filepath, "rb") as f:
        original_data = f.read()

    # 3. Encrypt the data
    print("[*] Encrypting data (AES + HMAC)...")
    encrypted_data = f_crypto.encrypt(original_data)

    # 4. Connect to the server
    filename = os.path.basename(filepath)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print(f"[+] Connected to server at {HOST}:{PORT}")

        # Send filename first
        client_socket.send(filename.encode())

        # Wait for Server ACK before sending data
        client_socket.recv(1024)

        # Send the encrypted data
        print("[*] Sending encrypted file to server...")
        client_socket.sendall(encrypted_data)
        print("[+] Upload complete!")

    except ConnectionRefusedError:
        print("[-] Connection failed. Is the server running?")
    finally:
        client_socket.close()


if __name__ == "__main__":
    # Let's create a quick dummy file automatically to test the transfer
    test_file = "confidential_data.txt"
    with open(test_file, "w") as f:
        f.write("This is highly sensitive data for Project 2!")

    print(f"[*] Created test file: {test_file}")

    # Run the upload function!
    upload_file(test_file)