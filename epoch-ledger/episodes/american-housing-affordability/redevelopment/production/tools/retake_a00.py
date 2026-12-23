"""After the queue: the opening's first master segment once more, with the source tag of 9.10 s on one line (it covered the upper edge of the
middle household's sign), and the opening's phone copy made again from the finished master segments. Resumes."""
import os,sys,json,subprocess,time
os.environ['FILM_TAKE']='_d'; os.environ.setdefault('FILM_DRAW_WORKERS','4')
P='/dev/shm/w/code/epoch-ledger/episodes/american-housing-affordability/redevelopment/production/'; sys.path.insert(0,P+'tools')
import assemble_final as A, numpy as np
F=A.F; PR=F.OUT+'/progress.json'; SEG='EP006_master_1440p_a_00_f00000-01655.mkv'
assert 9.10 in F.tags.ONE_LINE
d=json.load(open(PR)); sup=d.setdefault('superseded',{})
if 'a second take' not in sup:
    sup['a second take']={'why':'source tag at 9.10 s on one line','segments':{SEG:d['segments'].pop(SEG)},'parts':{'a':d['parts']['a']}}
    json.dump(d,open(PR+'.tmp','w'),indent=1); os.replace(PR+'.tmp',PR)
part=next(p for p in F.PARTS if p[0]=='a'); segs=F.segments_of(part); rev=F.OUT+'/EP006_review_1080p_a.mp4'
if SEG not in d['segments']:
    F.chunks=lambda:[c for c in A.ALL if c[0]<segs[0][3]]            # only the pieces of the first segment are read
    assert os.path.exists(rev) and 'a' in d['parts']                  # so the phone copy is not begun here
    F.run(['a'])
d=json.load(open(PR)); assert SEG in d['segments'] and d['segments'][SEG]['vault'].endswith('master_1440p_d/'+SEG),'segment'
if not d['parts']['a']['vault'].startswith(F.VR):
    out=rev+'.part.mp4'; enc=F.review_encoder(out,0,6626,'The Epoch Ledger, Episode 006: Why buying a house in America got so hard, %s, phone review copy'%part[3]); n=0; fb=F.W*F.H*3
    for s in segs:
        r=d['segments'][F.seg_name(s)]; tmp='/dev/shm/w/tmp/'+F.seg_name(s)
        subprocess.run([sys.executable,P+'tools/vault.py','restore',r['vault'],tmp],check=True,capture_output=True)
        assert F.sha256(tmp)==r['sha256']
        dec=subprocess.Popen(['ffmpeg','-v','error','-i',tmp,'-vf',A.TRUE,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); k=0
        while True:
            b=dec.stdout.read(fb)
            if len(b)<fb: break
            enc.stdin.write(b); k+=1
        assert dec.wait()==0 and k==s[3]-s[2],(k,s); n+=k; os.remove(tmp); F.say('phone copy: frame',n)
    enc.stdin.close(); assert enc.wait()==0 and n==6626
    info=F.check_video(out,6626,1920,1080); info['sha256']=F.sha256(out); assert info['bytes']<90e6
    os.makedirs(F.OUT+'/superseded',exist_ok=True); os.replace(rev,F.OUT+'/superseded/'+os.path.basename(rev)); os.replace(out,rev)
    F.vault_put(rev,F.VR+'/'+os.path.basename(rev),'EP006 phone review copy, %s'%part[3],{'frames':[0,6625]}); info['vault']=F.VR+'/'+os.path.basename(rev)
    d['parts']['a']=info; json.dump(d,open(PR+'.tmp','w'),indent=1); os.replace(PR+'.tmp',PR)
F.say('RETAKE DONE')
