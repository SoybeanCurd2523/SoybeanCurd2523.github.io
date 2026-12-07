"""Make og-image.png, the picture shown when the page link is shared
(LinkedIn, KakaoTalk, Slack). Run from the repo root:

    python3 tools/make_og_image.py
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG, TEXT, MUTED, ACCENT = "#fbfaf6", "#1d1b18", "#67625a", "#9b1c1c"
FONT_DIR = "/usr/share/fonts/opentype/noto/"
bold = ImageFont.truetype(FONT_DIR + "NotoSerifCJK-SemiBold.ttc", 92)
body = ImageFont.truetype(FONT_DIR + "NotoSerifCJK-Regular.ttc", 38)
small = ImageFont.truetype(FONT_DIR + "NotoSerifCJK-Regular.ttc", 28)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
x = 96

d.rectangle([x, 150, x + 120, 156], fill=ACCENT)
d.text((x, 180), "Jehyeon Park", font=bold, fill=TEXT)
d.text((x, 318), "Robotics control engineer", font=body, fill=TEXT)
d.text((x, 370), "Real-time nonlinear MPC on robot hardware", font=body, fill=MUTED)
d.text((x, 460), "M.S., Gwangju Institute of Science and Technology (GIST)", font=small, fill=MUTED)
d.text((x, 506), "soybeancurd2523.github.io", font=small, fill=ACCENT)

img.save("og-image.png", optimize=True)
print("wrote og-image.png")
