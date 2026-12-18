
from PIL import Image

gambar = Image.open("Images/stego_resize.png").convert("RGB")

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

hasil = bytes(pesan).decode("utf-8")

print("=== EKSTRAKSI PESAN LSB ===")
print("Pesan hasil ekstraksi:", hasil)
print("Status: Berhasil")
