
def vigenere_encrypt(plaintext, key):
    hasil = ""
    key = key.upper()
    posisi_key = 0

    for huruf in plaintext.upper():
        if huruf.isalpha():
            p = ord(huruf) - ord('A')
            k = ord(key[posisi_key % len(key)]) - ord('A')

            c = (p + k) % 26
            hasil += chr(c + ord('A'))

            posisi_key += 1
        else:
            hasil += huruf

    return hasil


def vigenere_decrypt(ciphertext, key):
    hasil = ""
    key = key.upper()
    posisi_key = 0

    for huruf in ciphertext.upper():
        if huruf.isalpha():
            c = ord(huruf) - ord('A')
            k = ord(key[posisi_key % len(key)]) - ord('A')

            p = (c - k) % 26
            hasil += chr(p + ord('A'))

            posisi_key += 1
        else:
            hasil += huruf

    return hasil


# Program utama
print("=== VIGENERE CIPHER ===")

pesan = input("Masukkan pesan: ")
kunci = input("Masukkan kata kunci: ")

if not kunci or not kunci.isalpha():
    print("Kunci harus berupa huruf A-Z dan tidak boleh kosong.")
else:
    enkripsi = vigenere_encrypt(pesan, kunci)
    dekripsi = vigenere_decrypt(enkripsi, kunci)

    print("\nPlaintext  :", pesan)
    print("Kunci      :", kunci.upper())
    print("Ciphertext :", enkripsi)
    print("Dekripsi   :", dekripsi)
