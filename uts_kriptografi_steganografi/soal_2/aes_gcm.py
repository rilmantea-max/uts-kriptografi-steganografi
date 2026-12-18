
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Membuat kunci AES 256-bit secara acak
key = AESGCM.generate_key(bit_length=256)

# Membuat objek AES-GCM
aesgcm = AESGCM(key)

# Membuat nonce acak 12 byte
nonce = os.urandom(12)

# Pesan asli
plaintext = b"DATA AKADEMIK KAMPUS"

print("=== PENGUJIAN AES-256-GCM ===")

# Proses enkripsi
ciphertext = aesgcm.encrypt(nonce, plaintext, None)

print("Pesan asli :", plaintext.decode())
print("Ciphertext :", ciphertext.hex())
print("Nonce      :", nonce.hex())

# Proses dekripsi
decrypted = aesgcm.decrypt(nonce, ciphertext, None)

print("Dekripsi   :", decrypted.decode())

# Verifikasi
if decrypted == plaintext:
    print("Status     : BERHASIL")
else:
    print("Status     : GAGAL")
