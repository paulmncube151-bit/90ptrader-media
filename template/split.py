"""Split-screen Reels, and ego chat Reels when the file says "kind":"chat", and true story Reels ("kind":"story").
  python3 template/split.py weeks/split-example.json out.mp4   (add --stills for a check sheet at /tmp/split.jpg)"""
import sys,json,subprocess,shutil
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from playwright.sync_api import sync_playwright
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H));import music
D=json.loads(Path(sys.argv[1]).read_text());T=Path('/tmp/split');T.mkdir(exist_ok=True)
with sync_playwright() as p:
    ch=shutil.which('google-chrome') or shutil.which('chromium');b=p.chromium.launch(executable_path=ch);pg=b.new_page(viewport=dict(width=1080,height=1920));pg.goto((H/(D.get('kind','split')+'.html')).as_uri());L=pg.evaluate('d=>setup(d)',D)
    if '--stills' in sys.argv:
        ts=D['check'];[(pg.evaluate(f'draw({t})'),pg.screenshot(path=str(T/f'{i:02d}.jpg'),type='jpeg',quality=85)) for i,t in enumerate(ts)];print('too wide:',pg.evaluate('window.over||0'))
        subprocess.run(['ffmpeg','-loglevel','error','-y','-start_number','0','-i',str(T/'%02d.jpg'),'-frames:v','1','-vf',f'scale=480:-1,tile=4x{-(-len(ts)//4)}:padding=8','/tmp/split.jpg'],check=True);sys.exit()
    v=T/'v.mp4';ff=subprocess.Popen(f'ffmpeg -loglevel error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {v}'.split(),stdin=subprocess.PIPE)
    for f in range(round(L*30)): pg.evaluate(f'draw({f/30})');ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
    ff.stdin.close();assert ff.wait()==0;b.close()
music.render(T/'a.wav',L,[],D.get('music','dark'));sr,a=wavfile.read(T/'a.wav');a=a/32768*.8
if 'mute' in D:   # music drops out, for example after a crash
    q=np.arange(len(a))/sr;m0,m1=D['mute'];a=a*(1-.93*np.clip(np.minimum((q-m0)/.06,(m1-q)/.8),0,1))[:,None]
for i,t in enumerate(D['hits'] if 'hits' in D else sorted({l[1] for q in D['panels'] for l in q['losses']})):   # falling "lost it" tone, bigger each time
    u=np.arange(int(.45*sr))/sr;w=np.sin(2*np.pi*(520*u-420*u**2))*np.exp(-u*7)*np.minimum(1,u*300)*(.16+.03*i)+np.sin(2*np.pi*95*u)*np.exp(-u*12)*.22
    k=int(t*sr);w=w[:len(a)-k];a[k:k+len(w)]+=w[:,None]
for m in D.get('msgs',[]):   # soft message pop: his is higher, the ego's is lower
    if m['t']<0 or m['who']=='sys': continue
    u=np.arange(int(.12*sr))/sr;f=(880,1320) if m['who']=='me' else (520,390);w=np.sin(2*np.pi*np.where(u<.045,f[0],f[1])*u)*np.exp(-u*32)*np.minimum(1,u*500)*.20;k=int(m['t']*sr);w=w[:len(a)-k];a[k:k+len(w)]+=w[:,None]
for i,t in enumerate(D.get('ticks',[])):   # story Reels: a button click per trade
    u=np.arange(int(.05*sr))/sr;w=np.sin(2*np.pi*(1500 if i%2 else 1900)*u)*np.exp(-u*110)*np.minimum(1,u*900)*.17;j=int(t*sr);w=w[:len(a)-j];a[j:j+len(w)]+=w[:,None]
a=np.tanh(a*1.05)*.92;wavfile.write(T/'b.wav',sr,(a*32767).astype('<i2'))
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(v),'-i',str(T/'b.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True);print(sys.argv[2],L)
