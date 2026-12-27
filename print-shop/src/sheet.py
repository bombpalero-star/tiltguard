"""Contact sheet of the renders."""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(R, "..", "unwritten-tribes", "assets", "Montserrat800.ttf")
N = ["Saulė", "Žaltys", "Rasa", "Kopos", "Raštai", "Vėtrungė", "Sodas", "Eglė", "Skrynelė", "Žalčių raktinė", "Žirgeliai"]
s = 600; im = Image.new("RGB", (4*s, 3*s), (52, 30, 24)); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, 30)
for i, n in enumerate(N):
    x, y = i % 4*s, i//4*s; im.paste(Image.open(f"{R}/renders/{i+1:02d}.jpg").resize((s, s), Image.LANCZOS), (x, y))
    d.text((x+26, y+22), f"{i+1:02d}  {n}", font=f, fill=(240, 225, 205) if i == 0 else (90, 40, 30))
d.text((3*s+60, 2*s+190), "BALTIŠKI RAŠTAI\n3D SPAUSDINIMUI", font=ImageFont.truetype(F, 46), fill=(240, 225, 205), spacing=16)
d.text((3*s+60, 2*s+330), "11 originalių modelių\n25 STL, be atramų", font=f, fill=(215, 160, 110), spacing=10)
im.save(f"{R}/renders/kolekcija.jpg", quality=90)
