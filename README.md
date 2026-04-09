# Encrypted File Transfer & Secure File Storage

## Threat Model & Mitigations
* **Man-in-the-Middle (MITM) Attacks:** An attacker intercepting the network traffic. 
    * *Mitigation:* The payload is encrypted with AES (via the Fernet module) before transmission, meaning the attacker only sees ciphertext. Fernet also utilizes HMAC for authentication, which ensures that if an attacker alters the ciphertext in transit, the server will reject it.
* **Key Management Risks:** Hardcoding keys in the source code or losing control of the encryption keys.
    * *Mitigation:* Keys are kept separate from the application logic in a `secret.key` file. If an attacker gains access to the server's storage directory, the files remain entirely unreadable without the symmetric key stored securely on the client side.