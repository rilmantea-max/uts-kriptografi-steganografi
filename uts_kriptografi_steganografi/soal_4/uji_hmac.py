
import hmac
import hashlib

# Kunci rahasia contoh untuk praktikum
kunci = b"kunci-rahasia-kampus-2026"

# Pesan akademik dummy
pesan_asli = b"DATA AKADEMIK KAMPUS"

# Membuat kode autentikasi HMAC-SHA-256
kode_hmac = hmac.new(
    kunci,
    pesan_asli,
    hashlib.sha256
).hexdigest()

print("=== PENGUJIAN HMAC-SHA-256 ===")
print("Pesan asli :", pesan_asli.decode())
print("HMAC       :", kode_hmac)

# Verifikasi pesan asli
verifikasi_asli = hmac.compare_digest(
    kode_hmac,
    hmac.new(kunci, pesan_asli, hashlib.sha256).hexdigest()
)

print("\nPengujian pesan asli:")
print("Status     :", "VALID" if verifikasi_asli else "TIDAK VALID")

# Simulasi perubahan pesan
pesan_diubah = b"DATA AKADEMIK PALSU"

hmac_pesan_diubah = hmac.new(
    kunci,
    pesan_diubah,
    hashlib.sha256
).hexdigest()

verifikasi_perubahan = hmac.compare_digest(
    kode_hmac,
    hmac_pesan_diubah
)

print("\nPengujian pesan yang diubah:")
print("Pesan      :", pesan_diubah.decode())
print("Status     :", "VALID" if verifikasi_perubahan else "TIDAK VALID")
