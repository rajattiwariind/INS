from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15

# 1. Generate RSA key pair
key = RSA.generate(1024)
priv_key = key.export_key()
pub_key = key.publickey().export_key()

# 2. Create messages
original_msg = b"this is original message"
modified_msg = b"this is modified message"

# 3. Create SHA-256 hashes for both
original_hash = SHA256.new(original_msg)
modified_hash = SHA256.new(modified_msg)

# 4. Create a digital signature using the private key
private_key = RSA.import_key(priv_key)
signature = pkcs1_15.new(private_key).sign(original_hash)

# 5. Verify the signature using the public key
public_key = RSA.import_key(pub_key)

try:
    pkcs1_15.new(public_key).verify(modified_hash, signature)
    print("Valid signature")
except (ValueError, TypeError):
    print("Invalid signature")
