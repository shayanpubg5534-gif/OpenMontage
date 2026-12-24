"""ospan.py F0 F1 OUT.mp4 W H JOBS : a stretch of the opening / chapter 1 as the film would show it (captions, tags)"""
import sys, subprocess, os
if sys.argv[1]=='-c':
    a,b,out,W,H=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),int(sys.argv[6])
    sys.path[:0]=['.','opening','street','ch1']
    import numpy as np, common, section_a, captions, tags
    captions.LAST,captions._P,captions.READABLE,tags.READABLE=1e9,None,True,True
    F=section_a.Film(W,H); e=common.Encoder(out,W,H,30,crf=12,preset='medium')
    for f in range(a,b+1):
        e.write(np.ascontiguousarray(captions.draw(tags.draw(np.ascontiguousarray(np.asarray(F.frame(f))[...,:3]).copy(),f/30.),f/30.,52)))
    print(a,b,e.close()); sys.exit()
a,b,out,W,H,J=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5],int(sys.argv[6])
n=b-a+1; P=[]; L=[]
for i in range(J):
    s,e=a+n*i//J,a+n*(i+1)//J-1; o='%s.%d.mp4'%(out,i); L.append(o)
    P.append(subprocess.Popen([sys.executable,__file__,'-c',str(s),str(e),o,W,H],stderr=open(o+'.err','w')))
assert all(p.wait()==0 for p in P), 'failed'
open(out+'.txt','w').write(''.join("file '%s'\n"%o for o in L))
env=dict(os.environ); env.pop('LD_LIBRARY_PATH',None)
subprocess.run(['ffmpeg','-v','error','-f','concat','-safe','0','-i',out+'.txt','-c','copy','-y',out],check=True,env=env)
print('done',out)
