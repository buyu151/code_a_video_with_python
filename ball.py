from PIL import Image, ImageDraw
import imageio.v2 as imageio
import numpy as np

W, H, FPS, SECONDS = 1280, 720, 30, 3
video = imageio.get_writer("ball.mp4", fps=FPS)

for i in range(FPS * SECONDS):
    t = i / (FPS * SECONDS - 1)                 # 0.0 at the start, 1.0 at the end
    img = Image.new("RGB", (W, H), "#0E181B")
    draw = ImageDraw.Draw(img)
    x, y, r = 100 + t * (W - 200), H / 2, 40
    draw.ellipse((x - r, y - r, x + r, y + r), fill="#FF8D60")
    video.append_data(np.array(img))

video.close()
