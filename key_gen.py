from cryptography.fernet import Fernet


def generate_key():
    # Generate a secure symmetric key
    key = Fernet.generate_key()

    # Save the key to a local file
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

    print("Success! 'secret.key' has been generated.")


if __name__ == "__main__":
    generate_key()