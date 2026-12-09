import sys, glob
from PIL import Image, ImageDraw
files = sorted(f for f in glob.glob(sys.argv[1] + "/*.png") if "desktop" not in f)
start, count, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
files = files[start:start + count]
W = 400; ims = [Image.open(f) for f in files]; ims = [i.resize((W, int(i.height * W / i.width))) for i in ims]
H = max(i.height for i in ims) + 30
sheet = Image.new("RGB", (W * len(ims) + 10 * (len(ims) + 1), H + 10), "white"); d = ImageDraw.Draw(sheet)
for k, (f, i) in enumerate(zip(files, ims)):
    x = 10 + k * (W + 10); sheet.paste(i, (x, 30)); d.text((x, 8), f.split("/")[-1], fill="black")
sheet.save(out)
