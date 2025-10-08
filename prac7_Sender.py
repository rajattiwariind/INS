# prac7_sender.py

from Crypto.Cipher import AES
import socket

key = b"thisisasecretkey"  # 16 bytes = AES-128
data = b"this is a secret IP packet"

# Create AES cipher
cipher = AES.new(key, AES.MODE_EAX)
nonce = cipher.nonce

# Encrypt and get the authentication tag
ciphertext, tag = cipher.encrypt_and_digest(data)

# Create a TCP socket
s = socket.socket()
s.connect(("localhost", 9999))

# Send nonce + tag + ciphertext
s.sendall(nonce + tag + ciphertext)
s.close()

print("Encrypted message sent.")
