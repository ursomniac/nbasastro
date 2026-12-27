"""Our Owl and Ring photos at one true scale. Same telescope and processing; both images are 0.665 arcsec per pixel
(checked: Owl body 278 x 265 px = 185 x 176 arcsec, published inner shell 182 x 168; Ring 136 px = 90 arcsec, published 88).
Each is cropped to the same width in light-years, using 2,640 ly (Owl) and 2,580 ly (Ring)."""
from nbas_style import *; from PIL import Image; import numpy as np
c = use(); W = 4.6; fig = plt.figure(figsize=(7.2, 4.1))
for i, (f, xy, ly, t) in enumerate((('m_97-equ-20240225-44m.jpg', (451, 413), 2640, 'The Owl, M 97'), ('ring.webp', (443, 447), 2580, 'The Ring, M 57'))):
    k = ly*np.radians(.665/3600); h = W/2/k; im = np.asarray(Image.open(f).convert('RGB'))
    ax = fig.add_axes([.005+i*.4985, .02, .4915, .4915*7.2/4.1]); ax.imshow(im, extent=[-xy[0]*k, (900-xy[0])*k, -(900-xy[1])*k, xy[1]*k], interpolation='lanczos')
    ax.set_xlim(-W/2, W/2); ax.set_ylim(-W/2, W/2); ax.axis('off')
    ax.plot([1.0, 2.0], [-2.05, -2.05], color='white', lw=2); ax.text(1.5, -1.99, '1 light-year', color='white', ha='center', va='bottom', fontsize=9.5)
    fig.text(.25+i*.4985, .945, t, ha='center', va='center', color=c['strong'], fontweight='bold')
save(fig, 'fig-owl-ring')
