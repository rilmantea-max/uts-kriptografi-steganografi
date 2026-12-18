from PIL import Image

gambar = Image.open("Images/stego_lsb.png").convert("RGB")

ukuran_baru = (gambar.width // 2, gambar.height // 2)

gambar_resize = gambar.resize(ukuran_baru)

gambar_resize.save("Images/stego_resize.png")

print("=== PENGUJIAN RESIZE ===")
print("Ukuran awal :", gambar.size)
print("Ukuran baru :", ukuran_baru)
print("File hasil  : Images/stego_resize.png")
print("Status      : Berhasil disimpan")