# draws images/alphabet.jpg
import json, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

places = json.load(open("places.json"))
W, H, CAP, GAP = 300, 360, 54, 10
im = Image.new("RGB", (7 * W + 8 * GAP, 4 * (H + CAP) + 30))
pen, small = ImageDraw.Draw(im), ImageFont.truetype(sys.argv[1], 17)
for i, n in enumerate(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + ["O3", "period"]):
    photo = cv2.imread(f"letters/{n}.jpg").astype(np.float32)
    cut = cv2.imread(f"letters/{n}-cut.png", 0).astype(np.float32)[..., None] / 255
    grey = photo.mean(2, keepdims=True)
    night = (photo * .8 + grey * .2) * .42
    fine = grey - cv2.GaussianBlur(grey[..., 0], (0, 0), 14)[..., None]
    lit = np.clip(236 + fine * .35, 150, 252)
    tile = cv2.resize(np.clip(night * (1 - cut) + lit * cut, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA)
    x, y = GAP + i % 7 * (W + GAP), GAP + i // 7 * (H + CAP)
    im.paste(Image.fromarray(tile[..., ::-1]), (x, y))
    for k, line in enumerate(places[n]["place"].lower().rsplit(", ", 1)):
        pen.text((x + W / 2, y + H + 13 + k * 18), line, font=small, fill=(225, 225, 220), anchor="mm")
im.save("images/alphabet.jpg", quality=88)
