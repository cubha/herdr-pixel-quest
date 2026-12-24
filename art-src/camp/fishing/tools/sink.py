# The star float stood whole on the water (15 cells tall). Lower it 6 cells, cut it at the water line (row 93), move it 2 cells left to meet the line.
# Run after gear2.py, which writes the tall float-4.png.
from PIL import Image
import numpy as np
W='/mnt/d/kbridge/camp-water-20261222/'
conf=np.array(Image.open(W+'float-piece.png').convert('RGBA')); f4=np.array(Image.open('float-4.high.png').convert('RGBA'))
DY,DX=6,-2
out=conf.copy(); out[84:98,118:146]=0                              # the confirmed line stays down to row 83
for y in range(78,93-DY): out[y+DY,118+DX:146+DX]=f4[y,118:146]    # star, neck, top of the body
out[93:98,118+DX:146+DX]=f4[93:98,118:146]                         # ripples and reflection as they were
Image.fromarray(out).save('float-4.png')
