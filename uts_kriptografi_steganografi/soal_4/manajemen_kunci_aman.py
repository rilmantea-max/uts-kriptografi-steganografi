
import os
import json
import secrets
from pathlib import Path

# Folder penyimpanan kunci
folder = Path("keys")
folder.mkdir(exist_ok=True)

# Membuat kunci baru secara acak (256 bit)
kunci = secrets.token_bytes(32)

# Menyimpan kunci dalam file khusus
file_kunci = folder / "kunci_rahasia.bin"
file_kunci.write_bytes(kunci)

# Membatasi akses file untuk pemilik pada sistem yang mendukung
try:
    os.chmod(file_kunci, 0o600)
except OSError:
    pass

print("=== MANAJEMEN KUNCI ===")
print("Panjang kunci :", len(kunci), "byte")
print("Lokasi kunci  :", file_kunci)
print("Status        : Kunci berhasil dibuat dan disimpan")

# Simulasi rotasi kunci
kunci_baru = secrets.token_bytes(32)

file_kunci_baru = folder / "kunci_baru.bin"
file_kunci_baru.write_bytes(kunci_baru)

print("\n=== ROTASI KUNCI ===")
print("Kunci lama    : Tersimpan")
print("Kunci baru    : Berhasil dibuat")
print("Panjang baru  :", len(kunci_baru), "byte")
print("Status        : Rotasi kunci berhasil disimulasikan")
