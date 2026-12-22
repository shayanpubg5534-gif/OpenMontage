#!/usr/bin/env python3
"""check_overlap.py street/s_X.py [PART]: settled boards and cards that the source label or the caption covers.

Boards are recorded, not drawn, twice a second; the label and caption are drawn and measured. Run from production/."""
import sys, runpy, collections; sys.path.insert(0,'street')
import world, tags, captions, numpy as np
R=[]
def rec(self,cx,cy,w_,h_,lines,**k):
    d=k.get('d',9.0); o=k.get('out')
    if k.get('a',1)>0.5 and d>0.55 and not (o is not None and o>0): R.append((cx-w_/2,cy-h_/2,cx+w_/2,cy+h_/2,lines[0][0]))
world.World.board=rec; world.World.print=rec
skip=lambda *a,**k:None
for n in ('hills','sky','tree','house','fence','done'):
    if hasattr(world.World,n): setattr(world.World,n,skip)
world.Actor.draw=lambda self,wd,t,z=0.0,**k:(k.get('po') or self.pose(t))
def main(S,F0,F1,TAG):
    fin=world.overlays(TAG); sc=S(192,108); hit=collections.OrderedDict(); bad=0
    g=np.full((540,960,3),128,np.uint8)
    for f in range(F0,F1+1,15):
        R.clear()
        try: sc.frame(f)
        except Exception as e: bad+=1; err=repr(e)
        if not R: continue
        a=np.abs(fin(g.copy(),f)[...,:3].astype(int)-128).max(2)>12
        for reg,m in (('label',a[:200]),('caption',a[400:])):
            ys,xs=np.nonzero(m)
            if len(ys)<50: continue
            o=0 if reg=='label' else 400
            x0,x1,y0,y1=xs.min()/960,xs.max()/960,(ys.min()+o)/540,(ys.max()+o)/540
            for q in R:
                ox=min(x1,q[2])-max(x0,q[0]); oy=min(y1,q[3])-max(y0,q[1])
                if ox>0.004 and oy>0.006: hit.setdefault((q[4],reg),[]).append((f/30,ox,oy))
    print(sys.argv[0], 'errors',bad, err[:80] if bad else '')
    for (n,reg),v in hit.items(): print('   %s under %s: %.1f to %.1f s, up to %.0f x %.0f px at 1080p'%(n,reg,v[0][0],v[-1][0],max(q[1] for q in v)*1920,max(q[2] for q in v)*1080))
world.main=main
sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')
