from PIL import Image

gambar = Image.open("Images/stego_jpeg.jpg").convert("RGB")

pesan = []
byte_data = 0
jumlah_bit = 0

for r, g, b in gambar.get_flattened_data():
    for kanal in (r, g, b):
        byte_data = (byte_data << 1) | (kanal & 1)
        jumlah_bit += 1

        if jumlah_bit == 8:
            if byte_data == 0:
                break

            pesan.append(byte_data)
            byte_data = 0
            jumlah_bit = 0
    else:
        continue
    break

try:
    hasil = bytes(pesan).decode("utf-8")
except UnicodeDecodeError:
    hasil = "Pesan tidak dapat dibaca dengan benar."

print("=== PENGUJIAN EKSTRAKSI JPEG ===")
print("Hasil ekstraksi:", hasil)

if hasil == "DATA AKADEMIK KAMPUS":
    print("Status: Pesan berhasil dipulihkan")
else:
    print("Status: Pesan rusak atau tidak dapat dipulihkan")