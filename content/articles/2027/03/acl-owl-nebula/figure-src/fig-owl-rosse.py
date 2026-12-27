from nbas_style import *; from PIL import Image, ImageOps; import numpy as np
c = use(); fig = plt.figure(figsize=(7.2, 2.75)); r = Image.open('m_97-rosse.jpg').convert('L')
neg = ImageOps.autocontrast(ImageOps.invert(r), cutoff=(25, .3)); box = (43, 0, 354, 311)
ph = Image.open('m_97-equ-20240225-44m.jpg').convert('RGB').crop((451-215, 413-215, 451+215, 413+215))
for i, (im, t) in enumerate(((r.crop(box), 'The drawing'), (neg.crop(box), 'Black and white swapped'), (ph, 'Our image'))):
    ax = fig.add_axes([.005+i*.3325, .02, .325, .325*7.2/2.75]); ax.imshow(im, cmap='gray', interpolation='lanczos'); ax.axis('off')
    fig.text(.1675+i*.3325, .935, t, ha='center', va='center', color=c['strong'], fontweight='bold')
save(fig, 'fig-owl-rosse')
