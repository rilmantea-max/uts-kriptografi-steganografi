
from PIL import Image

def hitung_chi_square(nama_file):
    gambar = Image.open(nama_file).convert("RGB")

    print("\nFile:", nama_file)

    for kanal, nama_kanal in enumerate(["Red", "Green", "Blue"]):
        piksel = list(gambar.get_flattened_data())
        nilai = [p[kanal] for p in piksel]

        frekuensi = [0] * 256

        for angka in nilai:
            frekuensi[angka] += 1

        chi_square = 0

        for i in range(0, 256, 2):
            genap = frekuensi[i]
            ganjil = frekuensi[i + 1]
            total = genap + ganjil

            if total > 0:
                harapan = total / 2
                chi_square += (
                    (genap - harapan) ** 2 / harapan
                    + (ganjil - harapan) ** 2 / harapan
                )

        print(nama_kanal, "Chi-Square:", round(chi_square, 4))


print("=== ANALISIS CHI-SQUARE ===")

hitung_chi_square("Images/cover_rgb.png")
hitung_chi_square("Images/stego_lsb.png")
