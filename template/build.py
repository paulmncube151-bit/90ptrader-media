"""Build Reels from a week file.
  python3 template/build.py weeks/2027-01-04.json --stills   -> one JPG per scene + sheet.jpg to check
  python3 template/build.py weeks/2027-01-04.json            -> finished MP4s with sound
  add --only 3 to build one Reel. Output goes to <week>/ next to weeks/.
  Sound: "music" per Reel, default "dark" (the author's choice). Setup lines are at the top of music.py."""
import sys,json,subprocess,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parent));import music
H=Path(__file__).resolve().parent;wk=Path(sys.argv[1]);D=json.loads(wk.read_text());out=H.parent/wk.stem;out.mkdir(exist_ok=True)
stills='--stills' in sys.argv;only=int(sys.argv[sys.argv.index('--only')+1]) if '--only' in sys.argv else None
tmp=Path('/tmp/reels');tmp.mkdir(exist_ok=True)
ch=next((x for x in(shutil.which('google-chrome'),shutil.which('chromium')) if x),None);sheet=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=ch) if ch else p.chromium.launch();pg=b.new_page(viewport=dict(width=1080,height=1920));pg.goto((H/'reel.html').as_uri())
    for n,R in enumerate(D['reels'],1):
        if only and n!=only: continue
        L=pg.evaluate('s=>setup(s)',R['scenes']);o=pg.evaluate('overflow()')
        if o: print(f'REEL {n}: text too long in scene(s) {o}')
        t=0;cuts=[]
        for s in R['scenes']: cuts.append(t);t+=s['secs']
        if stills:
            for i,s in enumerate(R['scenes']):
                pg.evaluate(f"draw({cuts[i]+s['secs']*.85})");f=tmp/f'{n}_{i}.jpg';pg.screenshot(path=str(f),type='jpeg',quality=80);sheet.append(f)
            continue
        v=tmp/'v.mp4';ff=subprocess.Popen(f'ffmpeg -loglevel error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {v}'.split(),stdin=subprocess.PIPE)
        for f in range(round(L*30)): pg.evaluate(f'draw({f/30})');ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0
        music.render(tmp/'a.wav',L,cuts,R.get('music','dark'));dst=out/f"{n}-{R['slug']}.mp4"
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(v),'-i',str(tmp/'a.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dst)],check=True);print(dst,f'{L}s')
    b.close()
if stills:
    for i,f in enumerate(sheet): shutil.copy(f,tmp/f's{i:03d}.jpg')
    rows=-(-len(sheet)//8);subprocess.run(['ffmpeg','-loglevel','error','-y','-start_number','0','-i',str(tmp/'s%03d.jpg'),'-frames:v','1','-vf',f'scale=280:-1,tile=8x{rows}:padding=6',str(tmp/'sheet.jpg')],check=True);print(tmp/'sheet.jpg')
