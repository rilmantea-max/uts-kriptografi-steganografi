
import os
import hashlib

# Password contoh untuk data akademik dummy
password = b"KampusAman2026"

# Membuat salt acak sepanjang 16 byte
salt = os.urandom(16)

# Derivasi kunci menggunakan PBKDF2-HMAC-SHA256
kunci = hashlib.pbkdf2_hmac(
    "sha256",
    password,
    salt,
    600000,
    dklen=32
)

print("=== DERIVASI KUNCI PBKDF2 ===")
print("Password       :", password.decode())
print("Salt (hex)     :", salt.hex())
print("Panjang salt   :", len(salt), "byte")
print("Kunci (hex)    :", kunci.hex())
print("Panjang kunci  :", len(kunci), "byte")
print("Iterasi        : 600000")
print("Status         : Berhasil")
