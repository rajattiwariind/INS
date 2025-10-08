import binascii
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA

# Generate RSA key pair (1024 bits)
keypair = RSA.generate(1024)
pubkey = keypair.publickey()

# Display public key values
print(f"Public key: (n={hex(pubkey.n)}, e={hex(pubkey.e)})")
pubkeyPEM = pubkey.export_key()
print(pubkeyPEM.decode("ascii"))

# Display private key values
print(f"Private key: (n={hex(keypair.n)}, d={hex(keypair.d)})")
privkeyPEM = keypair.export_key()
print(privkeyPEM.decode("ascii"))

# Get user message
msg = input("Enter a message: ")

# Encrypt the message
encryptor = PKCS1_OAEP.new(pubkey)
encrypted = encryptor.encrypt(msg.encode("UTF-8"))
print("Encrypted:", binascii.hexlify(encrypted))

# Decrypt the message
decryptor = PKCS1_OAEP.new(keypair)
decrypted = decryptor.decrypt(encrypted)
print("Decrypted:", decrypted.decode("UTF-8"))
