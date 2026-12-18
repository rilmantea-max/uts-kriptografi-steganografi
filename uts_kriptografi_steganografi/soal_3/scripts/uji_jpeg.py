from PIL import Image

# Membuka gambar stego
gambar = Image.open("Images/stego_lsb.png").convert("RGB")

# Menyimpan ulang dalam format JPEG
gambar.save("Images/stego_jpeg.jpg", quality=95)

print("=== PENGUJIAN JPEG ===")
print("Gambar asal : Images/stego_lsb.png")
print("Gambar baru : Images/stego_jpeg.jpg")
print("Kualitas    : 95")
print("Status      : Berhasil disimpan")