import subprocess,sys,numpy as np
p,off=sys.argv[1],int(sys.argv[2]); w,h=192,108
raw=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',p,'-vf','scale=%d:%d,format=gray'%(w,h),'-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,h,w)[:, 10:82].astype(np.float32)
d=np.abs(a[1:]-a[:-1]).mean((1,2))
med=np.array([np.median(d[max(0,i-8):i+9]) for i in range(len(d))])
cut=[i+1 for i in range(len(d)) if d[i]>9 and d[i]>6*med[i]+3]
print(p, 'cuts', len(cut))
for x,y in zip(cut,cut[1:]):
    if y-x<=24: print('  DOUBLE frames %d-%d (n=%d) film f%d t=%.2f  d=%.1f/%.1f'%(x,y-1,y-x,off+x,(off+x)/30,d[x-1],d[y-1]))
print('  cuts at', ' '.join('%d'%c for c in cut))
