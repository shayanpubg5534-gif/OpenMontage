#!/usr/bin/env python3
"""A finished file too large for one chat attachment (400 MiB each), as numbered pieces of its own bytes.

    python3 scripts/parts.py FILE OUTDIR [--count 5]      FILE.001 ... , JOIN_ON_ANDROID.md, NAME_join.html, PARTS.json

The pieces are cuts of the file, nothing is encoded: joined in order they are the original, which the SHA-256 proves. The
page joins them in the phone's own browser (nothing is sent anywhere); the note gives the one-line way in Termux.
"""
import hashlib
import json
import os
import sys

LIMIT = 400 * 1024 * 1024
PAGE = r"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Join the film</title>
<style>body{font:18px/1.45 system-ui,sans-serif;margin:0;padding:22px;max-width:40rem;background:#0d1520;color:#f0ead8}h1{font-size:1.4rem}input,button,a.save{display:block;width:100%;box-sizing:border-box;margin:16px 0;padding:16px;font:inherit;border-radius:10px;border:0}
input{background:#1c2a3a;color:inherit}a.save{background:#2bb8bf;color:#06222a;text-align:center;font-weight:600;text-decoration:none}#log{white-space:pre-wrap;overflow-wrap:anywhere}progress{width:100%;height:18px}.bad{color:#ff9d7a}.ok{color:#8fe3a8}</style>
<h1>Join the film</h1><p>Choose all COUNT files (they end in .001 to .00COUNT). They stay on this phone.</p>
<input type="file" id="f" multiple><progress id="p" max="1" value="0"></progress><div id="log"></div><div id="s"></div>
<script>
const W=WANTED;
const K=new Uint32Array(64);{const pr=[];for(let n=2;pr.length<64;n++)if(pr.every(q=>n%q))pr.push(n);pr.forEach((q,i)=>{const c=Math.cbrt(q);K[i]=0;let lo=BigInt(Math.floor(c*2**32))-4n;while((lo+1n)**3n<=BigInt(q)<<96n)lo++;K[i]=Number(lo&0xffffffffn)})}
class Sha{constructor(){this.h=new Uint32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]);this.w=new Uint32Array(64);this.n=0;this.r=new Uint8Array(0)}
blocks(d,o,e){const w=this.w,h=this.h;let a,b,c,q,f,g,i,j;for(;o+64<=e;o+=64){for(let t=0;t<16;t++){const z=o+t*4;w[t]=d[z]<<24|d[z+1]<<16|d[z+2]<<8|d[z+3]}
for(let t=16;t<64;t++){const x=w[t-15],y=w[t-2];w[t]=(w[t-16]+((x>>>7|x<<25)^(x>>>18|x<<14)^x>>>3)+w[t-7]+((y>>>17|y<<15)^(y>>>19|y<<13)^y>>>10))|0}
a=h[0];b=h[1];c=h[2];q=h[3];f=h[4];g=h[5];i=h[6];j=h[7];for(let t=0;t<64;t++){const u=(j+((f>>>6|f<<26)^(f>>>11|f<<21)^(f>>>25|f<<7))+(f&g^~f&i)+K[t]+w[t])|0,v=(((a>>>2|a<<30)^(a>>>13|a<<19)^(a>>>22|a<<10))+(a&b^a&c^b&c))|0;j=i;i=g;g=f;f=(q+u)|0;q=c;c=b;b=a;a=(u+v)|0}
h[0]+=a;h[1]+=b;h[2]+=c;h[3]+=q;h[4]+=f;h[5]+=g;h[6]+=i;h[7]+=j}return o}
add(d){this.n+=d.length;if(this.r.length){const k=Math.min(64-this.r.length,d.length),m=new Uint8Array(this.r.length+k);m.set(this.r);m.set(d.subarray(0,k),this.r.length);d=d.subarray(k);this.r=m;if(m.length<64)return;this.blocks(m,0,64)}const o=this.blocks(d,0,d.length);this.r=d.slice(o)}
end(){const n=this.n,l=this.r.length,m=new Uint8Array(l<56?64:128);m.set(this.r);m[l]=128;const v=new DataView(m.buffer);v.setUint32(m.length-8,Math.floor(n/2**29));v.setUint32(m.length-4,(n*8)>>>0);this.blocks(m,0,m.length);return[...this.h].map(x=>x.toString(16).padStart(8,'0')).join('')}}
const L=document.getElementById('log'),P=document.getElementById('p'),S=document.getElementById('s');const say=(t,c)=>{L.innerHTML='';const e=document.createElement('p');e.textContent=t;if(c)e.className=c;L.append(e)};
document.getElementById('f').onchange=async ev=>{try{await join(ev)}catch(e){say('The phone could not read a file ('+e.message+'). Use the Termux way in JOIN_ON_ANDROID.md.','bad')}};
const join=async ev=>{S.innerHTML='';P.value=0;say('Reading …');const F=[...ev.target.files],G=[];
for(const w of W.parts){const f=F.find(x=>x.name===w.name)||F.find(x=>x.name.includes(w.name.slice(-4))&&x.size===w.bytes);if(!f)return say('Missing: '+w.name,'bad');if(f.size!==w.bytes)return say(w.name+' did not download completely ('+f.size+' of '+w.bytes+' bytes). Download it again.','bad');G.push(f)}
const all=new Sha();let done=0;for(let i=0;i<G.length;i++){const one=new Sha();for(let o=0;o<G[i].size;o+=8388608){const d=new Uint8Array(await G[i].slice(o,o+8388608).arrayBuffer());one.add(d);all.add(d);done+=d.length;P.value=done/W.bytes;say('Checking part '+(i+1)+' of '+G.length+' …')}
if(one.end()!==W.parts[i].sha256)return say(G[i].name+' is damaged. Download it again.','bad')}
const h=all.end();if(h!==W.sha256)return say('The checksum does not match: '+h,'bad');say('All parts are complete. SHA-256 '+h+' matches.','ok');
const a=document.createElement('a');a.className='save';a.download=W.file;a.href=URL.createObjectURL(new Blob(G,{type:'video/mp4'}));a.textContent='Save the film';S.append(a)};
</script></html>"""
NOTE = """# {file} on an Android phone

{count} files, `{file}.001` to `.00{count}`, are the film cut into pieces of its own bytes. Nothing was encoded again. Joined, they are
the original file: {bytes:,} bytes, SHA-256

    {sha256}

You need about {gb:.1f} GB of free space: the pieces and the joined film.

## Way 1: Termux (the most dependable)

1. Download all {count} files. They land in the phone's Download folder.
2. Install Termux (free, from f-droid.org) and open it.
3. Type this and tap Allow:

```bash
termux-setup-storage
```

4. Join them:

```bash
cd ~/storage/downloads && cat {file}.00[1-{count}]* > {file}
```

5. Check the result. It must answer `{file}: OK`:

```bash
echo "{sha256}  {file}" | sha256sum -c
```

6. In the YouTube app tap +, Upload a video, and choose `{file}`. After the upload the {count} pieces can go.

If step 5 does not say OK, one piece is incomplete or was downloaded twice. `ls -l {file}.00*` lists them. There must be {count}, with these
sizes: {sizes}. Delete a wrong one, download it again, and repeat steps 4 and 5.

## Way 2: without typing

Open `{page}` in Chrome, choose the {count} files, wait for "matches", tap "Save the film". The page works inside the phone and sends
nothing. It joined a 1.9 GB film in Chromium on a computer and the saved file was identical; it has not been tried on a phone. If saving
stops, the phone is short of space. If the page does not react, or the saved file will not play, use way 1.
"""


def main():
    a = sys.argv[1:]
    k = int(a.pop(a.index('--count') + 1)) if '--count' in a else 5
    src, out = [x for x in a if x != '--count']
    os.makedirs(out, exist_ok=True)
    size, name = os.path.getsize(src), os.path.basename(src)
    step = -(-size // k)
    assert step <= LIMIT, 'use more parts: %d bytes each' % step
    whole, parts = hashlib.sha256(), []
    with open(src, 'rb') as f:
        for i in range(k):
            h, left, p = hashlib.sha256(), min(step, size - i * step), os.path.join(out, '%s.%03d' % (name, i + 1))
            n = left
            with open(p, 'wb') as w:
                while left:
                    b = f.read(min(left, 1 << 22))
                    w.write(b)
                    h.update(b)
                    whole.update(b)
                    left -= len(b)
            parts.append({'name': os.path.basename(p), 'bytes': n, 'sha256': h.hexdigest()})
    again = hashlib.sha256()                                                    # joined again from the pieces on disk
    for q in parts:
        with open(os.path.join(out, q['name']), 'rb') as f:
            for b in iter(lambda: f.read(1 << 22), b''):
                again.update(b)
    assert again.hexdigest() == whole.hexdigest() and sum(q['bytes'] for q in parts) == size
    d = {'file': name, 'bytes': size, 'sha256': whole.hexdigest(), 'parts': parts}
    page = os.path.splitext(name)[0] + '_join.html'
    json.dump(d, open(os.path.join(out, 'PARTS.json'), 'w'), indent=1)
    open(os.path.join(out, page), 'w').write(PAGE.replace('WANTED', json.dumps(d)).replace('COUNT', str(k)))
    open(os.path.join(out, 'JOIN_ON_ANDROID.md'), 'w').write(NOTE.format(file=name, count=k, bytes=size, sha256=d['sha256'], gb=2 * size / 1e9 + 0.1, page=page,
                                                                     sizes=', '.join('{:,}'.format(q['bytes']) for q in parts)))
    print(json.dumps(d, indent=1))


if __name__ == '__main__':
    main()
