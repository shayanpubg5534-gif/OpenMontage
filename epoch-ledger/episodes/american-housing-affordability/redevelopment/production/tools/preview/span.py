"""span.py scene F0 F1 OUT.mkv W H JOBS : a stretch of a scene as the film would show it (captions, tags), in JOBS processes"""
import sys, subprocess, os, importlib
if sys.argv[1]=='-c':
    sc,a,b,out,W,H=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6]),int(sys.argv[7])
    sys.path[:0]=['street','opening','ch1','.']
    import numpy as np, common
    m=importlib.import_module(sc); w=importlib.import_module('world'); fin=w.overlays(m.TAG); S=m.Scene(W,H)
    e=common.Encoder(out,W,H,30,crf=12,preset='medium' if H>1080 else 'veryfast')
    for f in range(a,b+1): e.write(np.ascontiguousarray(fin(S.frame(f),f)))
    print(a,b,e.close()); sys.exit()
sc,a,b,out,W,H,J=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5],sys.argv[6],int(sys.argv[7])
n=b-a+1; P=[]; L=[]
for i in range(J):
    s,e=a+n*i//J,a+n*(i+1)//J-1; o='%s.%d.mp4'%(out,i); L.append(o)
    P.append(subprocess.Popen([sys.executable,__file__,'-c',sc,str(s),str(e),o,W,H],stderr=open(o+'.err','w')))
assert all(p.wait()==0 for p in P), 'failed'
open(out+'.txt','w').write(''.join("file '%s'\n"%o for o in L))
env=dict(os.environ); env.pop('LD_LIBRARY_PATH',None)
subprocess.run(['ffmpeg','-v','error','-f','concat','-safe','0','-i',out+'.txt','-c','copy','-y',out],check=True,env=env)
print('done',out)
