
from collections import Counter

ciphertext = "NAFP UCKDQBCC UAYEOK"

huruf = [
    karakter for karakter in ciphertext
    if karakter.isalpha()
]

frekuensi = Counter(huruf)

print("=== ANALISIS FREKUENSI HURUF ===")
print("Ciphertext:", ciphertext)
print("Jumlah huruf:", len(huruf))
print("\nFrekuensi setiap huruf:")

total_huruf = len(huruf)

for karakter, jumlah in sorted(frekuensi.items()):
    persentase = (jumlah / total_huruf) * 100
    print(f"{karakter}: {jumlah} kali ({persentase:.2f}%)")