"""pairs.py K : one 'after' frame at 1440p as the film would show it. K = t:kind"""
import sys; sys.path[:0]=['.','opening','street','ch1','b']
import numpy as np, common, captions, tags
from PIL import Image
t,kind=float(sys.argv[1]),sys.argv[2]; f=int(round(t*30)); W,H=2560,1440
captions.LAST,captions._P,captions.READABLE,tags.READABLE=1e9,None,True,True
if kind=='a':
    import section_a; im=section_a.Film(W,H).frame(f)
elif kind=='b':
    import section_b; im=section_b.Film(W,H).frame(f); tags.TAGS=list(tags.TAGS)+[q for q in section_b.TAGS if q not in tags.TAGS]; tags.GRADE.update({k:v for k,v in section_b.GRADE.items() if k not in tags.GRADE})
else:
    import importlib, world; m=importlib.import_module(kind); S=m.Scene(W,H); fin=world.overlays(m.TAG); im=S.frame(f) if hasattr(S,'frame') else S.at(f/30.)
im=np.ascontiguousarray(np.asarray(im)[...,:3]).copy()
im=fin(im,f) if kind.startswith('s_') else captions.draw(tags.draw(im,f/30.),f/30.,52)
Image.fromarray(im).resize((1280,720),Image.LANCZOS).save('/dev/shm/w/prev/pa_%07.2f.png'%t); print('ok',t)
