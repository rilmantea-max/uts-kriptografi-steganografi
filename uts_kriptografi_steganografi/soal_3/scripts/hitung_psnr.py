
from PIL import Image
import numpy as np
import math

# Membuka gambar asli dan stego
gambar_asli = Image.open("Images/cover_rgb.png").convert("RGB")
gambar_stego = Image.open("Images/stego_lsb.png").convert("RGB")

# Mengubah gambar menjadi array
asli = np.array(gambar_asli, dtype=np.float64)
stego = np.array(gambar_stego, dtype=np.float64)

# Menghitung Mean Squared Error
mse = np.mean((asli - stego) ** 2)

# Menghitung PSNR
if mse == 0:
    psnr = float("inf")
else:
    psnr = 10 * math.log10((255 ** 2) / mse)

print("=== HASIL PENGUKURAN PSNR ===")
print("MSE  :", mse)
print("PSNR :", psnr, "dB")
