
from PIL import Image

# Membaca gambar RGB
gambar = Image.open("Images/cover_rgb.png").convert("RGB")

# Pesan yang akan disembunyikan
pesan = "DATA AKADEMIK KAMPUS"

# Mengubah pesan menjadi biner
data = ''.join(format(ord(huruf), '08b') for huruf in pesan)

# Menambahkan penanda akhir pesan
data += '00000000'

# Mengambil seluruh nilai piksel
piksel = list(gambar.getdata())

# Memeriksa kapasitas gambar
if len(data) > len(piksel) * 3:
    raise ValueError("Pesan terlalu panjang untuk gambar!")

hasil = []
indeks = 0

for r, g, b in piksel:
    kanal = [r, g, b]

    for i in range(3):
        if indeks < len(data):
            kanal[i] = (kanal[i] & 254) | int(data[indeks])
            indeks += 1

    hasil.append(tuple(kanal))

# Membuat gambar stego
gambar_hasil = Image.new("RGB", gambar.size)
gambar_hasil.putdata(hasil)
gambar_hasil.save("Images/stego_lsb.png")

print("=== PENYISIPAN PESAN LSB ===")
print("Pesan asli    :", pesan)
print("Jumlah bit    :", len(data))
print("Ukuran gambar :", gambar.size)
print("File hasil    : Images/stego_lsb.png")
print("Status        : Berhasil")
