"""Backing music from real instrument samples (FluidR3_GM soundfont, MIT licence).
  apt-get install -y fluid-soundfont-gm ; pip install --break-system-packages --no-deps tinysoundfont
  music.render(path, seconds, cuts, style)  style: lofi | dark | sneaky"""
import sys,types,subprocess
sys.modules.setdefault('pyaudio',types.ModuleType('pyaudio'))
import tinysoundfont,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
# phone speakers lose most sound under 200 Hz: cut lows, lift the tune
EQ=dict(lofi='bass=g=-10:f=190,equalizer=f=1500:t=q:w=0.8:g=6,treble=g=6:f=4000',dark='bass=g=-10:f=130,equalizer=f=900:t=q:w=0.7:g=5,treble=g=-2:f=7000',sneaky='bass=g=-9:f=170,equalizer=f=1200:t=q:w=0.8:g=5,treble=g=4:f=4000')
def play(prog,notes,L,drum=False,bank=0):
    s=tinysoundfont.Synth(samplerate=SR,gain=-6);f=s.sfload(SF);ch=9 if drum else 0
    if drum: s.program_select(9,f,128,prog,True)
    else: s.program_select(0,f,bank,prog)
    ev=[]
    for t,k,v,d in notes:
        if t<L-.03: ev+=[(int(t*SR),1,k,v),(int((t+d)*SR),0,k,0)]
    ev.sort();N=int(L*SR);out=[];pos=0
    def gen(n):
        while n>0:
            m=min(n,4096);out.append(np.frombuffer(s.generate(m),dtype=np.float32).reshape(-1,2).copy());n-=m
    for i,on,k,v in ev:
        i=min(i,N);gen(i-pos);pos=i
        s.noteon(ch,k,v) if on else s.noteoff(ch,k)
    gen(N-pos);return np.concatenate(out)[:N]
def filt(x,f,kind): return sosfilt(butter(2,f,kind,fs=SR,output='sos'),x,axis=0)
def render(path,L,cuts,style):
    r=np.random.default_rng(3);h=lambda:r.uniform(-.006,.009);hv=lambda v:int(np.clip(v+r.integers(-7,8),1,127))
    N=int(L*SR);mix=np.zeros((N,2))
    if style=='lofi':      # warm electric piano, soft drums, 90 bpm
        B=60/90;sw=.58
        prog=[([57,60,64,67,71],45),([53,57,60,64,67],41),([50,57,60,65,69],38),([52,56,62,65,71],40)]
        ep=[];bass=[];mel=[];dr=[]
        for b in range(int(L/(2*B))+1):       # chord every 2 beats
            t=b*2*B;c,lo=prog[b%4]
            ep+=[(max(0,t+.012*i),k,hv(66),1.8*B) for i,k in enumerate(c)]
            bass+=[(t,lo,hv(92),B*1.1),(t+B*(1+sw),lo+(7 if b%2 else 12),hv(70),B*.35)]
        for i,(q,k) in enumerate([(1.58,76),(2,79),(3,76),(5.58,74),(6,72),(7,71),(9.58,76),(10,79),(11,84),(13.58,83),(14,79),(15,76),(17.58,76),(18,79)]): mel.append((q*B,k,hv(62),B*.8))
        for q in range(int(L/B)+1):
            t=q*B
            if q%4==0: dr+=[(t,36,100,.2),(t+B*(1+sw),36,76,.2)]
            if q%4==2: dr+=[(t+B*sw,36,70,.2)]
            if q%2==1: dr+=[(t,38,hv(74),.2),(t,37,50,.2)]
            dr+=[(t,42,hv(52),.1),(t+B*sw,42,hv(36),.1)]
        mix+=filt(play(4,ep,L),3800,'low')*.9+play(32,bass,L)*1.15+filt(play(11,mel,L),6500,'low')*1.1+filt(play(0,dr,L,True),9000,'low')*.85
        cr=np.zeros((N,1));i=r.integers(0,N,int(L*9));cr[i,0]=r.uniform(-1,1,len(i));mix+=filt(cr,(900,6000),'band')*.12
    elif style=='dark':    # piano, low strings, deep bass, half-time 120 bpm
        B=.5;roots=[45,41,38,40];th=[(57,60,64),(53,57,60),(50,53,57),(52,56,59)]
        pn=[];st=[];bs=[];dr=[]
        for b in range(int(L/2)+1):
            t=b*2.;c=th[b%4];ro=roots[b%4]
            for i,k in enumerate([c[0]+12,c[2]+12,c[1]+24,c[2]+12]): pn.append((t+i*B,k,hv(84 if i==0 else 66),1.2))
            pn.append((t,ro,72,1.9));st+=[(t,k,58,1.98) for k in c];bs+=[(t,ro-12,110,1.2),(t+1.5,ro-12,88,.4)]
            dr+=[(t,36,115,.3),(t+1.25,36,84,.3),(t+1,39,92,.3),(t+1,40,80,.3)]
            dr+=[(t+i*.25,42,hv(60 if i%2==0 else 40),.08) for i in range(8)]
            if b%2: dr+=[(t+1.75+i*.0625,42,40+i*9,.05) for i in range(4)]
        mix+=play(0,pn,L)*.95+filt(play(48,st,L),2600,'low')*.6+play(38,bs,L)*.55+play(25,dr,L,True)*.75
        T=np.arange(N)/SR
        for t,k,v,d in bs:   # clean sub under the bass
            if t<L:
                i=int(t*SR);u=T[:N-i];f=440*2**((k-69)/12)*2 if k<33 else 440*2**((k-69)/12);mix[i:]+=(np.sin(2*np.pi*f*u)*np.exp(-u*2.6)*np.minimum(1,u*150)*.10*v/110)[:,None]
    else:                  # plucked strings and bassoon, tiptoe comedy, 90 bpm
        B=60/90;pz=[];bn=[];gl=[];dr=[];ro=[45,45,38,40]
        for b in range(int(L/(2*B))+1):
            t=b*2*B;k=ro[b%4];c={45:(57,60,64),38:(57,62,65),40:(56,59,64)}[k]
            pz+=[(t,k,104,.3),(t+B,k+7 if k!=45 else 40,96,.3)]
            for o in(.5,1.5): pz+=[(t+o*B,n,hv(74),.2) for n in c]
        m=[(0,69),(.5,72),(1,76),(1.5,75),(2,76),(3,72),(4,74),(4.5,77),(5,81),(6,80),(6.5,76),(7,71),(8,69),(8.5,72),(9,76),(9.5,75),(10,76),(11,81),(12,77),(12.5,74),(13,71),(14,68),(14.5,71),(15,69),(16,69),(16.5,72),(17,76),(17.5,75)]
        bn=[(q*B,k-12,hv(88),B*.32) for q,k in m];gl=[(q*B,k,hv(80),.2) for q,k in m]
        for q in range(int(L/B)+1): dr+=[(q*B,36 if q%2==0 else 37,hv(70),.1),((q+.5)*B,70,hv(52),.1),((q+.75)*B,70,hv(34),.1)]
        mix+=play(45,pz,L)*1.1+play(70,bn,L)*.6+play(45,gl,L)*.8+play(0,dr,L,True)*.6
    d=np.zeros_like(mix)     # small room
    for ms,g in((23,.16),(41,.12),(67,.09),(97,.06),(139,.04)):
        n=int(ms*SR/1000);d[n:]+=filt(mix[:-n,::-1],3500,'low')*g
    mix=filt(mix+d,30,'high');n=int(.12*SR);mix[-n:]*=np.linspace(1,0,n)[:,None]
    mix/=np.abs(mix).max();raw=str(path)+'.raw.wav';wavfile.write(raw,SR,(mix*30000).astype('<i2'))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',raw,'-af',EQ[style]+',acompressor=threshold=-16dB:ratio=2.5:attack=15:release=160,loudnorm=I=-15:TP=-1.5:LRA=7','-ar',str(SR),str(path)],check=True)
    import os;os.remove(raw)
