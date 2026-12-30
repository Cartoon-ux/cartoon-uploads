import skia, math, hashlib, numpy as np, soundfile as sf, functools, re, random
from story import *
W,H,FPS=(1080,1920,30) if VERT else (1920,1080,30)
OL=0x3A2A3F
sin,cos,pi=math.sin,math.cos,math.pi
def clamp(x,a=0.,b=1.): return a if x<a else b if x>b else x
def ease(x): x=clamp(x); return x*x*(3-2*x)
def lerp(a,b,k): return a+(b-a)*k
def back(x): x=clamp(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def mix(a,b,k):
    k=clamp(k); r=0
    for s in (16,8,0): r|=int(lerp(a>>s&255,b>>s&255,k))<<s
    return r
def h01(*a): 
    n=0
    for v in a: n=(n*374761393+int(v)*668265263+1274126177)&0xffffffff; n=((n^(n>>13))*1103515245)&0xffffffff
    return ((n^(n>>16))&0xffff)/65535
@functools.lru_cache(4096)
def F(col,a=1.0): return skia.Paint(AntiAlias=True,Color=(int(a*255)<<24)|col)
@functools.lru_cache(4096)
def K(col,w,a=1.0): return skia.Paint(AntiAlias=True,Color=(int(a*255)<<24)|col,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
@functools.lru_cache(256)
def grad(y0,y1,cols):
    return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[0xff000000|c for c in cols]))
@functools.lru_cache(256)
def glowp(x,y,r,col,a):
    return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[(int(a*255)<<24)|col,col]))
def glow(c,x,y,r,col,a=.6):
    c.save(); c.translate(x,y); c.scale(r/100,r/100); c.drawCircle(0,0,100,glowp(0,0,100,col,round(a,2))); c.restore()
def path(*seg,close=False):
    p=skia.Path()
    for s in seg:
        n=len(s)
        if s[0]=='M': p.moveTo(*s[1:])
        elif s[0]=='L': p.lineTo(*s[1:])
        elif s[0]=='Q': p.quadTo(*s[1:])
        elif s[0]=='C': p.cubicTo(*s[1:])
    if close: p.close()
    return p
def poly(pts): 
    p=skia.Path(); p.addPoly([skia.Point(*q) for q in pts],True); return p
def shp(c,p,col,o=5,oc=OL):
    c.drawPath(p,F(col)); 
    if o: c.drawPath(p,K(oc,o))
def circ(c,x,y,r,col,o=5,oc=OL): 
    c.drawCircle(x,y,r,F(col)); 
    if o: c.drawCircle(x,y,r,K(oc,o))
def ell(c,x,y,rx,ry,col,o=5,oc=OL):
    R=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry); c.drawOval(R,F(col))
    if o: c.drawOval(R,K(oc,o))
def rr(c,x,y,w,h,r,col,o=5,oc=OL):
    R=skia.Rect.MakeXYWH(x,y,w,h); c.drawRoundRect(R,r,r,F(col))
    if o: c.drawRoundRect(R,r,r,K(oc,o))
def limb(c,pts,w,col,o=10):
    p=path(('M',*pts[0]),*[('L',*q) for q in pts[1:]]); c.drawPath(p,K(OL,w+o)); c.drawPath(p,K(col,w))
def limbq(c,a,m,b,w,col,o=10):
    p=path(('M',*a),('Q',*m,*b)); c.drawPath(p,K(OL,w+o)); c.drawPath(p,K(col,w))
FONTS={}
def font(sz,name='Fredoka'):
    if (sz,name) not in FONTS:
        tf=skia.Typeface.MakeFromFile(FP[name]); FONTS[(sz,name)]=skia.Font(tf,sz)
    return FONTS[(sz,name)]
import subprocess
def _fp(*names):
    for n in names:
        o=subprocess.run(['fc-list',':family='+n,'file'],capture_output=True,text=True).stdout.split('\n')
        o=[x.split(':')[0].strip() for x in o if x.strip()]
        if o: return sorted(o,key=lambda s:('Bold' not in s or 'Italic' in s,len(s)))[0]
FP={'Fredoka':_fp('Fredoka','Baloo 2','Comic Relief','Poppins'),'Title':_fp('Lilita One','Luckiest Guy','Chewy','Baloo 2','Fredoka','Poppins')}
def text(c,s,x,y,sz,col,o=0,oc=OL,name='Fredoka',center=True):
    f=font(sz,name)
    if center: x-=f.measureText(s)/2
    b=skia.TextBlob(s,f)
    if o: c.drawTextBlob(b,x,y,K(oc,o))
    c.drawTextBlob(b,x,y,F(col))

from PIL import Image,ImageDraw,ImageFont
LFONT={'hi':'fonts/hi.ttf','pa':'fonts/pa.ttf','en':FP['Fredoka']}
@functools.lru_cache(64)
def ltext(s,sz,col,o=26,oc=0x3A2A6F):
    """Hindi and Punjabi text with correct letter joining, as a picture"""
    fp=LFONT['hi' if any(0x900<=ord(c)<0x980 for c in s) else 'pa' if any(0xA00<=ord(c)<0xA80 for c in s) else 'en']
    f=ImageFont.truetype(fp,sz,layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_axes([800])
    except Exception: pass
    b=f.getbbox(s,stroke_width=o//2); im=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+30))
    rgb=lambda c:(c>>16&255,c>>8&255,c&255); d=ImageDraw.Draw(im); at=(10-b[0],10-b[1])
    if o:  d.text((at[0],at[1]+9),s,font=f,fill=rgb(0x1C1540),stroke_width=o//2,stroke_fill=rgb(0x1C1540))
    d.text(at,s,font=f,fill=rgb(col),stroke_width=o//2,stroke_fill=rgb(oc))
    return skia.Image.fromarray(np.array(im),colorType=skia.kRGBA_8888_ColorType)
def ltitle(c,s,x,y,sz,col,k=1.,o=26,rot=0):
    im=ltext(s,sz,col,o); c.save(); c.translate(x,y); c.rotate(rot); z=max(.01,k); c.scale(z,z); c.drawImage(im,-im.width()/2,-im.height()/2,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
# ---------- timeline ----------
WS=float(open(f'ws_{TAG}.txt').read()) if os.path.exists(f'ws_{TAG}.txt') else 1.13
class Scene:
    def __init__(s,name):
        s.name=name; t=0; s.m={}; s.lines=[]
        for it in SC[name]:
            if isinstance(it,float): t+=it*WS
            elif isinstance(it,str): s.m[it]=t
            else:
                f=vofile(*it)
                a,sr=sf.read(f); n=int(sr/FPS); k=len(a)//n
                e=np.sqrt((a[:k*n].reshape(k,n)**2).mean(1)); e=np.clip(e/.17,0,1)**.7
                i=len(s.lines); s.m[f'L{i}']=t; t2=t+len(a)/sr; s.m[f'E{i}']=t2
                s.lines.append((t,t2,it[0],it[1],e,f)); t=t2
        s.dur=round(t*FPS)/FPS; s.m['END']=s.dur
    def T(s,x):
        if not isinstance(x,str): return x
        m=re.match(r'([A-Za-z]+\d*)([+-][\d.]+)?$',x); return s.m[m[1]]+float(m[2] or 0)
    def talk(s,who,t):
        for a,b,w,_,e,_ in s.lines:
            if w==who and a<=t<b:
                i=(t-a)*FPS; j=int(i); return float(e[min(j,len(e)-1)])
        return 0.
    def speaking(s,who,t): return any(w==who and a-.1<=t<b+.1 for a,b,w,*_ in s.lines)
    def tr(s,t,keys,lin=False):
        """keys [(time,value,dur)] first value initial"""
        v=keys[0][1]
        for k in keys:
            t0=s.T(k[0]); d=k[2] if len(k)>2 else 0
            if t<t0: break
            u=1 if d==0 else clamp((t-t0)/d); u=u if lin else ease(u)
            tgt=k[1]
            v=tuple(lerp(p,q,u) for p,q in zip(v,tgt)) if isinstance(tgt,tuple) else lerp(v,tgt,u)
        return v
    def st(s,t,keys):
        v=keys[0][1]
        for a,b in keys:
            if t>=s.T(a): v=b
        return v
    def since(s,t,m): return t-s.T(m)

# ---------- characters ----------
CH={
 'mina':dict(leg=62,tor=92,ws=40,wh=58,belly=0,skin=0x9C6240,hr=66,hy=62,shirt=0xFFC928,sl=0xFFC928,leg_c=0x5B3F8F,shoe=0xE5484D,arm=78),
 'toby':dict(leg=54,tor=88,ws=46,wh=52,belly=16,skin=0xFFD3B0,hr=70,hy=62,shirt=0x54B876,sl=0x54B876,leg_c=0xFFD3B0,shoe=0x3F6FB5,arm=74,shorts=0x3F6FB5),
 'gus':dict(leg=104,tor=122,ws=50,wh=48,belly=6,skin=0x8A5636,hr=64,hy=66,shirt=0xD9553F,sl=0xD9553F,leg_c=0x3F68A8,shoe=0x5C4030,arm=108),
 'mayor':dict(leg=66,tor=150,ws=52,wh=70,belly=52,skin=0xF6BE98,hr=66,hy=58,shirt=0x7A3FA0,sl=0x7A3FA0,leg_c=0x4A3A66,shoe=0x2A2230,arm=100),
 'ann':dict(leg=96,tor=116,ws=44,wh=70,belly=0,skin=0xE8AE86,hr=58,hy=60,shirt=0x2FA7A0,sl=0x2FA7A0,leg_c=0xE8AE86,shoe=0xB5446E,arm=98,dress=1,hair=0x5A3222,bun=1),
 'bob':dict(leg=100,tor=118,ws=52,wh=50,belly=14,skin=0x6E4630,hr=58,hy=62,shirt=0xF08A3C,sl=0xF08A3C,leg_c=0x5E6B7A,shoe=0x40312A,arm=100,hair=0x231A1C),
 'lee':dict(leg=92,tor=112,ws=44,wh=48,belly=0,skin=0xF3C79C,hr=57,hy=62,shirt=0x5D7FE0,sl=0x5D7FE0,leg_c=0x37404F,shoe=0xFFFFFF,arm=94,hair=0x20202C,fringe=1),
 'rosa':dict(leg=84,tor=112,ws=46,wh=78,belly=8,skin=0xB87850,hr=60,hy=60,shirt=0xE8607A,sl=0xE8607A,leg_c=0xB87850,shoe=0x6A3A8A,arm=92,dress=1,hair=0xD8D4DE,bun=1),
}
POSE={ # near hand, far hand offsets from shoulder in facing coordinates; units of arm length
 'idle':((.12,.93),(-.12,.93)),'up':((.8,-.7),(-.8,-.7)),'hips':((.12,.6),(-.05,.6)),'point':((.97,-.18),(-.12,.93)),
 'pointup':((.85,-.62),(-.12,.93)),'hold':((.72,.32),(.6,.36)),'shy':((.32,.5),(.2,.5)),'shrug':((.75,.12),(-.75,.12)),
 'face':((.42,-.45),(.12,-.45)),'open':((.85,.25),(-.55,.55)),'hug':((.85,-.05),(.75,.12)),'reach':((.92,-.35),(.85,-.25)),
 'tum':((.35,.55),(-.2,.6)),'wave':((.86,-.55),(-.12,.93)),'pedal':((.7,.4),(.62,.45)),'think':((.36,-.22),(.1,.5)),
}
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1e-3,math.hypot(dx,dy)); m=min(d,l1+l2-.5); ux,uy=dx/d,dy/d
    k=(l1*l1-l2*l2+m*m)/(2*m); h=math.sqrt(max(0,l1*l1-k*k))
    return (a[0]+ux*k-uy*h*bend,a[1]+uy*k+ux*h*bend),(a[0]+ux*m,a[1]+uy*m)
def eyes(c,x,y,gap,rx,ry,emo,t,seed,look,ic=0x3A2418,skin=None,brow=0x3A2A3F,bw=7):
    bl=(t+seed*1.7)%3.4; b=1-clamp(1-abs(bl-.09)/.09) if bl<.18 else 1
    sq={'happy':1,'sad':.9,'angry':.82,'scared':1.16,'surprised':1.22,'laugh':0,'sleepy':.4,'shy':.92}.get(emo,1)
    for s in(-1,1):
        ex=x+s*gap
        if emo in('laugh','closed') or b<.25:
            if emo=='laugh': c.drawPath(path(('M',ex-rx,y+4),('Q',ex,y-ry*1.1,ex+rx,y+4)),K(OL,7))
            else: c.drawPath(path(('M',ex-rx,y),('Q',ex,y+ry*.5,ex+rx,y)),K(OL,6))
        else:
            r=ry*b*sq; ell(c,ex,y,rx*(1.1 if sq>1.1 else 1),r,0xFFFFFF,4)
            pr=rx*(.44 if emo in('scared','surprised') else .62)
            px,py=ex+look[0]*rx*.36,y+look[1]*ry*.36
            c.drawOval(skia.Rect.MakeLTRB(px-pr,py-pr*1.15*min(1,b*1.1),px+pr,py+pr*1.15*min(1,b*1.1)),F(ic)); c.drawCircle(px-pr*.3,py-pr*.45,pr*.36,F(0xFFFFFF))
        if bw:
            a,dy={'angry':(.42,7),'sad':(-.38,-1),'scared':(-.42,-8),'surprised':(0,-13),'shy':(-.25,-2)}.get(emo,(-.06,-3))
            by=y-ry-9+dy; dxx=rx*1.0
            c.drawLine(ex-dxx,by+s*a*dxx,ex+dxx,by-s*a*dxx,K(brow,bw))
def mouth(c,x,y,w,o,emo,teeth=True):
    cv={'happy':.55,'laugh':.6,'sad':-.45,'angry':-.35,'scared':-.3,'surprised':0,'shy':.25}.get(emo,.3)
    if emo in('surprised',) and o<.25: o=.45; w*=.6
    if emo=='laugh': o=max(o,.55)
    if o<.1:
        c.drawPath(path(('M',x-w,y-cv*w*.3),('Q',x,y+cv*w*1.2,x+w,y-cv*w*.3)),K(OL,6)); return
    w2=w*(1-.22*o); oh=w*1.5*o
    top=y-cv*w*.3
    p=path(('M',x-w2,top),('Q',x,top+cv*w*.55,x+w2,top),('C',x+w2,top+oh*1.05+4,x-w2,top+oh*1.05+4,x-w2,top),close=True)
    c.drawPath(p,F(0x7A1F33)); c.save(); c.clipPath(p,True); c.drawOval(skia.Rect.MakeLTRB(x-w2*.7,top+oh*.45,x+w2*.7,top+oh*1.3),F(0xF27A86))
    if teeth and o>.3: c.drawRect(skia.Rect.MakeLTRB(x-w2,top-20,x+w2,top+cv*w*.25+oh*.14),F(0xFFFFFF))
    c.restore(); c.drawPath(p,K(OL,5))
def hair_back(c,n,C,f):
    r=C['hr']
    if n=='mina':
        for s in(-1,1): circ(c,s*56-f*6,-r*.62,33,0x2B1A22); circ(c,s*56-f*6-4,-r*.7,12,0x4A2F3C,0)
        ell(c,-f*5,-10,r+9,r+5,0x2B1A22)
    elif C.get('bun'): circ(c,-f*20,-r-20,27,C['hair']); ell(c,-f*7,-2,r+9,r+7,C['hair'])
def hair_front(c,n,C,f,t):
    r=C['hr']
    if n=='mina':
        p=path(('M',-r-3,-6),('C',-r-4,-r*1.35,r+4,-r*1.35,r+3,-6),('Q',r*.7,-r*.55,f*14,-r*.62),('Q',-r*.7,-r*.5,-r-3,-6),close=True); shp(c,p,0x2B1A22)
        for s in(-1,1): circ(c,s*46-f*6,-r*.78,8,0xE5484D,4)
    elif n=='toby':
        p=path(('M',-r-2,-4),('C',-r-14,-r*1.1,-30,-r*1.55,4,-r*1.22),('C',26,-r*1.6,r+16,-r*1.1,r+2,-4),('Q',r*.8,-r*.45,r*.45,-r*.62),('Q',r*.2,-r*.3,-6,-r*.62),('Q',-r*.4,-r*.3,-r*.6,-r*.55),('Q',-r*.85,-r*.4,-r-2,-4),close=True); shp(c,p,0xD9682B)
    elif n=='gus':
        ell(c,-r-3,-2,13,20,0xF4F1EA)
        ell(c,-f*3,-r*.62,r*1.75,17,0xE9C46A); p=path(('M',-r*.88,-r*.68),('C',-r*.9,-r*1.75,r*.9,-r*1.75,r*.88,-r*.68),close=True); shp(c,p,0xE9C46A)
        c.drawPath(path(('M',-r*.86,-r*.82),('Q',0,-r*.68,r*.86,-r*.82)),K(0xC8443A,13))
    elif n=='mayor':
        ell(c,-r-2,4,12,22,0x6B4A32)
        if C.get('cap'):
            p=path(('M',-r-2,-r*.42),('C',-r,-r*1.6,r*.4,-r*1.8,r+30,-r*.9),('Q',r+10,-r*.8,r+2,-r*.42),close=True); shp(c,p,0x9FC3EE); rr(c,-r-8,-r*.6,2*r+16,24,12,0xFFFFFF); circ(c,r+34,-r*.86+4*sin(t*9),15,0xFFFFFF)
        else:
            ell(c,-f*2,-r*.68,r*1.35,14,0x2E2440); p=path(('M',-46,-r*.75),('L',-54,-r*1.95),('Q',0,-r*2.1,54,-r*1.95),('L',46,-r*.75),('Q',0,-r*.62,-46,-r*.75),close=True); shp(c,p,0x2E2440)
            c.drawPath(path(('M',-47,-r*.98),('Q',0,-r*.86,47,-r*.98)),K(0xF2C230,15))
    else:
        h=C['hair']
        if C.get('fringe'): p=path(('M',-r-3,2),('C',-r-6,-r*1.4,r+6,-r*1.4,r+3,2),('L',r*.8,-r*.35),('L',-r*.8,-r*.35),close=True)
        else: p=path(('M',-r-3,-8),('C',-r-2,-r*1.35,r+2,-r*1.35,r+3,-8),('Q',r*.6,-r*.8,0,-r*.72),('Q',-r*.6,-r*.8,-r-3,-8),close=True)
        shp(c,p,h)
XB={}   # paint on a face, drawn under the eyes: XB[name]=fn(c,C,t)
XH={}   # extra things on a head this moment: XH[name]=fn(c,C,t,talk,emo); face centre (8,-2), clear it after use
def char(c,n,x,y,s=1.,face=1,t=0,walk=None,pose='idle',emo='happy',talk=0.,look=(0.3,0),lean=0,bob=0,sit=False,speak=False,run=0,cap=False,tears=False,bucket=0,hold=None,noarms=False,shadow=True,rainhood=False,squash=1.):
    C=CH[n]
    if cap: C=dict(C,shirt=0xBFD7F5,sl=0xBFD7F5,leg_c=C['skin'],shoe=0x9FC3EE,cap=1,dress=1)
    seed=sum(map(ord,n))%7; f=face
    L,To,A=C['leg'],C['tor'],C['arm']
    ph=walk if walk is not None else None
    bounce=(abs(sin(ph))*(10+8*run) if ph is not None else 0)+bob
    breath=sin(t*2.1+seed)*2.2
    if shadow and not sit: 
        c.save(); c.translate(x,y+4); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-62,-12,62,12),F(0x1A1030,.22)); c.restore()
    c.save(); c.translate(x,y); c.scale(s*(1 if f>=0 else -1)/math.sqrt(squash),s*squash); f=1
    if lean or run: c.rotate(lean+run*9)
    hip=-L-bounce*.6 if not sit else 0
    # legs
    if not sit:
        lw=22 if n!='mayor' else 30
        for i,sd in((1,-1),(0,1)):
            hx=sd*(C['wh']*.42)*.8
            if ph is not None:
                a=ph+i*pi; st=34+22*run; fx=hx*.4+sin(a)*st*1.0; fy=-10-max(0,cos(a))*(22+22*run)
            else: fx,fy=hx*1.15,-10
            fy=min(-10,fy) if not bob else fy-bob*.0
            if bob>14: fy-=bob*.8
            kn,ft=ik((hx*.8,hip+4),(fx,fy),L*.503,L*.503,-1)
            col=C['leg_c'] if i==0 else mix(C['leg_c'],0x201030,.18)
            limb(c,[(hx*.8,hip+4),kn,ft],lw,col)
            sx,sy=ft; bt=16 if n=='mina' else 8
            if n=='mina': limb(c,[(sx,sy-18),(sx,sy)],26,C['shoe'])
            p=path(('M',sx-17,sy+10),('L',sx-17,sy-6),('Q',sx,sy-16,sx+14,sy-7),('Q',sx+32,sy-4,sx+31,sy+10),close=True); shp(c,p,C['shoe'])
    by=hip; ty=by-To-breath*.6; wh,ws,be=C['wh'],C['ws'],C['belly']
    sh=(ws*.72,ty+20); sh2=(-ws*.72,ty+22)
    P=POSE.get(pose,POSE['idle']); hn=[P[0][0]*A,P[0][1]*A]; hf=[P[1][0]*A,P[1][1]*A]
    if pose=='idle':
        if ph is not None:
            q=.62+.5*run; hn=[sin(ph+pi)*A*q+6,A*(.82-.35*run)]; hf=[sin(ph)*A*q+6,A*(.82-.35*run)]
        elif speak:
            g=sin(t*3.1+seed)*.5+.5; hn=[lerp(.3,.62,g)*A,lerp(.62,.2,g)*A]
            if sin(t*.9+seed)>.2: hf=[-.4*A,lerp(.7,.45,1-g)*A]
    elif pose=='wave': hn[0]+=sin(t*11)*18
    elif pose=='up': hn[1]+=sin(t*10)*8; hf[1]+=cos(t*10)*8
    elif pose in('point','open','pointup') : hn[1]+=sin(t*4)*5
    elif pose=='pedal': hn[1]+=sin(t*9)*5; hf[1]-=sin(t*9)*5
    elif pose=='face': hn[0]+=sin(t*30)*1.5
    elif pose=='dance': hn=[A*.86,A*(-.12+.52*sin(t*7))]; hf=[-A*.86,A*(-.12-.52*sin(t*7))]
    aw=22 if n not in('gus','mayor') else 27
    def arm(S,hh,far):
        T=(S[0]+hh[0],S[1]+hh[1]); bend=1 if hh[0]>=-5 else -1
        if hh[1]<-A*.3: bend=-bend if not far else bend
        if far and pose in('idle','hips'): bend=1 if pose=='idle' else -1
        if pose=='hips' and not far: bend=-1
        e,hd=ik(S,T,A*.53,A*.53,bend); col=mix(C['sl'],0x201030,.16) if far else C['sl']; sk=mix(C['skin'],0x201030,.12) if far else C['skin']
        if n=='toby': limb(c,[S,e,hd],aw-3,sk); limb(c,[S,((S[0]+e[0])/2+.5,(S[1]+e[1])/2)],aw+3,col)
        else: limb(c,[S,e,hd],aw,col)
        circ(c,hd[0],hd[1],aw*.62,sk)
        return hd
    if not noarms: arm(sh2,hf,True)
    # torso
    dr=C.get('dress') or n=='mina'
    bot=by+(26 if dr else 6)
    if cap: bot=by+34
    p=path(('M',-ws*.7,ty+4),('Q',0,ty-8,ws*.7,ty+4),('C',ws+be*.8,ty+To*.35,wh+be*.9,by-To*.3,wh*.95,bot),('Q',0,bot+(10 if dr else 14),-wh*.95,bot),('C',-wh-be*.45,by-To*.3,-ws-be*.3,ty+To*.35,-ws*.7,ty+4),close=True)
    c.drawPath(p,F(C['shirt'])); c.save(); c.clipPath(p,True)
    if n=='toby':
        for k in range(4): c.drawLine(-90,ty+20+k*25,90,ty+20+k*25,K(0xF4F1DE,9))
        c.drawRect(skia.Rect.MakeLTRB(-90,by-14,90,by+30),F(C['shorts'])); c.drawLine(-90,by-14,90,by-14,K(OL,4))
    elif n=='gus':
        for k in range(-3,4): c.drawLine(k*20,ty-10,k*20,by,K(0xB23A2A,3)); 
        for k in range(6): c.drawLine(-80,ty+k*20,80,ty+k*20,K(0xB23A2A,3))
        c.drawRect(skia.Rect.MakeLTRB(-90,by-48,90,by+30),F(0x3F68A8)); rr(c,-30,by-92,64,60,8,0x3F68A8,4)
        for q in(-22,26): c.drawLine(q,by-88,q*1.15,ty,K(0x3F68A8,12))
        rr(c,-12,by-76,28,24,5,0x35598F,3)
    elif n=='mayor' and not cap:
        c.drawPath(path(('M',-8,ty),('L',26,ty),('L',34,by+20),('L',0,by+20),close=True),F(0xFFFFFF)); 
        for k in range(3): c.drawCircle(20+k*3,ty+48+k*30,5,F(0xF2C230))
        c.drawPath(path(('M',-ws,ty+8),('L',wh+be,by-20)),K(OL,34)); c.drawPath(path(('M',-ws,ty+8),('L',wh+be,by-20)),K(0xF2C230,26))
        p2=path(('M',0,ty+6),('L',-6,ty+26),('L',14,ty+18),('L',32,ty+27),('L',28,ty+5),close=True); shp(c,p2,0xE5484D,4)
    elif n=='mina':
        c.drawLine(12,ty+16,17,bot+14,K(0xD99E12,5))
        for k in range(3): circ(c,24+k,ty+36+k*26,5.5,0xE5484D,3)
        rr(c,-40,by-26,30,24,6,0xF2B70F,3)
    elif C.get('dress'):
        c.drawRect(skia.Rect.MakeLTRB(-120,by-To*.42,120,by-To*.42+12),F(mix(C['shirt'],0xFFFFFF,.55)))
    c.drawPath(path(('M',-120,ty),('L',-ws*.55,ty),('Q',-wh*.5,by-30,-wh*.4,by+60),('L',-120,by+60),close=True),F(0x201030,.13))
    c.restore(); c.drawPath(p,K(OL,5))
    if n=='mina': # collar/hood
        ell(c,-4,ty+4,42,15,0xF2B70F,4)
    # head
    r=C['hr']; hy=ty-C['hy']+6
    c.save(); c.translate(4,hy+20); c.rotate((sin(t*1.7+seed)*1.6)+(sin(t*7)*2.2*min(1,talk*2)) + (8 if emo=='sad' else 0)); c.translate(0,-20)
    hair_back(c,n,C,1)
    if n!='mina': ell(c,-r+4,4,12,15,C['skin'],4)
    ell(c,0,0,r,r*.94,C['skin'])
    c.drawPath(path(('M',-r+7,-20),('Q',-r+2,r*.75,0,r*.84),('Q',-r*.62,r*.5,-r+7,-20),close=True),F(0x3A1030,.10))
    ex=8
    for q in(-1,1): c.drawOval(skia.Rect.MakeLTRB(ex+q*34-11,17,ex+q*34+11,32),F(0xFF5A6A,.30))
    if n in XB: XB[n](c,C,t)
    brow={'mina':0x2B1A22,'toby':0xB4501C,'gus':0xF4F1EA,'mayor':0x5A3C28}.get(n,C.get('hair',OL))
    ey=-2
    eyes(c,ex,ey,23,13.5,18,emo,t,seed,look,brow=brow,bw=9 if n in('gus','mayor') else 6)
    if n=='toby':
        for q in(-1,1): c.drawCircle(ex+q*24,ey,23,F(0xCFEFFF,.22)); c.drawCircle(ex+q*24,ey,23,K(0x27406B,5))
        c.drawLine(ex-3,ey-2,ex+3,ey-2,K(0x27406B,5)); 
        for a,b in((-28,20),(-20,28),(46,24)): c.drawCircle(ex+a,b+2,2.4,F(0xD98A5A))
    if tears:
        for q in(-1,1):
            k=(t*.9+q*.25)%1; c.drawCircle(ex+q*27,ey+18+k*40,6*(1-k*.4),F(0x6EC6F5,.9))
    # nose, mouth
    big=n in('gus','mayor')
    my=36
    if n=='gus':
        mouth(c,ex+2,my+9,15,talk,emo); p=path(('M',ex,22),('C',ex+18,14,ex+44,24,ex+54,46),('C',ex+30,48,ex+14,42,ex,36),('C',ex-14,42,ex-30,48,ex-50,46),('C',ex-42,24,ex-18,14,ex,22),close=True); shp(c,p,0xF4F1EA)
    elif n=='mayor':
        mouth(c,ex+2,my+10,15,talk,emo); w=sin(t*8)*3*min(1,talk*2)
        p=path(('M',ex,22),('C',ex+20,18,ex+34,36,ex+56,14+w),('C',ex+58,42,ex+22,46,ex,32),('C',ex-22,46,ex-58,42,ex-54,14-w),('C',ex-34,36,ex-20,18,ex,22),close=True); shp(c,p,0x6B4A32)
    else: mouth(c,ex+3,my,17,talk,emo)
    nc=mix(C['skin'],0xC03030,.22)
    if big: ell(c,ex+7,17,14,12,nc,4)
    else: c.drawPath(path(('M',ex+3,12),('Q',ex+15,15,ex+5,21)),K(mix(C['skin'],0x401020,.45),5))
    hair_front(c,n,C,1,t)
    if n in XH: XH[n](c,C,t,talk,emo)
    if bucket>0:
        c.save(); c.translate(0,-(1-bucket)*300); p=path(('M',-86,30),('L',-62,-98),('L',62,-98),('L',86,30),close=True); shp(c,p,0x8FA6B8,6); c.drawLine(-82,10,82,10,K(0x6B8294,7)); c.drawPath(path(('M',-84,24),('Q',0,92,84,24)),K(0x5A6D7C,6)); c.restore()
    c.restore()
    if not noarms:
        hd=arm(sh,hn,False)
        if hold: hold(c,hd)
    c.restore()

PUFFC=[(-62,6,40),(-30,-30,46),(18,-40,50),(58,-8,42),(30,20,44),(-22,22,44),(0,0,56)]
def puff(c,x,y,s=1.,t=0,emo='happy',talk=0.,face=1,col=0xFFFFFF,look=(.2,0),sq=0,rot=0,tears=False,glowa=0,arms='idle'):
    y+=sin(t*2.3)*8*s; q=1+sin(t*2.9)*.025+sq
    if glowa: glow(c,x,y,230*s,0xFFFFFF,glowa)
    c.save(); c.translate(x,y); c.rotate(rot+sin(t*1.6)*2.5); c.scale(s*q*(1 if face>=0 else -1),s*(2-q))
    if emo=='scared': c.translate(sin(t*47)*2.5,0)
    for sd in(-1,1):
        a={'idle':(sd*108,18+sin(t*3+sd)*8),'up':(sd*104,-62+sin(t*12+sd)*10),'hug':(70+sd*20,24),'face':(sd*34+10,14)}[arms]
        if arms!='face': limbq(c,(sd*66,8),(sd*96,20),a,15,col,9)
    ink=0x4A5A86
    for a,b,r in PUFFC: c.drawCircle(a,b,r+5,F(ink))
    c.drawCircle(-98,24+sin(t*3)*3,15,F(ink)); c.drawCircle(-98,24+sin(t*3)*3,10.5,F(col))
    sh=mix(col,0x8FA9DC,.45)
    for a,b,r in PUFFC: c.drawCircle(a,b,r,F(sh))
    for a,b,r in PUFFC: c.drawCircle(a+3,b-9,r-6,F(col))
    c.drawCircle(-34,-46,13,F(0xFFFFFF,.8))
    for sd in(-1,1): c.drawOval(skia.Rect.MakeLTRB(10+sd*46-13,8,10+sd*46+13,25),F(0xFF7FA0,.5))
    eyes(c,10,-10,25,14,20,emo,t,3,look,ic=0x27305E,brow=ink,bw=6 if emo in('sad','angry','scared','shy') else 0)
    if tears:
        for sd in(-1,1):
            k=(t*.8+sd*.25)%1; c.drawCircle(10+sd*28,10+k*50,7*(1-k*.3),F(0x5DB9F0))
    mouth(c,10,20,14,talk,emo,teeth=False)
    if arms=='face':
        for sd in(-1,1): limbq(c,(sd*66,16),(sd*70,30),(10+sd*24,4),15,col,9)
    c.restore()
def grandma(c,x,y,s,t,emo='happy',talk=0.,look=(0,.2),flash=0.,face_a=1.,arms=0.,tone=0.):
    base=mix(0x6C62A8,0xDAD4FF,flash*.8); hi=mix(0x8F86CC,0xFFFFFF,flash*.8); ink=0x2C2658; base=mix(base,0x2A2350,tone); hi=mix(hi,0x3A3268,tone)
    c.save(); c.translate(x,y+sin(t*1.1)*8); c.scale(s,s)
    G=[(-430,60,130),(-330,-60,150),(-170,-150,170),(40,-190,180),(230,-130,165),(370,-20,150),(450,90,120),(300,130,150),(110,160,160),(-110,165,160),(-300,140,140),(0,0,230),(-180,20,190),(190,20,190)]
    B=[(-90,-370,85),(0,-420,95),(90,-370,85),(0,-340,100)]
    def w(i): return sin(t*1.3+i*1.7)*7
    if arms>0:
        for sd in(-1,1): limbq(c,(sd*380,90),(sd*560,260),(lerp(sd*560,sd*170,arms),lerp(120,330,arms)),86,base,14)
    for i,(a,b,r) in enumerate(B+G): c.drawCircle(a,b,r+9+w(i),F(ink))
    for i,(a,b,r) in enumerate(B): c.drawCircle(a,b,r+w(i),F(mix(base,0xFFFFFF,.25)))
    for i,(a,b,r) in enumerate(G): c.drawCircle(a,b,r+w(i+4),F(base))
    for i,(a,b,r) in enumerate(G): c.drawCircle(a+8,b-26,r-26+w(i+4),F(hi))
    if face_a>0:
        for sd in(-1,1):
            c.drawOval(skia.Rect.MakeLTRB(sd*190-46,70,sd*190+46,128),F(0xFF8FB8,.55))
            bx=sd*465; by=170+sin(t*2)*6
            p=poly([(bx-8,by),(bx+22,by),(bx+8,by+34),(bx+28,by+34),(bx-14,by+92),(bx-2,by+50),(bx-22,by+50)]); shp(c,p,0xFFD84A,6)
        eyes(c,0,0,92,38,50,emo,t,1,look,ic=0x2A2050,bw=0)
        for sd in(-1,1): c.drawPath(path(('M',sd*94-42,-92-(12 if emo=='sad' else 0)*sd),('Q',sd*94,-116,sd*94+42,-92+(12 if emo=='sad' else 0)*sd)),K(0xF2EEFF,17))
        for sd in(-1,1): c.drawCircle(sd*94,2,70,F(0xFFFFFF,.13)); c.drawCircle(sd*94,2,70,K(0xFFD84A,10))
        c.drawPath(path(('M',-24,-4),('Q',0,-18,24,-4)),K(0xFFD84A,10))
        c.save(); c.translate(0,98); c.scale(2.6,2.6); mouth(c,0,0,18,talk,emo,teeth=False); c.restore()
    c.restore()
def duck(c,x,y,s,t,face=1,walk=0,talk=0,pas=False):
    c.save(); c.translate(x,y-(abs(sin(walk))*6*s if walk else 0)); c.scale(s*face,s)
    for i in(0,1):
        fx=-6+i*14+(sin(walk+i*pi)*12 if walk else 0); c.drawLine(-4+i*10,-22,fx,-2,K(0xF0932B,6)); c.drawLine(fx-3,-1,fx+12,-1,K(0xF0932B,7))
    p=path(('M',-46,-52),('Q',-30,-46,-14,-54),('L',22,-54),('Q',38,-20,4,-14),('Q',-34,-12,-46,-52),close=True); shp(c,p,0xFFFFFF)
    ell(c,-8,-38,18,11,0xE8E8F0,4); c.drawLine(18,-50,20,-78,K(OL,24)); c.drawLine(18,-46,20,-78,K(0xFFFFFF,15)); circ(c,22,-86,17,0xFFFFFF); 
    shp(c,path(('M',36,-91),('L',60,-85-talk*8),('L',38,-79),close=True),0xF7A83B,4); c.drawCircle(26,-90,4,F(OL)); c.drawLine(12,-68,30,-68,K(0x3FA66B,7))
    if pas: rr(c,-28,-122,30,20,3,0xF7D76B,3)
    c.restore()
