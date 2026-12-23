from PIL import Image

# Load your right-facing transparent idle hoopoe
bird = Image.open("hoopoe-idle.webp").convert("RGBA")

# 16:9 canvas on pure white (#FFFFFF)
canvas_w, canvas_h = 1920, 1080
canvas = Image.new("RGBA", (canvas_w, canvas_h), (255, 255, 255, 255))

# Scale the bird down nicely so it has plenty of room to fly across the frame
target_h = int(canvas_h * 0.48)  # ~520px tall; adjust 0.40–0.60 if you want smaller/bigger
ratio = target_h / bird.height
target_w = int(bird.width * ratio)
bird_resized = bird.resize((target_w, target_h), Image.Resampling.LANCZOS)

# Place on the far left side, slightly lower vertically so it has headroom to leap upward
x = int(canvas_w * 0.08)
y = int((canvas_h - target_h) * 0.72)

# Paste using the bird's alpha channel as the mask
canvas.paste(bird_resized, (x, y), bird_resized)

# Save as solid RGB PNG
canvas.convert("RGB").save("hoopoe-start-frame.png")
print("Saved hoopoe-start-frame.png (1920x1080)")
