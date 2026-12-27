from nbas_style import *; from PIL import Image
c = use(); im = Image.open('m_97-equ-20240225-44m.jpg').convert('RGB').crop((210, 180, 690, 660)); fig = plt.figure(figsize=(5, 5)); ax = fig.add_axes([0, 0, 1, 1])
ax.imshow(im, interpolation='lanczos'); ax.axis('off'); ax.set_xlim(0, 480); ax.set_ylim(480, 0)
def tag(xy, t, txt, ha): ax.annotate(t, xy=xy, xytext=txt, color='white', ha=ha, va='center', arrowprops=dict(arrowstyle='-', color='white', lw=1.1, shrinkA=3, shrinkB=0))
tag((173, 230), 'Eye', (45, 165), 'center'); tag((278, 212), 'Eye', (420, 150), 'center')
tag((241, 241), 'Central star', (75, 345), 'center'); tag((175, 452), 'A star, in focus', (290, 440), 'left')
tag((353, 280), 'Soft edge', (420, 345), 'center')
save(fig, 'fig-owl-labeled')
