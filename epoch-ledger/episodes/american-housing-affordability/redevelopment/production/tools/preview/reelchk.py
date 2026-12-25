import subprocess, numpy as np
from PIL import Image
R='/dev/shm/w/fd/EP006_before_after_1440p.mp4'; F='/dev/shm/w/filmC/film.mp4'
P=[('gate',21016,21244),('lock',14811,15152),('single',17734,18184),('walk',1630,1725),('lamp',235,300),('clock',17120,17355)]
def au(p,s,d): 
    r=subprocess.run(['ffmpeg','-v','error','-ss','%.5f'%s,'-t','%.5f'%d,'-i',p,'-vn','-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(r,'<i2').astype(float)
A=au(R,0,200); print('reel samples',len(A)/48000)
v=subprocess.run(['ffmpeg','-v','error','-i',R,'-vf','scale=320:180','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
V=np.frombuffer(v,'u1').reshape(-1,180,320); print('decoded',len(V),'black',[i for i in range(len(V)) if V[i].mean()<3][:10])
t=0; sheet=[]
for k,a,b in P:
    n=b-a+1; fa=au(F,a/30,n/30)
    fv=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','%.5f'%(a/30-1/90),'-i',F,'-frames:v',str(n),'-vf','scale=320:180','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,'u1').reshape(-1,180,320)
    for j,w in ((1,'before'),(2,'after')):
        f0=t+36+(j-1)*n; s=int(round(f0/30*48000)); seg=A[s:s+len(fa)]
        best=None
        m=min(len(seg),len(fa)); x=fa[6000:m-6000]
        for lag in range(-2400,2401,24):
            y=seg[6000+lag:6000+lag+len(x)]
            if len(y)<len(x): continue
            c=(x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1); 
            if best is None or c>best[0]: best=(c,lag)
        d=np.abs(V[f0:f0+n].astype(int)-fv.astype(int))[:,:150].mean((1,2))
        # caption band agreement: bottom strip
        cb=np.abs(V[f0:f0+n,150:172,110:210].astype(int)-fv[:,150:172,110:210].astype(int)).mean((1,2))
        print(k,w,'frames',f0,f0+n-1,'audio corr %.4f lag %.1f ms'%(best[0],best[1]/48),'pic diff mean %.2f max %.2f'%(d.mean(),d.max()),'caption diff med %.1f'%np.median(cb))
        sheet.append((f0+n//5,f0+n//2,f0+n-8))
    t+=36+2*n
sel='+'.join('eq(n,%d)'%i for q in sheet for i in q)
subprocess.run(['ffmpeg','-v','error','-y','-i',R,'-vf',"select='%s',scale=560:-2,tile=6x6"%sel,'-frames:v','1','-vsync','0','-q:v','4','/dev/shm/w/fd/v_reel.jpg'])
