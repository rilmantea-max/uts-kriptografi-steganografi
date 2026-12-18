


from PIL import Image

# Membuka gambar asli
gambar = Image.open("Images/Gambar.png")

# Mengubah gambar menjadi RGB
gambar_rgb = gambar.convert("RGB")

# Menyimpan gambar hasil konversi
gambar_rgb.save("Images/cover_rgb.png")

print("=== KONVERSI GAMBAR ===")
print("Format awal :", gambar.format)
print("Ukuran      :", gambar.size)
print("Mode awal   :", gambar.mode)
print("Mode baru   :", gambar_rgb.mode)
print("File hasil  : Images/cover_rgb.png")
print("Status      : Berhasil dikonversi")
