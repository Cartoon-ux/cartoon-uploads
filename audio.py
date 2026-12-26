import numpy as np, soundfile as sf, tinysoundfont, math, subprocess
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from eng import Scene; from story import *
SR=44100; rng=np.random.default_rng(3)
OFF={};S={};o=0
for n in SC: S[n]=Scene(n); OFF[n]=o; o+=S[n].dur
TOT=o; NS=int(TOT*SR)+SR//2
def bp(x,lo,hi,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
# ------------ music
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def p(n):
    a=1 if '#' in n else -1 if 'b' in n else 0; return NN[n[0]]+a+12*(int(n[-1])+1)
def mel(s):
    out=[];t=0
    for w in s.replace('|',' ').split():
        n,d=w.split(':'); d=float(d)
        if n!='r': out.append((t,d,p(n)))
        t+=d
    return out,t
TH=mel("G4:1 C5:1 E5:1.5 D5:.5 | C5:1 A4:1 C5:2 | F5:1 E5:.5 D5:.5 C5:1 A4:1 | B4:1 D5:1 G4:2 | G4:1 C5:1 E5:1.5 F5:.5 | E5:1 C5:1 A4:2 | F5:1 E5:.5 D5:.5 B4:1 D5:1 | C5:3 r:1")
THC=['C','Am','F','G','C','Am','Dm','C']
BO=mel("C5:.5 E5:.5 G5:.5 E5:.5 A5:.5 G5:.5 r:1 | C5:.5 E5:.5 G5:.5 E5:.5 D5:1 r:1 | F5:.5 A5:.5 C6:.5 A5:.5 G5:.5 E5:.5 r:1 | D5:.5 E5:.5 F5:.5 B4:.5 C5:1 r:1 | E5:.5 r:.5 E5:.5 F5:.5 G5:1 C5:1 | A5:.5 r:.5 A5:.5 G5:.5 F5:1 D5:1 | G5:.5 F5:.5 E5:.5 D5:.5 C5:.5 D5:.5 E5:.5 F5:.5 | G5:.5 r:.5 B4:.5 r:.5 C5:1 r:1")
BOC=['C','G','F','C','C','F','G','C']
SN=mel("A4:.5 r:.5 C5:.5 r:.5 E5:.5 D#5:.5 E5:.5 r:.5 | D5:.5 r:.5 F5:.5 r:.5 A4:1 r:1 | B4:.5 r:.5 D5:.5 r:.5 G#4:.5 A4:.5 B4:.5 r:.5 | C5:.5 B4:.5 A4:.5 r:.5 E4:1 r:1 | A4:.5 r:.5 C5:.5 r:.5 E5:.5 F5:.5 E5:.5 r:.5 | F5:.5 r:.5 D5:.5 r:.5 A5:1 r:1 | G#5:.5 r:.5 E5:.5 r:.5 D5:.5 C5:.5 B4:.5 r:.5 | A4:.5 r:.5 E4:.5 r:.5 A4:1 r:1")
SNC=['Am','Dm','E','Am','Am','Dm','E','Am']
CHM=mel("A4:.5 B4:.5 C5:.5 D5:.5 E5:.5 E5:.5 E5:1 | F5:.5 E5:.5 D5:.5 F5:.5 E5:1 C5:1 | D5:.5 C5:.5 B4:.5 D5:.5 C5:.5 B4:.5 A4:.5 C5:.5 | B4:.5 G#4:.5 B4:.5 D5:.5 E5:2 | A5:.5 G5:.5 F5:.5 E5:.5 F5:.5 E5:.5 D5:.5 C5:.5 | D5:.5 E5:.5 F5:.5 D5:.5 E5:1 A4:1 | B4:.5 C5:.5 D5:.5 E5:.5 G#4:.5 A4:.5 B4:.5 C5:.5 | A4:1 E5:1 A5:1 r:1")
CHC=['Am','F','Dm','E','Am','Dm','E','Am']
def ch(c):
    r=p(c[0]+'3'); return [r,r+(3 if 'm' in c else 4),r+7]
def third(k): sc=[0,2,4,5,7,9,11]; o,d=divmod(k,12); return next((o*12+(sc+[12,14])[sc.index(d)+2] for _ in [0] if d in sc),k+4)
def song(style,dur):
    """The day's song: 'song:<passes>:<voices>' always fits its scene exactly. t=Toby, e=Echo in harmony, a=everybody, g=guitar, d=drums"""
    _,ps,vs=style.split(':'); ps=int(ps); b=dur*.985/(32*ps); N=[]; add=lambda t,d,i,k,v:N.append((t,d,i,k,v))
    for q in range(ps):
        t0=q*32*b
        for t,d,k in TH[0]:
            T=t0+t*b;D=d*b*.96
            if 't' in vs: add(T,D,53,k,96); add(T,D,73,k+12,30)
            if 'e' in vs: add(T,D,54,third(k)+(12 if third(k)<67 else 0),74); add(T,D,53,third(k),60)
            if 'a' in vs: add(T,D,52,k,92); add(T,D,52,k-12,80); add(T,D,52,third(k),70); add(T,D*.6,21,k,50); add(T,D*.5,13,k+12,46)
        for n,c in enumerate(THC):
            c3=ch(c)
            for x in range(8):
                T=t0+(n*4+x/2)*b; add(T,b,24 if 'g' in vs else 46,c3[[0,1,2,1,0,2,1,2][x]]+(12 if x%2 else 0),52)
            add(t0+n*4*b,3.8*b,49,c3[0],38); add(t0+n*4*b,3.8*b,49,c3[2],36)
            if 'd' in vs:
                for x in range(4): T=t0+(n*4+x)*b; add(T,b*.5,32,c3[0 if x%2==0 else 2]-12,88); add(T,.1,'d',36 if x%2==0 else 39,76); add(T,.1,'d',54,46); add(T+b/2,.1,'d',54,34)
    return N
def bars(style,dur):
    if style[:4]=='song': return song(style,dur)
    N=[]; add=lambda t,d,i,k,v:N.append((t,d,i,k,v))
    M,C,bpm={'lull':(TH,THC,76),'warm':(TH,THC,84),'fan':(TH,THC,112),'bounce':(BO,BOC,118),'sneak':(SN,SNC,104),'chase':(CHM,CHC,168),'dance':(TH,THC,150),'storm':(SN,SNC,66),'dream':(TH,THC,68)}[style]
    b=60/bpm; t0=0; lp=0
    while t0<dur:
        for (t,d,k) in M[0]:
            T=t0+t*b;D=d*b
            if style=='lull': add(T,D*1.5,8 if lp%2==0 else 10,k+12,70); (add(T,D,73,k,52) if lp%2 else 0)
            elif style=='dream': add(T,D*1.1,73 if lp%2==0 else 68,k+(12 if lp%2==0 else 0),66); add(T,D*1.5,46,k+12,40)
            elif style=='warm': add(T,D*1.3,0,k,66); (add(T,D,48,k,46) if lp%2 else 0)
            elif style=='fan': add(T,D*.95,60,k,86); add(T,D*.95,48,k+12,72); add(T,D,9,k+12,54)
            elif style=='bounce': add(T,D*.7,[71,73,12][lp%3],k,72 if lp%3<2 else 88)
            elif style=='sneak': add(T,D*.6,45,k,88); add(T,D*.6,70,k-12,64)
            elif style=='chase': add(T,D*.8,48 if lp%2 else 13,k,84); add(T,D*.7,45,k,80)
            elif style=='dance': add(T,D*.9,[21,110,73][lp%3],k+(12 if lp%3==2 else 0),80); add(T,D*.5,13,k+12,58)
        for i,c in enumerate(C):
            c3=ch(c)
            for beat in range(4):
                T=t0+(i*4+beat)*b
                if style in('lull','dream'):
                    if beat==0: [add(T,4*b,49,x+(0 if style=='lull' else 0),44) for x in c3]; add(T,4*b,49,c3[0]-12,46)
                    add(T,b*2,46,c3[beat%3]+12,50); add(T+b/2,b*2,46,c3[(beat+1)%3]+12,42)
                elif style=='warm':
                    if beat==0: [add(T,4*b,49,x,46) for x in c3]; add(T,3.8*b,0,c3[0]-12,56)
                    add(T,b,0,c3[beat%3],46); add(T+b/2,b,0,c3[(beat+1)%3]+12*(beat%2),40)
                elif style=='fan':
                    if beat==0: [add(T,4*b,48,x,66) for x in c3]; add(T,4*b,58,c3[0]-12,66)
                    if beat in(0,3): add(T,b,47,c3[0]-12,74)
                    add(T,b*.5,46,c3[beat%3]+24,54)
                elif style=='bounce':
                    if beat%2==0: add(T,b*.5,58,c3[0 if beat==0 else 2]-12-(12 if beat else 0),64); add(T,b*.7,32,c3[0 if beat==0 else 2]-12,74)
                    else: [add(T,b*.3,45,x+12,62) for x in c3]; add(T,.1,'d',76 if beat==1 else 77,48)
                elif style=='sneak':
                    if beat%2==0: add(T,b*.5,32,c3[0 if beat==0 else 2]-12,80)
                    else: [add(T,b*.2,45,x,50) for x in c3]
                    add(T+b/2,.1,'d',42,24)
                elif style=='chase':
                    add(T,b*.4,32,c3[0]-12,88); add(T+b/2,b*.3,45,c3[2],62); add(T,.1,'d',36 if beat%2==0 else 38,74 if beat%2==0 else 54); add(T+b/2,.1,'d',42,44)
                    if beat==0: [add(T,b*3.6,48,x,52) for x in c3]
                elif style=='dance':
                    add(T,b*.5,32,c3[0 if beat%2==0 else 2]-12,86); [add(T+b/2,b*.3,24,x+12,60) for x in c3]
                    add(T,.1,'d',36 if beat%2==0 else 39,72); add(T,.1,'d',54,46); add(T+b/2,.1,'d',54,34)
                    if beat==0: [add(T,b*3.6,48,x,42) for x in c3]
                elif style=='storm':
                    if beat==0: [add(T,4*b,44,x-12,70) for x in c3]; add(T,4*b,43,c3[0]-24+12,72); add(T,b,47,c3[0]-12,88)
                    if beat==2: add(T,b*.5,47,c3[0]-12,66); add(T+b*.5,b*.5,47,c3[0]-12,58)
        t0+=M[1]*b; lp+=1
    return N
def render(style,dur,fi=.4,fo=1.4):
    N=bars(style,dur); sy=tinysoundfont.Synth(samplerate=SR); fid=sy.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
    insts=sorted({n[2] for n in N if n[2]!='d'}); chn={}; c=0
    for i in insts:
        if c==9: c+=1
        sy.program_select(c,fid,0,i); chn[i]=c; c+=1
    sy.program_select(9,fid,128,0,True); chn['d']=9
    ev=[]
    for t,d,i,k,v in N:
        if t>=dur: continue
        h=abs(float(rng.normal(0,.006))); ev.append((t+h,1,chn[i],k,v)); ev.append((t+h+max(.05,d),0,chn[i],k,0))
    ev.sort(key=lambda e:(e[0],e[1])); out=np.zeros((int(dur*SR),2),np.float32); pos=0
    def gen(to):
        nonlocal pos
        while pos<to:
            m=min(to-pos,16384); out[pos:pos+m]=np.frombuffer(bytes(sy.generate(m)),np.float32).reshape(-1,2)[:m]; pos+=m
    for t,on,cc,k,v in ev:
        gen(min(len(out),int(t*SR))); 
        if pos>=len(out): break
        sy.noteon(cc,k,int(v)) if on else sy.noteoff(cc,k)
    gen(len(out)); n=len(out); rm=np.sqrt((out**2).mean())+1e-6; out*=.075/rm
    e=np.ones(n); a=int(fi*SR); b=int(min(fo,dur/3)*SR); e[:a]=np.linspace(0,1,a); e[-b:]*=np.linspace(1,0,b)**1.3; return out*e[:,None]
exec(open(EP+'_audio.py').read())
CUES.append(('sub',0,'END','dance',1.0))
mus=np.zeros((NS,2),np.float32)
def put(bus,x,t,g=1.,pan=0.):
    i=int(t*SR); 
    if x.ndim==1: x=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(bus)-i); 
    if n>0: bus[i:i+n]+=x[:n]*g
for n,a,b,st,g in CUES:
    A=S[n].T(a);B=S[n].T(b); put(mus,render(st,B-A+.6),OFF[n]+A,g)
# ------------ sfx
T=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:rng.standard_normal(int(d*SR))
def norm(x,g=.5): return x/(abs(x).max()+1e-9)*g
def thunder(d=3.2,g=.95):
    t=T(d); e=np.exp(-t*1.3)*(1-np.exp(-t*60)); m=np.interp(t,np.linspace(0,d,int(d*9)),.35+.65*rng.random(int(d*9)))
    x=bp(nz(d),30,220)*e*m*3+bp(nz(d),200,1400)*np.exp(-t*7)*1.0+np.sin(2*np.pi*(48*t-4*t*t))*np.exp(-t*2)*.5; return norm(np.tanh(x*1.4),g)
def whoosh(d=.6,lo=300,hi=2500,g=.35):
    t=T(d); x=bp(nz(d),lo,hi)*np.sin(np.pi*t/d)**2; return norm(x,g)
def tone(f0,f1,d,g=.4,h=(1,.3,.1),dec=0,vib=0):
    t=T(d); f=f0*(f1/f0)**(t/d); ph=2*np.pi*np.cumsum(f)/SR+vib*np.sin(2*np.pi*7*t); x=sum(a*np.sin((i+1)*ph) for i,a in enumerate(h)); e=np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)*np.exp(-t*dec); return norm(x*e,g)
def pop(): return tone(300,900,.09,.5,dec=12)
def boing():
    t=T(.8); f=160+90*np.exp(-t*3)*np.sin(2*np.pi*9*t); return norm(np.sin(2*np.pi*np.cumsum(f)/SR+1.5*np.sin(4*np.pi*np.cumsum(f)/SR))*np.exp(-t*4.5),.45)
def plip(): return np.concatenate([tone(700,1700,.06,.4),tone(1100,2200,.05,.2,dec=20)])
def splash(d=1.1,g=.6): t=T(d); return norm(bp(nz(d),400,6000)*np.exp(-t*4.5)*(1-np.exp(-t*90)),g)
def thud(g=.8): t=T(.4); return norm(np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*13)+bp(nz(.4),100,900)*np.exp(-t*30)*.5,g)
def clang(): t=T(1.1); return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,q in((410,5),(873,6),(1390,8),(2210,11),(3110,14)))+bp(nz(1.1),1000,6000)*np.exp(-t*60),.5)
def chime(n=7,g=.3):
    x=np.zeros(int(1.8*SR)); 
    for i in range(n): k=[0,4,7,12,16,19,24,28][i%8]; f=1046*2**(k/12); y=T(.9); y=np.sin(2*np.pi*f*y)*np.exp(-y*5); j=int(i*.075*SR); x[j:j+len(y)]+=y
    return norm(x,g)
def rainl(d,g=.13,fi=1.,fo=1.5):
    x=np.stack([bp(nz(d),700,9000),bp(nz(d),700,9000)],1); t=T(d); e=np.minimum(1,t/fi)*np.minimum(1,np.maximum(0,d-t)/fo); x=x*e[:,None]; return x/ (np.sqrt((x**2).mean())+1e-9)*g*.5
def wind(d,g=.1):
    t=T(d); m=.55+.45*np.sin(2*np.pi*.17*t+1)*np.sin(2*np.pi*.07*t); x=bp(nz(d),150,900)*m; e=np.minimum(1,t/1)*np.minimum(1,(d-t)/1); return norm(x*e,g)
def crickets(d,g=.03):
    t=T(d); x=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*(np.sin(2*np.pi*.9*t)>.2); return norm(bp(x,3000,6000)*np.minimum(1,t/1)*np.minimum(1,(d-t)/1),g)
def birds(d,g=.07):
    x=np.zeros(int(d*SR)); tt=.4
    while tt<d-1:
        f=2300+1500*rng.random()
        for k in range(rng.integers(2,5)):
            y=tone(f,f*(1.25 if k%2 else .85),.09,1,(1,)); j=int((tt+k*.12)*SR); 
            if j+len(y)<len(x): x[j:j+len(y)]+=y*(.4+.6*rng.random())
        tt+=1.3+2.6*rng.random()
    return x*g
def quack():
    t=T(.2); f=330-120*t/.2; x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); return norm(bp(x,700,2300)*np.sin(np.pi*t/.2)**.5,.3)
def steps(d,rate,g=.09):
    x=np.zeros(int(d*SR)+SR); 
    for i in range(int(d*rate)):
        y=thud(1)[:int(.11*SR)]*np.linspace(1,0,int(.11*SR)); y=y*.6+norm(bp(nz(.11)[:len(y)],800,3000)*np.linspace(1,0,len(y))**4,.5); j=int((i/rate+rng.random()*.01)*SR); x[j:j+len(y)]+=y*(.8+.3*rng.random())
    return x*g
def motor(d,g=.12): t=T(d); return norm(bp(np.sign(np.sin(2*np.pi*55*t+np.sin(2*np.pi*8*t)*.8))+.3*nz(d),60,700)*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.5),g)
def creak(): return norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(90+60*np.sin(2*np.pi*1.7*T(.7)))/SR)),500,2500)*np.sin(np.pi*T(.7)/.7),.22)
sfx=np.zeros((NS,2),np.float32)
def fx(n,m,x,g=1.,pan=0.): put(sfx,x,OFF[n]+S[n].T(m),g,pan)
def rng_(n,a,b): return S[n].T(b)-S[n].T(a)
effects()
for m in('pop','pop+.4'): fx('sub',m,pop())
for m in('tap+.35','again+.65'): fx('sub',m,pop(),1.3); fx('sub',m,chime(6),.7)
for m in('bell+.35','again+1.95'): fx('sub',m,norm(sum(np.sin(2*np.pi*f*T(1.6))*np.exp(-T(1.6)*q) for f,q in((1568,3),(3136,5),(4186,7)))*(.6+.4*np.sin(2*np.pi*11*T(1.6))),.45))
# ------------ voices
vo=np.zeros((NS,2),np.float32); wet=np.zeros((NS,2),np.float32)
ir=np.stack([nz(2.2)*np.exp(-T(2.2)*2.8) for _ in(0,1)],1); ir=bp(ir,120,3500); ir/=np.sqrt((ir**2).sum(0))
ir2=ir[:int(.5*SR)]*np.exp(-T(.5)*7)[:,None]; ir2/=np.sqrt((ir2**2).sum(0))
PAN={'mayor':.12,'toby':-.08}
for n in SC:
    for a,b,w,txt,_,f in S[n].lines:
        x,sr=sf.read(f); x=resample_poly(x,147,80); e=np.ones(len(x)); e[:200]=np.linspace(0,1,200); e[-900:]=np.linspace(1,0,900); x=x*e
        g={'nar':1.0,'puff':.95,'owl':.9,'thun':1.05}.get(w,1.); x=bp(x,70,None)
        put(vo,x,OFF[n]+a,g,PAN.get(w,0))
        if w=='echo':
            for z in(1,2,3): put(wet,x,OFF[n]+a+.27*z,[0,.34,.17,.08][z],(-.3,.3)[z%2])
        if w=='thun':
            big='_big' in f; r=np.stack([fftconvolve(x,ir[:,k]) for k in(0,1)],1); put(wet,r,OFF[n]+a,.38 if big else .10)
            if big: y=resample_poly(x,2,1); put(vo,y,OFF[n]+a+.02,.35)
        elif n=='s06' : r=np.stack([fftconvolve(x,ir2[:,k]) for k in(0,1)],1); put(wet,r,OFF[n]+a,.12)
V=vo+wet; env=np.abs(V).max(1); hop=441; k=len(env)//hop; en=env[:k*hop].reshape(k,hop).max(1); en=(en>.02).astype(float)
en=np.convolve(en,np.ones(30)/30,'same'); en=np.minimum(1,en*1.6); en=np.convolve(en,np.ones(12)/12,'same'); d=np.interp(np.arange(NS),np.arange(k)*hop+hop/2,en)
mix=V*1.0+mus*(1.05*(1-.62*d))[:,None]+sfx*(.62*(1-.3*d))[:,None]
mix=np.tanh(mix*1.05)
fe=np.ones(NS); q=int(1.6*SR); e0=int(TOT*SR); fe[e0-q:e0]=np.linspace(1,0,q); fe[e0:]=0; mix*=fe[:,None]; mix=mix[:e0]
sf.write(f'aud/{TAG}.wav',mix,SR,subtype='PCM_16'); print('total',TOT,'peak',abs(mix).max())
print('voice rms',np.sqrt((V[env>.02]**2).mean()),'music rms',np.sqrt((mus**2).mean()))
