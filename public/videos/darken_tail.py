from PIL import Image, ImageEnhance
import numpy as np

img = Image.open("hoopoe-idle.webp").convert("RGBA")
w, h = img.size

# Brighten the darkened tail back up
bright = ImageEnhance.Brightness(img).enhance(1.6)
bright = ImageEnhance.Contrast(bright).enhance(1.2)

arr = np.zeros((h, w), dtype=np.float32)
start_y = int(h * 0.60)
arr[start_y:, :] = np.linspace(0.0, 1.0, h - start_y)[:, None]
mask = Image.fromarray((arr * 255).astype(np.uint8), mode="L")

out = Image.composite(bright, img, mask)
out.save("hoopoe-idle.webp", "WEBP", lossless=True)
print("Done")
