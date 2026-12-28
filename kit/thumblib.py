"""Thumbnails: one picture for the whole story, only the part number differs.
Story thumb.py:  from thumblib import *; f=base('bg_red'); put(...); save(f,'LINE ONE','LINE TWO',GOLD)"""
import os;os.environ.setdefault('EP','1')
import art2,art,asyncio,cv2,numpy as np
from art import *
import comp
from comp import put
from PIL import Image,ImageFont
def _fit(t,mx=1000,top=230):
    s=top
    while ImageFont.truetype(art.KIT+'/Bangers.ttf',s).getlength(t)+5*len(t)>mx-60: s-=2
    return s
def base(b,s=1.05): f=np.zeros((1920,1080,3),np.uint8);put(f,b,540,960,s);return f
def save(f,a,b,c2,parts=3):
    L={'ttl':(1080,560,T(540,210,a,_fit(a),PAPER,INK,34,ls=4)+T(540,440,b,_fit(b),c2,INK,38,ls=5))}
    for i in range(1,parts+1): L[f'k{i}']=(520,250,G(6,6,1,stamp(f'PART {i}',RED,500).replace('font-size="190"','font-size="170"')))
    art.LAY.update(L);asyncio.run(main(list(L)))
    put(f,'ttl',540,470,1,-3)
    for i in range(1,parts+1):
        g=f.copy();put(g,f'k{i}',540,1650,1.3,-4)
        Image.fromarray(cv2.multiply(g,comp.GR,scale=1/255)).save(f'Thumb_{i}.jpg',quality=92,subsampling=0)
