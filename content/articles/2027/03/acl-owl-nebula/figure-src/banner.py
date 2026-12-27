"""Banner 1200x630 and thumbnail 600x600 from Bob's photo; the banner adds Rosse's drawing with black and white swapped."""
from PIL import Image, ImageOps, ImageDraw, ImageFilter
ph = Image.open('m_97-equ-20240225-44m.jpg').convert('RGB')
ph.crop((241, 203, 661, 623)).resize((600, 600), Image.LANCZOS).save('thumbnail.webp', quality=90)
b = Image.new('RGB', (1200, 630), (0, 0, 0)); b.paste(ph.crop((233, 184, 691, 642)).resize((630, 630), Image.LANCZOS), (570, 0))
r = ImageOps.autocontrast(ImageOps.invert(Image.open('m_97-rosse.jpg').convert('L')), cutoff=(30, .3)).crop((43, 5, 349, 311)).resize((630, 630), Image.LANCZOS)
m = Image.new('L', (630, 630), 0); d = ImageDraw.Draw(m); d.rectangle((40, 40, 555, 590), fill=255); m = m.filter(ImageFilter.GaussianBlur(28))
b.paste(r.convert('RGB'), (0, 0), m); 
b.save('banner.webp', quality=90); b.save('banner.png')
