from PIL import Image, ImageDraw
import imageio.v2 as imageio
import numpy as np, math

W, H, FPS, SECONDS = 1280, 720, 30, 3
video = imageio.get_writer("ball2.mp4", fps=FPS)

for i in range(FPS * SECONDS):
    t = i / (FPS * SECONDS - 1)
    e = (1 - math.cos(math.pi * t)) / 2          # easing: slow, fast, slow
    img = Image.new("RGB", (W, H), "#0E181B")
    draw = ImageDraw.Draw(img)
    x = 100 + e * (W - 200)
    y = H - 140 - abs(math.sin(t * 3 * math.pi)) * 300   # bounce
    r = 40
    draw.ellipse((x - r, y - r, x + r, y + r), fill="#FF8D60")
    grey = int(230 * t)                            # title fades in
    draw.text((W / 2, 80), "Hello, video!", fill=(grey, grey, grey), anchor="mm", font_size=64)
    video.append_data(np.array(img))

video.close()
