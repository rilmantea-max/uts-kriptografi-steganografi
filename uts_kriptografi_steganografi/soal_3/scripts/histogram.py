
from PIL import Image
import matplotlib.pyplot as plt

# Membaca gambar asli dan gambar stego
cover = Image.open("Images/cover_rgb.png").convert("RGB")
stego = Image.open("Images/stego_lsb.png").convert("RGB")

# Membuat grafik histogram
plt.figure(figsize=(12, 6))

plt.hist(list(cover.getchannel("R").getdata()),
         bins=256, alpha=0.5, label="Cover - Red")

plt.hist(list(stego.getchannel("R").getdata()),
         bins=256, alpha=0.5, label="Stego - Red")

plt.title("Perbandingan Histogram Kanal Merah")
plt.xlabel("Nilai Piksel")
plt.ylabel("Frekuensi")
plt.legend()
plt.tight_layout()

# Menyimpan grafik
plt.savefig("Images/histogram_perbandingan.png")
plt.show()

print("=== ANALISIS HISTOGRAM ===")
print("Grafik berhasil disimpan:")
print("Images/histogram_perbandingan.png")
