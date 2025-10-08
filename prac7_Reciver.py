# prac7_receiver.py

from Crypto.Cipher import AES
import socket

key = b"thisisasecretkey"  # Must be the same key

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Waiting for encrypted packet...")
conn, addr = server.accept()

data = conn.recv(1024)  # Enough to receive nonce + tag + ciphertext
conn.close()

# Extract nonce, tag, and ciphertext
nonce = data[:16]
tag = data[16:32]
ciphertext = data[32:]

# Decrypt and verify
cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)

try:
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    print("Decrypted message:", plaintext.decode())
except ValueError:
    print("Decryption failed or message was tampered with.")
