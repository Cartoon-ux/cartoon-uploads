from scenes import *
import scenes as _s
PWD=1920; FW=2600; PC=(0xF2668B,0xFFC928,0x5FB0D8,0x7CC36A,0x9A7BE8,0xF08A3C); INK=0x2E2658; RIM=0xB9AEEE
BONK={'en':'BONK!','hi':'ठाँय!' if 0 else 'धड़ाम!','pa':'ਧੜੱਮ!'}[CL]; SPL={'en':'SPLASH!','hi':'छपाक!','pa':'ਛਪਾਕ!'}[CL]; ZZ={'en':'ZZZZ','hi':'खर्रर्र','pa':'ਖਰਰਰ'}[CL]; NEXT={'en':'NEXT!','hi':'अगला!','pa':'ਅਗਲਾ!'}[CL]; GRR={'en':'GRRR!','hi':'गुर्रर्र!','pa':'ਗਰਰਰ!'}[CL]
CH.update(stat=dict(leg=96,tor=116,ws=46,wh=50,belly=4,skin=0xD9D4E0,hr=58,hy=60,shirt=0xB9B3C6,sl=0xB9B3C6,leg_c=0xA9A2B8,shoe=0x8E869E,arm=98,hair=0xC9C3D4),
 mayork=dict(leg=44,tor=78,ws=40,wh=50,belly=18,skin=0xF6BE98,hr=60,hy=56,shirt=0x9FC3EE,sl=0x9FC3EE,leg_c=0x9FC3EE,shoe=0xF6BE98,arm=64,hair=0x6B4A32))
def flower(c,x,y,r,col): [c.drawCircle(x+r*cos(q*1.257),y+r*sin(q*1.257),r*.75,F(col)) for q in range(5)]; c.drawCircle(x,y,r*.6,F(0xF08A3C if col!=0xF08A3C else 0xFFF3B0))
def porch(c):
    """a front door, seen from the street"""
    c.drawRect(skia.Rect.MakeLTRB(0,900,PWD,2600),F(0xE3C08E)); c.drawRect(skia.Rect.MakeLTRB(0,900,PWD,944),F(0xD3CBBE)); c.drawLine(0,900,PWD,900,K(OL,5)); c.drawLine(0,944,PWD,944,K(OL,5)); [c.drawLine(i*120+30,903,i*120+18,942,K(0x8E8894,3)) for i in range(16)]
    for i in range(60): a,b=h01(3,i,1)*PWD,970+h01(3,i,2)*110; c.drawPath(path(('M',a,b),('L',a+22,b+8),('L',a+40,b-3)),K(0xBF9560,3))
    c.save(); c.translate(1160,300); c.scale(.75,.75); [building(c,x,w,h,sd,800) for x,w,h,sd in((30,250,430,4),(300,280,520,1),(600,260,400,3),(880,240,480,2))]; c.restore()
def housefront(c,wall,door,t,op=0.,inside=None,win=0xFFE08A,lamp=True):
    rr(c,-40,40,1140,862,6,wall,7); [c.drawRect(skia.Rect.MakeXYWH(a,b,64,24),F(mix(wall,0x8A5A3A,.16))) for a,b in((60,180),(130,214),(900,300),(960,336),(80,700),(420,120),(820,150),(1000,700),(60,480))]
    shp(c,poly([(-60,120),(-60,20),(1130,20),(1130,120)]),mix(door,0x2A1A3A,.3),7); [c.drawArc(skia.Rect.MakeXYWH(-50+i*60,86,60,64),0,180,False,K(OL,5)) for i in range(20)]
    for x in(120,840): rr(c,x,380,190,220,14,win,7); c.drawLine(x+95,380,x+95,600,K(OL,6)); c.drawLine(x,490,x+190,490,K(OL,6)); rr(c,x-14,598,218,26,8,0xB07A4E,6); [flower(c,x+14+i*32,588-(i%2)*8,11,PC[i%6]) for i in range(6)]
    rr(c,470,330,300,570,24,0xF4EEE2,7); rr(c,496,358,248,544,14,0xF7C978 if op>0 else 0x4A2A3A,6)
    if op>0:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(499,361,741,900)); c.drawRect(skia.Rect.MakeLTRB(499,361,741,900),grad(360,900,(0xFFE3A8,0xE8A868))); rr(c,520,440,90,110,6,0x5FB0D8,5); c.drawRect(skia.Rect.MakeLTRB(499,846,741,900),F(0xB8475F)); c.restore()
    if inside: inside(c)
    w=248*(1-.82*ease(op)); rr(c,496,358,w,544,12,door,6)
    if w>90: [rr(c,496+w*.14,390+k*170,w*.72,136,10,mix(door,0xFFFFFF,.16),4) for k in range(3)]; circ(c,496+w*.88,650,11,0xF2C230,4)
    rr(c,450,890,340,34,8,0xC9C3D4,6)
    if lamp: c.drawLine(840,300,840,250,K(OL,8)); glow(c,840,320,110,0xFFE9A0,.6); circ(c,840,320,26,0xFFE9A0,5)
def bench(c,x,y):
    for q in(-150,150): c.drawLine(x+q,y-84,x+q,y,K(OL,22)); c.drawLine(x+q,y-84,x+q,y,K(0x8A5A3A,12))
    for k in(0,1): rr(c,x-190,y-212+k*44,380,30,8,0xB07A4E,5)
    rr(c,x-200,y-104,400,30,8,0xC9905C,6)
def sitter(c,S,t,n,x,y,s=1.1,**k):
    """someone on a bench seat at height y"""
    C=CH[n]; f=k.get('face',1)
    char(c,n,x,y,s,f,t,sit=True,shadow=False,talk=S.talk(n,t),**{q:v for q,v in k.items() if q!='face'}); 
    for d in(-1,1): X=x+(d*C['wh']*.4+18*f)*s; c.drawLine(X,y+4,X+6*f,y+62*s,K(OL,32*s)); c.drawLine(X,y+4,X+6*f,y+62*s,K(C['leg_c'],22*s)); ell(c,X+16*f*s,y+70*s,25*s,12*s,C['shoe'],5)
# ------------------------------------------------ shadows
def lpaint(a=1.,col=INK): return skia.Paint(Alphaf=clamp(a),ColorFilter=skia.ColorFilters.Blend(0xff000000|col,skia.BlendMode.kSrcIn))
def smouth(c,x,y,talk,emo):
    if talk<.08 and emo!='laugh': cv={'sad':-9,'angry':-7,'scared':-5}.get(emo,9); c.drawPath(path(('M',x-17,y-cv*.4),('Q',x,y+cv,x+17,y-cv*.4)),K(RIM,6)); return
    o=max(talk,.5 if emo=='laugh' else 0); p=path(('M',x-18,y-2),('Q',x,y+4,x+18,y-2),('C',x+18,y+30*o+6,x-18,y+30*o+6,x-18,y-2),close=True); c.drawPath(p,F(0xF27A86)); c.drawPath(p,K(RIM,5))
def tache(c,t,talk):
    ex=8; w=sin(t*8)*3*min(1,talk*2); p=path(('M',ex,22),('C',ex+20,18,ex+34,36,ex+56,14+w),('C',ex+58,42,ex+22,46,ex,32),('C',ex-22,46,ex-58,42,ex-54,14-w),('C',ex-34,36,ex-20,18,ex,22),close=True); c.drawPath(p,F(0x5A4F9A)); c.drawPath(p,K(RIM,3))
def sf(c,n,x,y,s,f,t,up=1.,a=1.,face=False,emo='happy',talk=0.,look=(.3,0),skew=.95,ln=.27,col=INK,sx=1.,sy=1.,**kw):
    """a shadow. up 0: lying on the ground behind the feet, 1: standing up by itself. face: it is awake"""
    if a<=.01: return
    kw.pop('hold_',None); kw['shadow']=False; c.save(); c.translate(x,y); c.concat(skia.Matrix.MakeAll(sx,-skew*(1-up),0,0,lerp(ln,1.,up)*sy,0,0,0,1))
    c.saveLayer(None,lpaint(a,col)); char(c,n,0,0,s,f,t,emo=emo,talk=talk,look=look,**kw); c.restore()
    if face:
        C=CH[n]; ph=kw.get('walk'); b=(abs(sin(ph))*(10+8*kw.get('run',0)) if ph is not None else 0)+kw.get('bob',0); q=kw.get('squash',1.); c.saveLayerAlpha(None,int(255*min(1,a*1.15))) if a<.9 else c.save(); c.scale(s*(1 if f>=0 else -1)/math.sqrt(q),s*q)
        if kw.get('lean') or kw.get('run'): c.rotate(kw.get('lean',0)+kw.get('run',0)*9)
        L=0 if kw.get('sit') else C['leg']; c.translate(4,-L-(b*.6 if L else 0)-C['tor']-C['hy']+6); eyes(c,8,-2,24,15,19,emo,t,sum(map(ord,n))%7,look,ic=INK,brow=RIM,bw=6)
        if n=='mayor': smouth(c,10,44,talk,emo); tache(c,t,talk)
        else: smouth(c,10,36,talk,emo)
        if emo in('laugh','closed'): [c.drawPath(path(('M',8+d*24-14,2),('Q',8+d*24,-20 if emo=='laugh' else 12,8+d*24+14,2)),K(RIM,7)) for d in(-1,1)]
        c.restore()
    c.restore()
LAG={'toby':.95}
def rs(S,t,x,y,pose,emo,face,look,s):
    X=S.tr(t,x) if isinstance(x,list) else x; X2=S.tr(t+.02,x) if isinstance(x,list) else x; Y=S.tr(t,y) if isinstance(y,list) else y
    v=(X2-X)/.02; walk=None; run=0; f=S.st(t,face) if isinstance(face,list) else (face or 1)
    if abs(v)>25: walk=abs(X)/((24 if abs(v)<430 else 42)*s); f=1 if v>0 else -1; run=1 if abs(v)>430 else 0
    return X,Y,walk,run,f,S.st(t,pose) if isinstance(pose,list) else pose or 'idle',S.st(t,emo) if isinstance(emo,list) else emo or 'happy',S.st(t,look) if isinstance(look,list) else look or (.35,0)
def B(c,S,t,n,x,y=985,s=1.13,pose=None,emo=None,face=None,look=None,sh=1.,sa=.42,**kw):
    """an actor with a real shadow on the ground (Toby's is a little bit late)"""
    if sh>0:
        q=max(0,t-LAG.get(n,0)); X,Y,w,r,f,p,e,l=rs(S,q,x,y,pose,emo,face,look,s); k2={k:v for k,v in kw.items() if k in('sit','cap','bob','squash','lean','hold','noarms')}; w=kw.get('walk',w); sf(c,n,X,Y,s,f,q,0.,sa*sh,emo=e,walk=w,run=kw.get('run',r),pose=p,**k2)
    X,Y,w,r,f,p,e,l=rs(S,t,x,y,pose,emo,face,look,s); w=kw.pop('walk',w); r=kw.pop('run',r); char(c,n,X,Y,s,f,t,walk=w,pose=p,emo=e,talk=S.talk(n,t),speak=S.speaking(n,t),look=l,run=r,shadow=False,**kw); return X
def Z(c,S,t,x,y=985,s=1.18,pose=None,emo=None,face=None,look=None,up=1.,a=.93,**kw):
    """the mayor's shadow, on his own two feet"""
    X,Y,w,r,f,p,e,l=rs(S,t,x,y,pose,emo,face,look,s); w=kw.pop('walk',w); sf(c,'mayor',X,Y,s,f,t,up,a,True,e,S.talk('shad',t),l,walk=w,run=kw.pop('run',r),pose=p,**kw); return X
def puffat(c,S,t,x,y,s=.78,emo='happy',**k):
    x=S.tr(t,x) if isinstance(x,list) else x; y=S.tr(t,y) if isinstance(y,list) else y; e=S.st(t,emo) if isinstance(emo,list) else emo; g=k.pop('gnd',985)
    if g: c.drawOval(skia.Rect.MakeLTRB(x+60-110*s,g-40-14*s,x+60+110*s,g-40+14*s),F(INK,.3))
    puff(c,x,y,s,t,e,S.talk('puff',t),**k)
def duckS(c,x,y,s,t,face=1,**k):
    c.save(); c.translate(x,y); c.concat(skia.Matrix.MakeAll(1,-.95,0,0,.3,0,0,0,1)); c.saveLayer(None,lpaint(.42)); duck(c,0,0,s,t,face,**k); c.restore(); c.restore(); duck(c,x,y,s,t,face,**k)
# ------------------------------------------------ shadow animals
def rabbit(c,x,y,s,t,col=INK,a=1.,eye=0xFFE9B0):
    c.save(); c.translate(x,y); c.scale(s,s); P=F(col,a); c.drawOval(skia.Rect.MakeLTRB(-90,-60,70,90),P); c.drawCircle(70,-60,56,P)
    for d,r in((-18,-14),(22,6)): c.save(); c.translate(70+d,-100); c.rotate(r+sin(t*4+d)*7); c.drawOval(skia.Rect.MakeLTRB(-17,-120,17,16),P); c.restore()
    c.drawCircle(-92,40,28,P); c.drawOval(skia.Rect.MakeLTRB(-30,62,110,98),P); c.drawCircle(90,-68,8,F(eye)); c.restore()
def goose(c,x,y,s,t,col=INK,a=1.,eye=0xFFE9B0):
    c.save(); c.translate(x,y); c.scale(s,s); P=F(col,a); c.drawOval(skia.Rect.MakeLTRB(-130,-30,80,90),P); c.drawPath(path(('M',50,30),('C',110,-20,60,-90,86,-140)),K(col,38,a)); c.drawCircle(92,-146,34,P); o=8*abs(sin(t*5)); [c.drawPath(poly([(112,-158),(180,-150+d*o),(112,-134)]),P) for d in(-1,1)]; c.save(); c.translate(-40,10); c.rotate(-14+sin(t*6)*16); c.drawOval(skia.Rect.MakeLTRB(-120,-34,24,34),P); c.restore(); c.drawCircle(100,-152,6,F(eye)); [c.drawLine(q,80,q+6,120,K(col,12,a)) for q in(-40,10)]; c.restore()
def badele(c,x,y,s,t,col=INK,a=1.,eye=0xFFE9B0):
    """his elephant. it does look like a teapot"""
    c.save(); c.translate(x,y); c.scale(s,s*(1+.03*sin(t*5))); P=F(col,a); c.drawOval(skia.Rect.MakeLTRB(-120,-80,90,90),P); c.drawPath(path(('M',70,20),('Q',130,20,140,-60)),K(col,40,a)); c.drawArc(skia.Rect.MakeLTRB(-190,-50,-70,60),70,220,False,K(col,24,a)); c.drawCircle(-14,-94,22,P); c.drawOval(skia.Rect.MakeLTRB(-90,74,60,104),P); c.drawCircle(50,-24,7,F(eye)); c.restore()
def elephant(c,x,y,s,t,col=INK,a=1.,eye=0xFFE9B0,trunk=0.,rim=False):
    c.save(); c.translate(x,y); c.scale(s,s); P=F(col,a)
    for i,q in enumerate((-190,-90,40,130)): c.drawRoundRect(skia.Rect.MakeXYWH(q-38,40,76,200),26,26,P)
    c.drawOval(skia.Rect.MakeLTRB(-270,-190,190,150),P); c.drawCircle(200,-120,130,P); c.drawPath(path(('M',-262,-30),('Q',-330,20,-320+sin(t*4)*20,100)),K(col,18,a)); c.drawCircle(-320+sin(t*4)*20,108,18,P)
    u=trunk; c.drawPath(path(('M',290,-90),('C',380,-60,lerp(380,430,u),lerp(80,-100,u),lerp(360,420,u),lerp(170,-210,u)),('Q',lerp(356,416,u),lerp(210,-250,u),lerp(410,470,u),lerp(212,-260,u))),K(col,62,a))
    c.drawPath(path(('M',250,-30),('Q',310,20,350,-6)),K(0x9A8FDC,20,a)); fl=sin(t*3)*10; e=path(('M',150,-210),('C',20-fl,-290,-60-fl,-130,30-fl,-10),('C',90,40,170,0,170,-60),close=True); c.drawPath(e,F(mix(col,0x6A5FB0,.45),a)); c.drawPath(e,K(RIM,6,round(.55*a,2)))
    c.drawCircle(248,-150,13,F(eye)); c.restore()
# ------------------------------------------------ things
def treat(c,x,y,s=1.,bite=0): 
    c.save(); c.translate(x,y); c.scale(s,s)
    if CL=='en': shp(c,path(('M',-70,0),('L',70,0),('L',56,34),('L',-56,34),close=True),0xC9CED8,5); shp(c,path(('M',-76,2),('Q',-60,-52,0,-54),('Q',60,-52,76,2),close=True),0xE8B060,5); [c.drawPath(path(('M',q,-34),('L',q+8,-14)),K(0xA9743A,6)) for q in(-30,0,26)]; [c.drawCircle(-66+i*22,2,12,F(0xE8B060)) or c.drawCircle(-66+i*22,2,12,K(OL,4)) for i in range(7)]
    else: ell(c,0,20,86,16,0xFFFFFF,5); [shp(c,path(('M',q-36,b+30),('Q',q-6,b-52,q+2,b-50),('Q',q+12,b-46,q+38,b+30),('Q',q,b+42,q-36,b+30),close=True),0xE0A24C,5) for q,b in((-34,-8),(36,-8),(0,0))]
    [c.drawPath(path(('M',q,-60),('Q',q+12,-78,q,-96)),K(0xFFFFFF,6,.8)) for q in(-18,16)]; c.restore()
def paperl(c,h,big=1.): c.save(); c.translate(h[0]+14,h[1]-30); c.rotate(-5); c.scale(big,big); rr(c,-46,-64,92,124,4,0xFFFDF2,5); [c.drawLine(-32,-44+i*17,32-(i==5)*24,-44+i*17,K(0x8FA6C8,4)) for i in range(6)]; c.restore()
def deskS(c,x,y): rr(c,x-170,y-138,340,24,8,0xC9905C,6); shp(c,poly([(x-150,y-114),(x+150,y-114),(x+140,y-10),(x-140,y-10)]),0x7A3FA0,6); c.save(); c.translate(x,y-62); c.scale(.42,.42); sf(c,'mayor',0,96,1.,1,1.,1.,1.,False,pose='wave',col=0xF2C230); c.restore()
def statue(c,x,y,t): rr(c,x-120,y-150,240,150,8,0xC9C3D4,7); rr(c,x-146,y-172,292,34,8,0xD9D4E0,6); c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffDCD6EA,skia.BlendMode.kModulate))); char(c,'stat',x,y-172,1.12,1,.6,pose='pointup',emo='happy',shadow=False,look=(0,0)); c.restore(); duck(c,x-20,y-172-1.12*318,.6,t,1)
def ant(c,x,y,s,t,emo='happy'):
    c.save(); c.translate(x,y); c.scale(s,s); C=0x8A3F2A
    for i,q in enumerate((-20,0,20)): a=sin(t*14+i*2)*8; [c.drawPath(path(('M',q,-16),('L',q+a+d*4,-6),('L',q+a+d*9,0)),K(OL,6)) for d in(-1,1)]
    ell(c,-34,-24,28,20,C,5); ell(c,0,-22,16,13,C,5); circ(c,34,-36,25,C,5); [c.drawPath(path(('M',36+d*8,-58),('Q',40+d*18,-78,48+d*20+sin(t*6)*3,-84)),K(OL,5)) for d in(-1,1)]; eyes(c,38,-38,10,8,10,emo,t,2,(.2,0),bw=0); c.drawPath(path(('M',30,-24),('Q',38,-16 if emo!='angry' else -30,46,-24)),K(OL,4)); c.restore()
def candle(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); glow(c,0,-90,260,0xFFD978,.6); ell(c,0,0,44,12,0xC9973A,5); rr(c,-13,-66,26,66,5,0xFFF6E0,5); z=1+.1*sin(t*13); shp(c,path(('M',0,-66),('Q',18,-86*z,0,-112*z),('Q',-18,-86*z,0,-66),close=True),0xFFB03A,3); c.restore()
def lantern(c,x,y,s=1.,on=True,t=0): c.save(); c.translate(x,y); c.scale(s,s); (glow(c,0,28,190+8*sin(t*9),0xFFD978,.75) if on else None); c.drawArc(skia.Rect.MakeLTRB(-20,-30,20,20),180,180,False,K(OL,6)); rr(c,-24,-4,48,12,4,0xC8443A,4); rr(c,-20,8,40,44,6,0xFFF0A8 if on else 0xA9B8CC,5); (shp(c,path(('M',0,18),('Q',12,34,0,46),('Q',-12,34,0,18),close=True),0xF08A3C,0) if on else None); rr(c,-26,52,52,12,4,0xC8443A,4); c.restore()
def puddle(c,x,y,w): ell(c,x,y,w,w*.17,0x9A6E48,5); c.drawOval(skia.Rect.MakeLTRB(x-w*.8,y-w*.11,x+w*.75,y+w*.09),F(0xB98A60)); c.drawPath(path(('M',x-w*.5,y-w*.04),('Q',x-w*.3,y-w*.09,x-w*.05,y-w*.05)),K(0xFFFFFF,6,.7))
def drips(c,x,y,q,n=15,col=0x9A6E48):
    if 0<q<1: [c.drawCircle(x+(i-n/2)*34*q*1.6,y-abs(sin(i*1.7+1))*360*q+460*q*q,11,F(col)) for i in range(n)]
def rosebush(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); [circ(c,a,b,r,0x4E9A66,5) for a,b,r in((-56,-34,38),(56,-34,38),(0,-60,50))]; [c.drawCircle(a,b,r,F(0x4E9A66)) for a,b,r in((-52,-34,34),(52,-34,34),(0,-46,46))]; [flower(c,a,b,9,cc) for a,b,cc in((-50,-50,0xF2668B),(0,-80,0xF2668B),(46,-46,0xFFFFFF),(-8,-34,0xFFD84A))]; c.restore()
def bed(c,x,y,t): rr(c,x-250,y-250,34,250,10,0xB07A4E,6); rr(c,x+230,y-170,30,170,10,0xB07A4E,6); rr(c,x-220,y-110,452,80,10,0xFFFFFF,6); rr(c,x-214,y-160,130,60,24,0xFFFFFF,6)
def quilt(c,x,y): p=path(('M',x-110,y-150),('Q',x+60,y-190,x+236,y-140),('L',x+240,y-24),('L',x-110,y-24),close=True); c.drawPath(p,F(0x5FB0D8)); c.save(); c.clipPath(p,True); [c.drawRect(skia.Rect.MakeXYWH(x-110+i*70,y-190+j*58,70,58),F(PC[(i*2+j)%6],.75)) for i in range(5) for j in range(3)]; c.restore(); c.drawPath(p,K(OL,6))
def hillS(c):
    p=path(('M',-10,880),('C',500,820,900,700,1300,690),('C',1700,700,2100,820,FW+10,880),('L',FW+10,2600),('L',-10,2600),close=True); c.drawPath(p,F(0x86CC66)); c.drawPath(p,K(OL,5))
    for i in range(130):
        a,b=h01(61,i)*FW,h01(62,i)*300; Y=880-190*math.exp(-((a-1300)/520)**2)+30+b
        [c.drawLine(a,Y,a+d,Y-18,K(0x62AE50,4)) for d in(-8,2,12)]; (flower(c,a,Y-24,7,(0xFFFFFF,0xFFD84A,0xF2A0C0)[i%3]) if i%5==0 else None)
def gy(x): return 890-190*math.exp(-((x-1300)/520)**2)+30
def bedroom(c): c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,860),F(0x4C5AA0)); [flower(c,60+i*150+(j%2)*75,90+j*120,8,0x6A78BE) for i in range(14) for j in range(7)]; c.drawRect(skia.Rect.MakeLTRB(-300,860,2300,2600),F(0x5E4452)); c.drawLine(-300,860,2300,860,K(OL,7)); rr(c,180,200,230,290,14,0x20285C,9); c.drawCircle(320,290,36,F(0xFFF3C4)); [c.drawCircle(200+h01(9,i)*190,215+h01(9,i,1)*250,3,F(0xFFFFFF)) for i in range(9)]; c.drawLine(295,204,295,486,K(OL,7)); c.drawLine(184,345,406,345,K(OL,7))
_im=_s.IM
def tint(f,w,col):
    def g(c): f(c); mulA(c,w,max(H,1080),col)
    return surf(w,max(H,1080),g,True)
@lc(None)
def IM2(k):
    if k=='porch': return surf(PWD,max(H,1080),porch,True)
    if k=='hillS': return surf(FW,max(H,1080),hillS,True)
    if k=='tgold': return townimg(tint=0xFFE2C0)
    return _im(k)
_s.IM=IM2; IM=IM2
def sq(c,S,t,sk='day',im='tday',f=True,water=1.):
    """the town square"""
    sky(c,sk); (wld(c,.12),sun(c,1100 if VERT else 1380,150),c.restore()) if sk!='night' else None; lay(c,'cw' if sk!='night' else 'cn',.25,-40 if sk!='night' else -200,dx=-t*12,a=.9 if sk=='day' else .6); lay(c,'hwet' if sk!='night' else 'hnight',.45,20); wld(c); c.drawImage(IM(im),0,0,LIN); (fountain(c,1700,900,water=water,t=t) if f else None)
def pb(c,S,t,op=0.,inside=None,wall=0xD9C8EE,door=0x7A3FA0): sky(c,'day'); lay(c,'cw',.25,-40,dx=-t*12,a=.8); wld(c); c.drawImage(IM('porch'),0,0,LIN); housefront(c,wall,door,t,op,inside)
def poof(c,x,y,q,r=120): 
    if 0<q<.6: [c.drawCircle(x+cos(i*.7)*r*(q*2+.4),y+sin(i*.7)*r*.8*(q*2+.4),56*(1-q/.6)+.1,F(0xFFFFFF,.85)) for i in range(9)]
def zig(c,x,y,s,t,n=5): [c.drawLine(x+cos(a)*s,y+sin(a)*s,x+cos(a)*s*1.35,y+sin(a)*s*1.35,K(0xFFE066,9)) for a in [-2.6+i*.52 for i in range(n)]]
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; tb,ma,pu,si,do,th,pe,ti=map(T,('toby','mayor','puddle','sit','door','thanks','peel','title'))
    if t<pu:
        cam(c,S.tr(t,[(0,(1750,540,1.)),(0,(1750,700,1.5),5),('toby',(1010,680,1.5),.8),('toby+3.4',(1080,700,1.7),2),('mayor',(700,600,1.15),.7),('L3-.1',(900,640,1.4),.8)]),ww=TW); sq(c,S,t); [duckS(c,1560+i*130+sin(t*.8+i)*20,1000+(i%2)*14,1.25,t+i,1 if i%2 else -1) for i in range(4)]
        tx=S.tr(t,[(0,700),('toby',700),('toby+.2',1060,1.7)]); B(c,S,t,'toby',[(0,700),('toby',700),('toby+.1',1060,1.7)],985,1.16,pose=[(0,'idle'),('L1+.6','up'),('L1+2.2','hips'),('E1+.6','wave'),('mayor','idle')],emo=[(0,'happy'),('L1+.6','laugh'),('L1+2','happy'),('E1+.4','surprised'),('mayor','happy')],face=1,look=[(0,(.3,0)),('E1+.2',(.6,.8))],sa=.5)
        if t>ma-.2: B(c,S,t,'mayor',[('mayor',200),('mayor',860,rng(S,'mayor','puddle'))],1000,1.2,pose=[(0,'idle'),('L3','up'),('E3','idle')],emo='happy',sa=.55)
        c.restore()
    elif t<si:
        q=(t-pu); x=S.tr(t,[('puddle',520),('puddle',1420,3.4)],lin=True); cam(c,S.tr(t,[(pu,(900,720,1.5)),(pu,(1100,740,1.6),3)]),ww=TW); sq(c,S,t); puddle(c,1000,1010,230); rosebush(c,1500,985,1.1)
        sf(c,'mayor',x-40,1012,1.2,1,t,0.,.6,True,'sad' if x>820 else 'happy',0,(.2,-.4),walk=x/28,ln=.5,skew=1.1,col=mix(INK,0x6A4424,clamp((x-950)/200)*.8)); char(c,'mayor',x,990,1.2,1,t,walk=x/28,emo='happy',shadow=False); drips(c,1000,1000,(t-pu-1.2)/.9); drips(c,1080,1000,(t-pu-1.8)/.9); c.restore()
    elif t<do:
        cam(c,S.tr(t,[(si,(1180,660,1.6)),(si,(1180,700,1.8),2)]),6*max(0,1-abs(t-si-.35)/.2),t,ww=TW); sq(c,S,t); bench(c,1150,985); k=ease((t-si)/.35)
        c.save(); c.translate(965,872); c.rotate(86); c.scale(lerp(.8,.42,k),1.); sf(c,'mayor',0,0,1.12,1,t,1.,.92,True,'angry' if k>=1 else 'surprised',0,(-.5,-.2),pose='up'); c.restore(); c.save(); c.translate(0,-70*(1-k)); sitter(c,S,t,'mayor',1150,862,1.18,pose='tum',emo='happy',look=(.2,-.2)); c.restore(); treat(c,1235,750-70*(1-k),.55); c.restore()
    elif t<th:
        op=1-ease((t-do-.35)/.18); cam(c,S.tr(t,[(do,(700,600,1.35)),(do,(720,640,1.5),2.4)]),12*max(0,1-abs(t-do-.55)/.25),t,ww=PWD); pb(c,S,t,op)
        k=t>do+.5; sf(c,'mayor',800 if k else 850,985,1.12,-1 if k else -1,t,1.,.93,True,'scared' if k else 'happy',0,(-.3,-.5) if k else (.4,0),lean=-8*k,pose='up' if k else 'idle',squash=1,sx=.62 if k else 1.)
        if k: ltitle(c,BONK,1010,330,110,0xFFE066,back((t-do-.5)/.2),26,8)
        c.restore()
    elif t<ti:
        k=ease((t-pe-.3)/1.3); sh_=5*(pe<t<pe+.5); cam(c,S.tr(t,[(th,(1150,640,1.35)),(th,(1150,660,1.5),4),('peel',(1200,640,1.4),.5),('L8-.1',(1330,610,1.9),.4)]),sh_,t,ww=TW); sq(c,S,t,f=False); 
        up=k; x=lerp(1060,1330,k); sf(c,'mayor',x+(0 if k<=0 else 0),985+15*(k>0),1.2,1 if t<pe+.9 else -1,t,up,lerp(.55,.95,k),True,S.st(t,[(0,'sad'),('peel','angry')]),S.talk('shad',t),(.5,-.1),pose=S.st(t,[(0,'hips'),('peel','up'),('peel+1.5','hips'),('L8+.8','shrug')]),ln=.6,skew=.95); char(c,'mayor',1060,990,1.2,1,t,pose=S.st(t,[(0,'hips'),('peel','idle'),('L8','face')]),emo=S.st(t,[(0,'happy'),('peel','surprised')]),shadow=False,look=(.5,.2) if t>pe else (.3,-.2)); zig(c,1240,820,90,t) if pe<t<pe+.6 else None; c.restore()
    else:
        q=t-ti; cam(c,(1700,538,1.)); sq(c,S,t,f=False); c.restore(); by=1050; k=max(0,1-q/.7)*600; w=W/2; step=t*4.4
        char(c,'mayor',w-430,by+k,1.45,-1,t,pose='face',emo='surprised' if q<4 else 'sad'); sf(c,'mayor',w+140+max(0,q-1)*34,by+k,1.45,1,t,1.,.95,True,'happy',0,(.4,0),walk=step,pose='idle'); sf(c,'toby',w+640,by+k,1.3,-1,t,1.,.95,True,'laugh',0,pose='wave') if q>2.6 else None; char(c,'mina',w-700,by+k,1.3,1,t,pose='shrug',emo='surprised')
        title(c,q-.5,TITLE[0],190,190,0xFFFFFF,.07,34); title(c,q-1.,TITLE[1],385,200,0xFFD23F,.06,36)
    iris(c,t,S.dur)
def rng(S,a,b): return S.T(b)-S.T(a)
def s02(c,S,t):
    T=S.T; le,go,ro,du=map(T,('letter','go','rosa','duck')); zx=S.tr(t,[(0,1400),('go+.4',2700,5.)])
    cam(c,S.tr(t,[(0,(1230,600,1.3)),('L1-.1',(1390,640,1.8),.4),('letter',(1260,620,1.35),.5),('L2+3',(1390,640,1.7),1),('L3-.1',(1080,640,1.9),0),('L4-.1',(1390,630,2.),0),('L5-.1',(1300,630,1.5),.6),('L6-.1',(1080,640,1.8),0),('L7-.1',(1390,640,1.9),0),('L8-.1',(790,690,1.8),0),('L9-.1',(1390,640,1.8),0),('go',(1500,580,1.1),.6),('go+2',(1300,560,1.),1.5),('L10-.1',(1080,630,1.6),.4),('rosa',(1300,620,1.25),.6),('L11-.1',(1390,650,1.8),.4),('duck',(1180,800,1.7),.5),('L12-.1',(1080,630,1.7),.4)]),ww=TW); sq(c,S,t)
    if t<go+5.6: Z(c,S,t,[(0,1400),('go+.4',2700,5.)],1000,1.2,pose=[(0,'hips'),('L1','open'),('letter','hold'),('L3','hips'),('L5','hold'),('L7','shrug'),('L9','idle'),('L9+2.2','wave'),('go+.3','idle')],emo=[(0,'angry'),('L1','happy'),('letter','sad'),('L4','angry'),('L5','sad'),('L7','angry'),('L8','happy')],face=-1,look=(.4,0),hold=None); (paperl(c,(1290,865),1.) if le<t<T('L3') or T('L5')<t<T('L6') else None)
    B(c,S,t,'mina',700,985,1.13,face=1,pose=[(0,'face'),('L2','idle'),('L8','open'),('E8','idle'),('go','wave'),('L10','idle')],emo=[(0,'surprised'),('L5','happy'),('L6','laugh'),('L8','sad'),('L10','happy'),('L12','happy')],look=(.6,-.1)); B(c,S,t,'toby',860,992,1.13,face=1,pose=[(0,'face'),('L3','idle'),('go','wave'),('L10','shrug'),('rosa','idle')],emo=[(0,'surprised'),('L6','laugh'),('L8','sad'),('L10','surprised'),('rosa','happy')],look=(.6,-.1))
    B(c,S,t,'mayor',1080,985,1.2,face=1,sh=0,pose=[(0,'up'),('E0','hips'),('letter','think'),('L3','shrug'),('L4','face'),('L6','tum'),('L7','shy'),('go','hips'),('L10','up'),('E10','hips'),('L11','idle'),('E11','face'),('duck','shy'),('L12','up')],emo=[(0,'angry'),('L1','surprised'),('L3','surprised'),('L6','happy'),('L7','shy'),('go','angry'),('L10','angry'),('rosa','happy'),('E11','surprised'),('duck','sad'),('L12','angry')],look=[(0,(.5,0)),('duck',(.5,.8)),('L12',(.4,-.1))])
    if t>ro-.2: B(c,S,t,'rosa',[('rosa',2100),('rosa',1400,1.4)],985,1.13,face=-1,pose=[(0,'idle'),('L11','think'),('E11','shrug'),('duck','idle')],emo=[(0,'happy'),('L11+1.4','surprised')],look=[(0,(.4,0)),('L11+1.2',(.4,.9)),('duck',(.4,.2))])
    if t>du-.4: [duckS(c,S.tr(t,[(du-.4,1900+i*130),(du-.4,1180+i*130,2.2)]) if t<du+1.8 else 1180+i*130,1010+(i%2)*16,1.2,t+i,-1,walk=t*14 if t<du+1.8 else 0) for i in range(4)]
    puffat(c,S,t,500,470,.82,[(0,'surprised'),('L6','laugh'),('L8','sad'),('L10','surprised'),('rosa','happy')],look=(.5,.3)); c.restore(); iris(c,t,S.dur)
def s03(c,S,t):
    T=S.T; c1,w1,c2,ra,c3,sn,c4,co=map(T,('c1','walk1','c2','rain','c3','snore','c4','copy')); out=c1<=t<T('L17')-.05
    cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1300,600,1.25),4),('c1',(1430,680,1.5),.5),('walk1',(1390,690,1.45),.3),('L3-.1',(1590,720,1.8),.4),('L4-.1',(1220,660,1.9),0),('c2',(1370,560,1.3),0),('L6-.1',(1330,600,1.5),.4),('L7-.1',(1400,480,1.6),.4),('L8-.1',(1330,650,1.8),0),('c3',(1390,700,1.5),0),('L10-.1',(1330,740,1.6),.4),('snore',(1440,740,1.55),.4),('L11-.1',(1290,650,1.9),0),('c4',(1330,640,1.35),0),('L13-.1',(1330,660,1.7),.4),('L17-.1',(1290,620,1.6),0),('E17',(1290,560,1.05),1.6)]),ww=TW); sq(c,S,t,f=False)
    deskS(c,1010,985); 
    if out:
        a=c1<=t<c2; b=c2<=t<c3; d=c3<=t<c4; e=t>=c4
        if a: # a chalk shadow
            c.save(); c.translate(1400,1040); c.concat(skia.Matrix.MakeAll(1,-.32,0,0,.52,0,0,0,1)); c.saveLayer(None,lpaint(.95,0xFFFFFF)); char(c,'mayor',0,0,1.15,1,.4,pose='wave',shadow=False); c.restore(); c.saveLayer(None,lpaint(1.,0xD2AE7E)); c.scale(.9,.93); char(c,'mayor',0,-14,1.15,1,.4,pose='wave',shadow=False); c.restore(); [c.drawCircle(8+q*28,-368,9,F(0xFFFFFF)) for q in(-1,1)]; c.drawPath(path(('M',-22,-318),('Q',8,-292,38,-318)),K(0xFFFFFF,8)); c.restore()
        mx=[(0,1200),('walk1+.2',1010,1.1),('walk1+1.5',1230,1.)] if a else [(0,1330)] if b else [(0,1230),('L10+.8',1130,1.)] if d else [(0,1230)]
        cop=dict(pose=[(0,'hips'),('c4+.8','up'),('L12+.6','up'),('L12+2','wave'),('L12+3.2','hips'),('copy','pointup'),('copy+1','think'),('copy+2','dance'),('L13','point'),('L15','up'),('L17','shrug')],emo=[(0,'happy'),('L12+1','surprised'),('copy+1','surprised'),('L13','angry')])
        B(c,S,t,'mayor',mx,985,1.2,sh=0,face=[(0,1)],look=(.5,.4) if a and t>w1 else (.5,-.1),**(cop if e else dict(pose=[(0,'open'),('L2','up'),('walk1','idle'),('walk1+2.7','shrug'),('L4','up'),('c2','hips'),('L6','open'),('rain+.5','shy'),('L8','up'),('c3','hips'),('L10','point'),('snore','hips'),('L11','up')],emo=[(0,'happy'),('walk1+2.6','surprised'),('L4','angry'),('c2','happy'),('rain+.3','surprised'),('rain+1.4','sad'),('L8','angry'),('c3','happy'),('snore+.6','surprised'),('L11','angry')])))
        if a: B(c,S,t,'toby',1660,992,1.15,face=-1,pose=[(0,'point'),('E1','up'),('walk1','idle'),('L3','shrug')],emo=[(0,'laugh'),('walk1','happy'),('L3','shy')],look=(.4,.2)); c.drawCircle(1476,890,1,F(0xffffff))
        if b:
            px,py=S.tr(t,[('c2',1700),('c2',1360,1.2)]),400; c.drawOval(skia.Rect.MakeLTRB(px-190,960,px+190,1030),F(INK,.45)); k=t>ra; puffat(c,S,t,px,py,1.1,[(0,'happy'),('rain','surprised'),('rain+.6','laugh'),('L7','shy')],gnd=0,look=(0,.6),arms='up' if t<ra else 'idle',sq=.06*sin(t*24)*(ra<t<ra+1.8),col=mix(0xFFFFFF,0x9FB4DC,ease((t-ra+.3)/.4)*(1-ease((t-ra-2)/.8))))
            if k and t<ra+2.4: [c.drawLine(px-130+h01(i,1)*260,py+70+((t*900+h01(i,2)*560)%560),px-134+h01(i,1)*260,py+100+((t*900+h01(i,2)*560)%560),K(0x5DB9F0,7)) for i in range(26)]; splashes(c,t,16,px-160,px+160,985,1015)
        if d:
            q=ease((t-c3-.5)/.5); c.save(); c.translate(lerp(1500,1760,q),1010); c.rotate(-84*q); char(c,'bob',0,0,1.13,-1 if 0 else 1,t,pose='idle' if q<1 else 'tum',emo='happy' if t<sn else 'closed',talk=S.talk('bob',t),shadow=False); c.restore()
            if t>sn: [text(c,'z',1330+k*90,850-k*190,int(40+k*60),0xFFFFFF,10,0x5A4A9A) for k in((t*.4+i/3)%1 for i in range(3))]; ltitle(c,ZZ,1560,790,80,0xFFFFFF,back((t-sn)/.4)*(1+.05*sin(t*5)),20,-6)
        if e: B(c,S,t,'mina',1500,985,1.15,face=1,look=(.5,-.1),**cop)
    else: B(c,S,t,'mayor',1230,985,1.2,sh=0,pose=[(0,'hips'),('L17','up'),('L17+.9','shrug'),('E17','shy')],emo=[(0,'happy'),('L17','angry'),('L17+1','surprised'),('E17','sad')],look=(.5,0))
    if t<c1 or t>T('L17')-.05:
        if t<c1: [B(c,S,t,n,x,985+(i%2)*10,1.13,face=-1,pose='wave' if i==1 else 'idle',emo='happy') for i,(n,x) in enumerate((('toby',1480),('bob',1630),('mina',1770)))]; puffat(c,S,t,1900,470,.85,'happy',face=-1)
    for m in('L4','L8','L11'):
        if 0<=t-T(m)<.9: ltitle(c,NEXT,1250 if m!='L8' else 1330,440,100,0xFF8A8A,back((t-T(m))/.2),26,-6)
    c.restore(); iris(c,t,S.dur)
def s04(c,S,t):
    T=S.T; st,bu,an,gr,ro,so,be=map(T,('statue','bus','ant','grr','rosa','shoo','bench'))
    if t<st:
        cam(c,S.tr(t,[(0,(900,560,1.05)),(0,(1100,620,1.3),5)]),ww=TW); sq(c,S,t); Z(c,S,t,[(0,500),(0,1250,5.4)],1000,1.2,emo='happy'); c.restore()
    elif t<bu:
        cam(c,S.tr(t,[(st,(1050,560,1.15)),('L2-.1',(1130,600,1.4),.6),('E2+.6',(1060,560,1.15),1.2)]),ww=TW); sq(c,S,t,f=False); statue(c,1000,985,t); Z(c,S,t,1250,990,1.2,pose=[(0,'pointup'),('L1+3','hips'),('L2','open'),('E2+.2','hips'),('E2+1.2','tum')],emo=[(0,'happy'),('L1+3.4','surprised'),('L2','happy'),('E2+.8','sad')],face=[(0,1),('L2',-1)],look=(.5,-.5)); c.restore()
    elif t<T('L5')-.1 and t<an:
        q=t-bu; z=t>T('L4')+3.4 if 0 else False; e=T('E4')+.9
        if t<e: bx=S.tr(t,[('bus',2900),('bus',1500,1.4),(e-.3,500,2.)]); cam(c,(1420 if 1 else bx,600,1.15),5,t,ww=TW); sky(c,'day'); lay(c,'cw',.25,-40,dx=t*200,a=.9); lay(c,'hwet',.45,20,dx=t*400); wld(c); c.save(); c.translate(((t*900)%700)-700,0); c.drawImage(IM('tday'),0,0,LIN); c.restore(); bus(c,1150,990,t,True,1); c.save(); c.translate(1470,860); c.rotate(78+9*sin(t*13)); sf(c,'mayor',0,390*1.1*0+0,1.1,-1,t,1.,.93,True,'scared',S.talk('shad',t),(-.2,-.5),pose='up',lean=6*sin(t*17),sx=.9); c.restore(); [c.drawLine(1500+i*60,560+i*90,1800+i*60,560+i*90,K(0xFFFFFF,9,.7)) for i in range(4)]; c.restore()
        else: cam(c,(1250,680,1.6),ww=TW); sq(c,S,t); sf(c,'mayor',1250,995,1.2,1,t,1.,.93,True,'sad',S.talk('shad',t),(.2,.2),pose=S.st(t,[(0,'shy'),('L5','shrug')]),lean=5*sin(t*5)*(t<e+1)); stars(c,1250,560,(t*.8)%1,6,130) if t<e+1.4 else None; c.restore()
    elif t<an:
        cam(c,(1250,680,1.6),ww=TW); sq(c,S,t); sf(c,'mayor',1250,995,1.2,1,t,1.,.93,True,'sad',S.talk('shad',t),(.2,.2),pose='shrug'); c.restore()
    elif t<ro:
        run=t>gr+.8; cam(c,S.tr(t,[(an,(1250,900,3.2)),('L6+2',(1250,640,1.35),1.2),('grr',(1250,620,1.25),.3),('L8-.1',(1250,640,1.7),.4)]),8*(gr+.2<t<gr+1.4),t,ww=TW); sq(c,S,t); up=ease((t-T('L6')-1.8)/1.); sf(c,'mayor',1310,1000,1.2+.25*(gr<t<T('E7')),1,t,lerp(.1,1.,up),.9,True,S.st(t,[(0,'happy'),('grr','angry'),('L8','shy')]),max(S.talk('shad',t),.9*(gr+.1<t<gr+1.4)),(-.3,.5),pose=S.st(t,[(0,'hips'),('grr','up'),('L8','shy')])); ant(c,1220,1010,.62,t,S.st(t,[(0,'surprised'),('L6+2','laugh' if 0 else 'happy'),('grr','angry'),('L8','happy')]))
        if t>gr-.5: [char(c,n,x+(x-1250)*max(0,t-gr-.7-i*.1)*1.4,985+(i%2)*8,1.13,(1 if x<1250 else -1) if not run else (-1 if x<1250 else 1),t,walk=t*13+i if run else None,run=1 if run else 0,pose='up',emo='scared' if t>gr+.2 else 'surprised') for i,(n,x) in enumerate((('bob',880),('lee',1650),('ann',1780),('toby',740)))]
        if gr+.1<t<gr+1.7: ltitle(c,GRR,1250,330,140,0xFF8A8A,back((t-gr-.1)/.2)*(1+.04*sin(t*30)),30,-5)
        c.restore()
    elif t<be:
        cam(c,S.tr(t,[(ro,(1200,620,1.3)),('L9-.1',(1200,640,1.6),.5),('shoo',(1200,620,1.3),.3),('L10-.1',(1000,640,1.6),.4)]),ww=TW); sq(c,S,t); B(c,S,t,'rosa',1400,985,1.14,sh=0,pose=[(0,'hips'),('shoo','face')],emo=[(0,'happy'),('shoo','surprised')],face=1); k=ease((t-so)/.5); sf(c,'rosa',lerp(1430,1290,k),995,1.14,-1,t,lerp(0,1.,k),lerp(.45,.93,k),t>so,'angry',.6*abs(sin(t*9))*(so<t<so+2.4),(.5,0),pose='point' if int(t*3)%2 else 'pointup'); Z(c,S,t,[(0,1000),('shoo+.3',880,.8),('E10',300,1.8)],1000,1.2,face=1,pose=[(0,'idle'),('L9','open'),('shoo','up'),('L10','shrug')],emo=[(0,'happy'),('shoo','scared'),('L10','shy')]); c.restore()
    else:
        cam(c,S.tr(t,[(be,(1150,600,1.3)),('L11-.1',(1010,660,1.6),.5),('L12-.1',(1230,630,1.7),.4),('E12+.5',(1230,640,1.8),1),('L13-.1',(1230,630,2.),.6),('E13+.3',(1200,580,1.15),2)]),ww=TW); sq(c,S,t,'gold','tgold'); bench(c,1240,985); sf(c,'mayor',1250,880,1.15,-1,t,1.,.93,True,S.st(t,[(0,'happy'),('L12','laugh' if 0 else 'happy'),('E12+.8','sad'),('L13','sad')]),S.talk('shad',t),(.4,0) if t<T('E12') else (.2,.5),sit=True,pose=S.st(t,[(0,'idle'),('L12','open'),('E12','idle'),('L13','shy')])); [c.drawPath(path(('M',1250+d*30-20,878),('L',1250+d*30-26,965),('L',1250+d*30-50,968)),K(INK,32,.95)) for d in(-1,1)]
        B(c,S,t,'mina',960,985,1.14,face=1,pose=[(0,'idle'),('L11','open'),('E11','idle')],emo=[(0,'happy'),('E12+1','sad')]); B(c,S,t,'toby',800,992,1.14,face=1,emo=[(0,'happy'),('E12+1','sad')],pose=[(0,'hips')]); c.restore()
    iris(c,t,S.dur)
def s05(c,S,t):
    T=S.T; ra,go,el,no,su,ru=map(T,('rabbit','goose','ele','now','sunset','run'))
    if T('L4')+1.2<=t<no:
        cam(c,S.tr(t,[(T('L4')+1.2,(960,560,1.05)),('rabbit',(1080,520,1.25),1.2),('L7+1.4',(960,560,1.1),1)])); wld(c); bedroom(c); glow(c,1180,430,470,0xFFE3A0,.95); c.drawCircle(1180,430,300,F(0xFFEDC0,.75)); X,Y=1180,440
        for a,b,fn,z in((ra,go,rabbit,1.35),(go,el,goose,1.35),(el,no,badele,1.45)):
            if a<=t<b: k=back(clamp((t-a)/.45)); fn(c,X-10,Y+20,z*max(.01,k),t,col=INK,eye=0xFFEDC0)
        if t<ra: sf(c,'mayork',X,Y+190,1.5,-1,t,1.,.93,True,'happy',0,pose='wave')
        bed(c,560,985,t); em=S.st(t,[(0,'scared'),('rabbit+.5','happy'),('goose+.5','laugh'),('ele+.4','surprised'),('ele+1.2','laugh'),('E7+.8','closed')]); XH['mayork']=ktop; char(c,'mayork',430,880,1.2,1,t,sit=True,pose='shy' if t<ra else 'up' if go<t<T('E7') else 'idle',emo=em,shadow=False,look=(.6,-.3)); XH.clear(); quilt(c,560,985); candle(c,960,980,1.,t); rr(c,900,980,120,24,6,0x8A5A3A,5); c.restore(); a=T('L4')+1.2; flash(c,max(0,1-abs(t-a)/.4),0xFFF0C8)
    else:
        out=t>=su and t<T('L11')-.1
        ev=True; cam(c,S.tr(t,[(0,(1000,540,1.05)),(0,(1100,600,1.3),4),('L1-.1',(1120,640,1.7),.5),('L2-.1',(1370,680,1.7),0),('L3-.1',(1120,640,1.7),0),('now',(1220,620,1.4),0),('L9-.1',(1120,640,1.9),.5),('sunset',(760,480,1.35),.6),('L11-.1',(1430,680,1.7),0),('L12-.1',(1470,680,1.8),.4),('L13-.1',(1120,640,1.6),0),('run',(1300,560,1.05),.4)]),ww=2200); wld(c); c.drawImage(IM('hall'),0,0,LIN)
        if ev: c.save(); c.clipRect(skia.Rect.MakeXYWH(407,307,286,316)); c.drawRect(skia.Rect.MakeXYWH(400,300,300,330),grad(300,630,(0xE8768A,0xFFC97A))); sy=400 if t<su else lerp(490,590,clamp((t-su)/16)); glow(c,560,sy,190,0xFFF0B0,.8); c.drawCircle(560,sy,54,F(0xFFE27A)); c.restore(); c.drawPath(poly([(420,620),(700,620),(1150,1080),(560,1080)]),F(0xFFC97A,.16))
        deskS(c,1300-60,985) if 0 else None; rr(c,1190,850,220,22,8,0xC9905C,6); [c.drawLine(q,872,q,985,K(OL,18)) or c.drawLine(q,872,q,985,K(0x8A5A3A,10)) for q in(1210,1390)]; candle(c,1360,850,.6,t); [ (rr(c,q-20,822,40,28,8,0xFFFFFF,4),c.drawPath(path(('M',q+20,828),('Q',q+36,834,q+20,842)),K(OL,4))) for q in(1230,1295)]
        rf=t>T('L13')+1.2; B(c,S,t,'mayor',[(0,1080),('run+.1',2500,2.4)],985,1.2,sh=0,face=1,pose=[(0,'idle'),('L1','open'),('E1-.6','shy'),('L3','up'),('L3+.7','shy'),('L4','open'),('now','shy'),('L9','face'),('sunset','idle'),('L10','face'),('L13','pointup'),('run','reach')],emo=[(0,'happy'),('L1+2','sad'),('L3','angry'),('L3+.7','sad'),('L4','happy'),('now','happy'),('E8','sad'),('L9','surprised'),('L10','scared'),('L13','happy'),('run','scared')],look=[(0,(.4,.1)),('E1-.8',(.3,.8)),('L2',(.5,0)),('L10',(-.7,-.2)),('L13',(.4,-.1))])
        for n,x,i in(('toby',1510,0),('mina',1670,1)): B(c,S,t,n,[(0,x),('run+.3',2600+i*100,2.3)],985+i*4,1.14,face=[(0,-1)],sa=.5,pose=[(0,'idle'),('L2','open' if not i else 'idle'),('E2','idle'),('L8','open' if i else 'idle'),('E8','idle'),('L11','point' if i else 'face'),('L12','up' if not i else 'face'),('run','reach')],emo=[(0,'sad'),('L4','happy'),('now','happy'),('E8','sad'),('sunset','surprised'),('L12','scared'),('L13','happy')],look=(.5,0))
        puffat(c,S,t,S.tr(t,[(0,1850),('sunset',860,.1)]) if t<T('L11')-.1 else S.tr(t,[('L11',1850),('run',2600,2)]),S.tr(t,[(0,430),('sunset',520,.1)]) if t<T('L11')-.1 else 430,.8,[(0,'sad'),('L4','happy'),('now','happy'),('sunset','scared')],face=-1,look=(.5,.2),gnd=0); c.restore()
    iris(c,t,S.dur)
def ktop(c,C,t,talk,emo): c.save(); c.translate(6,-56); c.rotate(-7); shp(c,poly([(-34,0),(-38,-56),(38,-56),(34,0)]),0x2E2440,5); ell(c,0,2,56,11,0x2E2440,5); c.drawLine(-34,-12,34,-12,K(0xF2C230,9)); c.restore()
def hills_(c,S,t,k):
    """k: 0 sunset, 1 night"""
    sky(c,'sunset'); (sky(c,'night',a=k) if k>0 else None); wld(c,.15); y=lerp(520,760,clamp(k*1.3)); (glow(c,560,y,460,0xFFE9B0,.8*(1-k)),c.drawCircle(560,y,86,F(0xFFE27A,1-clamp(k*1.6-.6)))) if k<1 else None; c.restore(); lay(c,'cw',.25,-60,dx=-t*8,a=.35*(1-k)+.02); lay(c,'hwet',.4,60,a=1-k); lay(c,'hnight',.4,60,a=k) if k>0 else None; wld(c); c.drawImage(IM('hillS'),0,0,LIN,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xff000000|mix(0xF4C0B8,0x6A74B8,k),skia.BlendMode.kModulate)))
def s06(c,S,t):
    T=S.T; co,la,da,lp=map(T,('come','laugh','dark','lamp')); k=ease((t-da)/2.); lon=t>lp+.8; X=1500; 
    cam(c,S.tr(t,[(0,(1450,430,1.1)),(0,(1480,380,1.3),5),('L1-.1',(1500,260,1.9),.6),('come',(1150,480,1.15),.8),('L3-.1',(1300,500,1.35),.5),('L4-.1',(1480,300,1.6),.5),('L5-.1',(1130,560,1.8),.5),('L7-.1',(1490,330,1.6),.4),('L8-.1',(1130,560,1.9),0),('laugh',(1300,470,1.35),.4),('L9-.1',(1130,560,1.7),.5),('L10-.1',(1500,350,1.6),.4),('dark',(1300,470,1.15),.6),('L12-.1',(1130,560,1.6),.4),('L13-.1',(850,600,1.6),.4),('lamp',(1130,540,1.4),.4),('L14-.1',(1330,470,1.5),.6),('E14+.2',(1220,470,1.1),1.6)]),ww=FW); hills_(c,S,t,k)
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xff000000|mix(0xFFE6E2,0xAAB2E4,k*(1-.75*ease((t-lp-.8)/.4))),skia.BlendMode.kModulate)))
    g=clamp(t/9.); warm=ease((t-T('L5'))/2)*.0; st=lerp(1.25,1.85,ease(g))-.55*ease((t-T('L5')-1)/3); al=lerp(.8,.5,g)+.25*ease((t-T('L5')-1)/3); al*=1-ease((t-da-.3)/1.8)
    if t<lp+.7: sf(c,'mayor',X,gy(X)+12,1.12,-1 if t>co else 1,t,1.,al,True,S.st(t,[(0,'sad'),('L4','sad'),('L5+3','surprised'),('L6+1','happy'),('laugh','laugh'),('L9','happy'),('L10','surprised'),('dark','scared')]),S.talk('shad',t),(.4,.3) if t>co else (.2,.4),pose=S.st(t,[(0,'idle'),('L1','face'),('L3','idle'),('L4','hips'),('L7','open'),('laugh','tum'),('L9','idle'),('L10','open'),('dark','up')]),sx=lerp(.95,.72,g),sy=st)
    mx=1130; 
    if t>co-.1:
        lh_=(lambda c,h:lantern(c,h[0]+4,h[1]+20,1.,lon,t))
        if lon: q=back((t-lp-.8)/.6); sf(c,'mayor',mx+190,gy(mx+190)+4,1.2*max(.02,q),-1 if t>T('L14')-.1 else 1,t,1.,.93,True,'happy',S.talk('shad',t),(.3,0),pose=S.st(t,[(0,'hips'),('L14','open'),('E14','wave')]),sy=1.12); 
        B(c,S,t,'mayor',[('come',300),('come',mx,2.4)],[('come',gy(300)),('come',gy(mx)+8,2.4)],1.2,sh=0,face=[(0,1),('L14',1)],pose=[(0,'reach'),('L3','up'),('E3','face'),('L5','shy'),('L6','open'),('L8','shrug'),('laugh','tum'),('L9','open'),('E9','idle'),('dark','reach'),('L12','up'),('L13','shy'),('lamp','hold'),('E14','hold')],emo=[(0,'scared'),('L4','sad'),('L6','happy'),('L8','shy'),('laugh','laugh'),('L9','happy'),('dark','scared'),('L13','sad'),('lamp+.8','happy'),('E14','laugh')],look=[(0,(.6,-.6)),('L12',(.6,0)),('L13',(-.4,0)),('L14',(.7,-.2))],hold=lh_ if t>lp else None)
        for n,x,i in(('mina',900,0),('toby',770,1)): B(c,S,t,n,[('come+.6',150-i*90),('come+.6',x,2.6)],[('come+.6',gy(150)),('come+.6',gy(x)+10,2.6)],1.12,sh=0,face=1,pose=[(0,'idle'),('L13','open' if not i else 'idle'),('E13','idle'),('lamp+1','up')],emo=[(0,'sad'),('laugh','laugh'),('L9','happy'),('dark','scared'),('lamp+1','laugh'),('L14','happy')],look=(.6,-.2))
        puffat(c,S,t,[('come+.6',0),('come+.6',830,2.6)],420,.75,[(0,'sad'),('laugh','laugh'),('L9','happy'),('dark','scared'),('lamp+1','laugh')],gnd=0,look=(.6,.1))
    c.restore()
    if lon: hearts(c,1225,330,t-T('E14'),8) if t>T('E14') else None
    c.restore(); iris(c,t,S.dur)
def lie(c,n,x,y,s,a,t,**kw): c.save(); c.translate(x,y); c.rotate(a); char(c,n,0,0,s,1,t,shadow=False,**kw); c.restore()
def s07(c,S,t):
    T=S.T; pu,sp,cr,no,so,en=map(T,('pud','splash','crawl','noon','song','end')); n=5; A5=(en-so)/n; ph=int((t-so)/A5) if so<=t<en else 5 if t>=en else -1; BB=lambda i:26*abs(sin(t*7+i))
    if t<cr:
        cam(c,S.tr(t,[(0,(900,560,1.05)),(0,(1000,620,1.3),5),('L1-.1',(1150,650,1.6),.4),('pud',(1200,680,1.4),.5),('L3-.1',(1010,650,1.8),.4),('L4-.1',(1230,640,1.8),0),('splash',(1200,680,1.35),.2)]),10*max(0,1-abs(t-sp-.75)/.25),t,ww=TW); sq(c,S,t,f=False); puddle(c,1330,1012,190)
        Z(c,S,t,[(0,760),(0,1210,T('L1')),('splash',1330,.4),('splash+1',1620,.8)],[(0,1000),('splash',860,.25),('splash+.3',1008,.25)],1.2,face=[(0,1),('pud',1),('L4',-1),('splash',1)],pose=[(0,'hips'),('L1','up'),('E1','hips'),('L2','point'),('L3','hips'),('splash','up')],emo=[(0,'happy'),('splash','laugh')])
        B(c,S,t,'mayor',[(0,540),(0,985,T('L1')+.4),('splash+.5',1330,.4)],[(0,985),('splash+.5',840,.25),('splash+.75',1000,.25)],1.2,sh=0,face=1,pose=[(0,'hips'),('L1+.4','up'),('E1+.4','hips'),('L3','shrug'),('splash+.4','up'),('splash+1.4','shy')],emo=[(0,'happy'),('pud','surprised'),('L3','sad'),('splash+.4','scared'),('splash+1.3','sad')]); drips(c,1330,1000,(t-sp-.35)/.9); drips(c,1330,1000,(t-sp-.95)/1.,21); ltitle(c,SPL,1330,420,110,0xFFFFFF,back((t-sp-.95)/.2),26,-7) if 0<t-sp-.95<1.3 else None
        [B(c,S,t,n_,x,985+(i%2)*8,1.12,face=1,pose=[(0,'wave' if i else 'up'),('L2','idle'),('splash+1','up')],emo=[(0,'laugh'),('L2','happy'),('splash','laugh')],look=(.6,0)) for i,(n_,x) in enumerate((('toby',300),('mina',455)))]; c.restore()
    elif t<no:
        q=t-cr; w=T('L5')+(T('E5')-T('L5'))*.5
        if t<w: x=S.tr(t,[('crawl',700),('crawl',1500,w-cr+.4)],lin=True); cam(c,(x+70,800,1.6),ww=TW); sq(c,S,t,f=False); sf(c,'mayor',x+230,1018,1.2,1,t,0.,.7,True,'laugh',0,(.3,0),ln=.42,skew=1.2,pose='reach'); lie(c,'mayor',x-150,1000,1.1,84,t,pose='reach',emo='angry' if int(t*2)%2 else 'sad',walk=t*7); [c.drawCircle(x-260-i*40,1000-20*abs(sin(t*6+i)),16-i*3,F(0xD9B98A,.8)) for i in range(4)]; c.restore()
        else: cam(c,S.tr(t,[(w,(760,560,1.2)),('L6-.1',(800,480,1.45),.4),('L7-.1',(760,570,1.4),.4)]),ww=PWD); pb(c,S,t,0.,None,0xF7DDB4,0x4E9A86); sf(c,'mayor',905,560,1.05,-1,t,1.,.85,True,S.st(t,[(0,'laugh'),('L6','happy')]),S.talk('shad',t),(.4,.5),pose=S.st(t,[(0,'up'),('L6','hips')])); c.save(); c.translate(690,900+4*sin(t*20)); c.rotate(0); char(c,'mayor',0,0,1.15,1,t,pose='up',emo=S.st(t,[(0,'scared'),('L7','angry')]),talk=S.talk('mayor',t),squash=.94 if t<T('L7') else 1.06,walk=t*9 if t<T('L6') else None,look=(.4,-.7),shadow=False); c.restore(); B(c,S,t,'mina',300,985,1.1,face=1,emo='laugh',look=(.6,-.4)); B(c,S,t,'toby',1150,990,1.1,face=-1,emo='laugh',look=(.6,-.4)); c.restore()
    elif t<so:
        k=ease((t-no-.8)/1.); cam(c,S.tr(t,[(no,(1250,560,1.1)),('L9-.1',(1190,820,2.2),.6),('L10-.1',(1350,760,1.7),.4)]),ww=TW); sq(c,S,t,f=False); wld(c,.0); c.restore(); q=lerp(1.,.42,k); r=t>T('L10')+.6; q=q if not r else lerp(.42,1.,back((t-T('L10')-.6)/.4)); sc=1.2*lerp(1.,.8,1-(q-.42)/.58)
        sf(c,'mayor',1400,1000,sc,-1,t,1.,.93,True,S.st(t,[(0,'happy'),('L10','laugh')]),S.talk('shad',t),(.4,.1),pose=S.st(t,[(0,'hips'),('L10+.6','up')]),squash=q); char(c,'mayor',1180,990,sc,1,t,pose='hips',emo=S.st(t,[(0,'surprised'),('L9','sad'),('L10','happy')]),talk=S.talk('mayor',t),squash=max(.42,q if not r else q),shadow=False,look=(.5,.1)); [duckS(c,900-i*120,1000,1.2,t+i,1) for i in range(2)]; c.restore()
    else:
        z=ph; u=t-so-max(0,ph)*A5; XX=lambda x:x
        if z in(0,3,5):
            cam(c,S.tr(t,[(so,(1300,560,1.02)),(so,(1300,600,1.2),A5)]) if z==0 else (1300+60*sin(t),560,1.05),ww=TW); sq(c,S,t,f=False); P=('dance',) if z!=3 else ('up','wave','dance'); pz=P[int(u*2)%len(P)]
            for i,(n_,x) in enumerate((('rosa',640),('toby',800),('mina',960),('bob',1650),('ann',1800),('gus',1950))): B(c,S,t,n_,x,985+(i%2)*12,1.12,pose=P[(int(u*2)+i)%len(P)],emo='laugh',face=1 if x<1300 else -1,bob=BB(i)); 
            j=sin(t*3.5)*50; sf(c,'mayor',1420+j,1000,1.22,-1 if z==3 else 1,t,1.,.95,True,'laugh',0,(.3,0),pose=pz,bob=BB(0)); char(c,'mayor',1180+j,990,1.22,1,t-.25,pose=pz if z!=5 else 'tum',emo='laugh',bob=26*abs(sin((t-.25)*7)) if z!=5 else 0,shadow=False); puffat(c,S,t,1300,400,.85,'laugh',arms='up'); notes(c,1300,560,t,9); c.restore()
        elif z==1: # duck walk
            cam(c,(700+u*110+300,640,1.25),ww=TW); sq(c,S,t,f=False); x=760+u*130
            [duckS(c,x+640-i*0+130*i-0,1000,1.3,t,1,walk=t*9+i) for i in range(2)]; sf(c,'mayor',x+430,1000,1.12,1,t,1.,.95,True,'laugh',0,walk=t*9,squash=.72,pose='hips',lean=6*sin(t*9)); char(c,'mayor',x+190,992,1.12,1,t,walk=t*9+1,squash=.72,pose='hips',emo='laugh',lean=6*sin(t*9+1),shadow=False); B(c,S,t,'mina',x-20,985,1.1,walk=t*9+2,squash=.8,pose='hips',emo='laugh',lean=6*sin(t*9+2)); B(c,S,t,'toby',x-200,990,1.1,walk=t*9+3,squash=.8,pose='hips',emo='laugh',lean=6*sin(t*9+3)); notes(c,x+200,560,t,7); c.restore()
        elif z==2: # big spins
            cam(c,(1300,560,1.05)); sky(c,'gold'); wld(c); [c.drawPath(poly([(1300,560),(1300+cos(a)*1500,560+sin(a)*1500),(1300+cos(a+.2)*1500,560+sin(a+.2)*1500)]),F(0xFFF6D8,.28)) for a in [i*pi/8+t*.4 for i in range(16)]]; ell(c,1300,960,620,80,0xFFF0C8,6); f=1 if sin(t*5)>0 else -1; w=max(.25,abs(sin(t*5)))
            c.save(); c.translate(1500,970); c.scale(w,1); sf(c,'mayor',0,0,1.35,f,t,1.,.95,True,'laugh',0,pose='up',bob=BB(0)*.6); c.restore(); c.save(); c.translate(1110,960); c.scale(w,1); char(c,'mayor',0,0,1.35,-f,t,pose='up',emo='laugh',bob=BB(0)*.6,shadow=False); c.restore(); notes(c,1300,520,t,10); c.restore()
        elif z==4: # everybody's shadows on the wall
            cam(c,(960,560,1.02)); wld(c); c.drawRect(skia.Rect.MakeLTRB(-200,-200,2200,820),F(0xF7DDB4)); [c.drawRect(skia.Rect.MakeXYWH((i*230+(i%3)*70)%2000-40,60+(i*97)%700,70,26),F(0xE8C894)) for i in range(26)]; c.drawRect(skia.Rect.MakeLTRB(-200,820,2200,2600),F(0xE3C08E)); c.drawLine(-200,820,2200,820,K(OL,6)); L=(('rosa',300),('toby',560),('mina',760),('mayor',1010),('gus',1290),('bob',1530)); [sf(c,n_,x+60,830,1.55,1,t-(.9 if n_=='toby' else 0),1.,.9,n_=='mayor','laugh',0,pose='dance',bob=BB(i)) for i,(n_,x) in enumerate(L)]; [char(c,n_,x,1010,1.05,1,t,pose='dance',emo='laugh',bob=BB(i),shadow=False) for i,(n_,x) in enumerate(L)]; c.restore()
        for i in range(40): k=(t*.2+h01(i,1))%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
        [flash(c,max(0,1-abs(t-so-i*A5)/.12)*.7,0xFFF3C4) for i in range(1,n+1)]
    iris(c,t,S.dur)
def s08(c,S,t):
    T=S.T; bo,wa,de,sk=map(T,('bonk','wave','deal','shake'))
    if T('L1')-.1<=t<T('L2')-.1:
        op=1 if t<bo+.5 else 1-ease((t-bo-.5)/.15); hit=t>bo+.62; cam(c,S.tr(t,[(0,(820,600,1.35)),('bonk',(760,620,1.5),.4)]),14*max(0,1-abs(t-bo-.75)/.25),t,ww=PWD); pb(c,S,t,op); x=S.tr(t,[(0,1150),('bonk',860,.6)]); Z(c,S,t,360,990,1.18,face=1,pose=[(0,'point'),('bonk','hips')],emo=[(0,'happy'),('bonk+.7','laugh')]); char(c,'mayor',x-40*hit,985,1.18,-1,t,walk=x/28 if bo<t<bo+.6 else None,pose='face' if hit else 'idle',emo='scared' if hit else 'surprised',talk=0,shadow=False,squash=.94 if hit and t<bo+1 else 1,lean=-6*hit)
        if hit: ltitle(c,BONK,860,290,120,0xFFE066,back((t-bo-.62)/.2),28,-7); stars(c,820,500,(t*.9)%1,7,140)
        c.restore()
    else:
        g=t>=wa; cam(c,S.tr(t,[(0,(1200,600,1.4)),(0,(1160,640,1.6),3),('L2-.1',(1130,640,1.7),0),('L3-.1',(1330,640,1.8),.4),('L4-.1',(1130,640,1.8),.4),('wave',(1230,560,1.),.7),('L5+4',(1230,600,1.25),3),('deal',(1230,630,1.6),.6),('L7-.1',(1330,640,1.8),.4),('L8-.1',(1130,640,1.8),0),('L9-.1',(1330,640,1.8),0),('L10-.1',(1130,640,1.8),0),('shake',(1230,620,1.5),.4)]),ww=TW); sq(c,S,t,f=False); bench(c,1230,985)
        sitter(c,S,t,'mayor',1130,862,1.16,face=1,pose=S.st(t,[(0,'tum'),('L2','shrug'),('E2','idle'),('L4','open'),('wave','wave'),('L6','open'),('E6','idle'),('L8','pointup'),('E8','idle'),('L10','hips'),('shake','reach')]),emo=S.st(t,[(0,'sad'),('L2','surprised'),('wave','happy'),('E5','laugh'),('deal','shy'),('L8','happy'),('shake','laugh')]),look=(.6,0) if not wa<t<T('E5') else (.2,.1)); sf(c,'mayor',1340,874,1.14,-1,t,1.,.94,True,S.st(t,[(0,'happy'),('L3','shy'),('wave','laugh'),('deal','surprised'),('L7','happy'),('shake','laugh')]),S.talk('shad',t),(.5,0),sit=True,pose=S.st(t,[(0,'hips'),('L3','idle'),('wave','wave'),('deal','idle'),('L7','pointup'),('E7','idle'),('L9','open'),('E9','idle'),('shake','reach')])); [c.drawPath(path(('M',1340+d*28,872),('L',1340+d*28-10,966),('L',1340+d*28-36,970)),K(INK,30,.95)) for d in(-1,1)]
        if g: [B(c,S,t,n_,x,1000+(i%2)*10,1.1,face=1 if x<1230 else -1,pose=[(0,'wave'),('deal','idle'),('shake','up')],emo=[(0,'laugh'),('deal','happy'),('shake','laugh')]) for i,(n_,x) in enumerate((('rosa',360),('toby',560),('mina',740),('bob',1680),('ann',1830),('lee',1980)))]
        else: puffat(c,S,t,800,470,.8,'happy',look=(.5,.3))
        if t>sk: hearts(c,1235,480,t-sk-.4,10)
        c.restore()
    iris(c,t,S.dur)
AUD=(('rosa',420),('gus',590),('ann',760),('toby',930),('mina',1090),('bob',1400),('lee',1545))
def s09(c,S,t):
    T=S.T; tr,he,bu,td,ch=map(T,('try','help','build','tada','cheer')); SX,SY=1240,430
    cam(c,S.tr(t,[(0,(1230,560,1.)),('L1-.1',(1680,640,1.5),.8),('try',(1240,540,1.25),.8),('L2-.1',(950,690,1.7),0),('L3-.1',(1470,690,1.7),0),('L4-.1',(560,690,1.7),0),('L5-.1',(1240,500,1.4),0),('help',(1000,720,1.5),.5),('L6+4',(1240,560,1.05),1.2),('tada',(1240,520,1.15),.3),('L7-.1',(1680,650,1.6),0),('L8-.1',(1680,650,1.6),0),('cheer',(1240,560,1.),.6)]),ww=2700); sq(c,S,t,'night','tnight',f=False)
    glow(c,SX,SY,820,0xFFE3A0,.5); [(c.drawLine(q,900,q,90,K(OL,30)),c.drawLine(q,900,q,90,K(0xB07A4E,17))) for q in(SX-560,SX+560)]; rr(c,SX-540,110,1080,650,8,0xFFF3D0,8); c.save(); c.clipRect(skia.Rect.MakeXYWH(SX-536,114,1072,642)); glow(c,SX,SY,640,0xFFFFFF,.8); [c.drawLine(SX-540+i*180,114,SX-540+i*180+10*sin(t+i),760,K(0xF2DCA8,5)) for i in range(1,6)]
    E9=0xFFF3D0
    if t<bu+.2:
        if t<tr: sf(c,'mayor',SX,740,1.25,-1 if t<T('L1') else 1,t,1.,.92,True,'happy',0,pose='wave')
        else:
            k=back((t-tr-.3)/.5); bad=t<T('L5')-.1; badele(c,SX,SY+60,2.3*max(.01,k),t,eye=E9) if bad else sf(c,'mayor',SX,745,1.35,1,t,1.,.92,True,'sad',S.talk('shad',t),(0,.3),pose='shy' if t<he else 'face')
    n_=7
    if t>bu-3.5 or t>he: # the town's shadows fly in
        for i,(n,x) in enumerate(AUD): 
            q=ease((t-bu-.2-i*.42)/.9); 
            if t>bu+.1 and q<1 and q>0: a=lerp(x,SX-180+i*66,q); b=lerp(985,SY+190,q)-240*sin(q*pi); sf(c,n,a,b,1.1*lerp(1,.8,q),1,t,1.,.92,True,'laugh',0,pose='up',lean=q*300)
        pg=clamp((t-bu-.8)/3.3)
        if t>bu+.6:
            z=1.12*lerp(.3,1.,ease(pg)); a=ease(pg*1.2); jig=8*sin(t*26)*(pg<1); elephant(c,SX-40+jig,SY+80,z,t,a=clamp(a+.15),eye=E9,trunk=ease((t-td-.1)/.6),rim=True)
            if pg<1: [c.drawCircle(SX+cos(i*2.4+t*3)*320,SY+80+sin(i*2.4+t*3)*200,60,F(INK,.5)) for i in range(9)]
    c.restore(); c.saveLayer(None,NIGHT)
    if t>td: k=clamp((t-td)/.6); [c.drawLine(SX+cos(a)*(600+80*k),SY+sin(a)*(390+60*k),SX+cos(a)*(690+90*k),SY+sin(a)*(450+80*k),K(0xFFE066,14)) for a in [i*pi/9 for i in range(18)]] if t<td+2.4 else None
    B(c,S,t,'mayor',1775,985,1.2,sh=0,face=-1,pose=[(0,'up'),('E1','open'),('try','hips'),('L5','shy'),('build','face'),('tada','up'),('L7','face'),('L9','shy'),('cheer','up')],emo=[(0,'happy'),('L4','shy'),('L5','sad'),('help','surprised'),('tada','laugh'),('L7','happy'),('cheer','laugh')],look=(.6,-.4),tears=T('L7')<t<ch)
    if t>T('L7')-.2: Z(c,S,t,1560,1000,1.2,face=1,pose=[(0,'hips'),('L8','shy'),('cheer','up')],emo=[(0,'shy'),('cheer','laugh')])
    for i,(n,x) in enumerate(AUD if t<T('L7')-.2 else AUD[:5]): 
        d=he+.9+(0 if n=='toby' else 1.6 if n=='mina' else 2.4+i*.15); r=ease((t-d)/.6) if t>he else 0; fl_=t>bu+.2+i*.42
        if r>0 and not fl_: sf(c,n,x+60*r,1000,1.13+.32*r,1,t,r,.93,r>.5,'happy',0,(.2,-.4),pose='hips' if n!='toby' else 'wave')
        A(c,S,t,n,x,1010+(i%2)*16,1.13,face=1 if x<1240 else -1,pose=[(0,'idle'),('L2','think' if i%2 else 'idle'),('help+1','face' if i%2 else 'idle'),('tada','up'),('L7','idle'),('cheer','up')],emo=[(0,'happy'),('try+1','surprised'),('L4','happy'),('L5','sad'),('help+.9','surprised'),('tada','laugh')],look=(.4,-.6),shadow=True,bob=22*abs(sin(t*7+i))*(t>ch))
    c.restore(); puffat(c,S,t,720,300,.7,[(0,'happy'),('L5','sad'),('help','surprised'),('tada','laugh')],gnd=0,look=(.6,.1),arms='up' if t>td else 'idle') if 0 else puff(c,520,430,.75,t,S.st(t,[(0,'happy'),('L5','sad'),('help','surprised'),('tada','laugh')]),0,look=(.6,-.1),col=0xDCE2FA,arms='up' if t>td else 'idle'); c.restore()
    if t>ch: 
        for i in range(44): k=((t-ch)*.3+h01(i,1)*.8)%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
    iris(c,t,S.dur)
def s10(c,S,t):
    T=S.T; pi_,cl,la=map(T,('pie','close','late'))
    if t<pi_:
        w=T('L0')+rng(S,'L0','E0')*.52
        if t<w: cam(c,S.tr(t,[(0,(900,660,1.3)),(0,(1150,680,1.4),w)]),ww=TW); sq(c,S,t,f=False); puddle(c,1080,1000,190); x=S.tr(t,[(0,560),(0,1500,w+.2)],lin=True); y=985-70*math.exp(-((x-1080)/230)**2); sf(c,'mayor',x+20,y+8,1.18,1,t,0.,.6,True,'happy',0,walk=x/28,ln=.5,skew=1.1); char(c,'mayor',x,y,1.18,1,t,walk=x/28,emo='happy',shadow=False); c.restore()
        else: cam(c,S.tr(t,[(w,(700,600,1.35)),('L1-.1',(740,630,1.6),.4),('L4-.1',(700,560,1.05),.8)]),ww=PWD); pb(c,S,t,1.); u=int((t-T('L1'))*1.1)%2 if t>T('L1') else 0; B(c,S,t,'mayor',430,985,1.18,sh=0,face=1,pose=[(0,'reach'),('L1','open'),('E1','reach'),('L3','point'),('E3','open'),('L4','shrug')],emo=[(0,'happy'),('L3','laugh')]); Z(c,S,t,860,990,1.18,face=-1,pose=[(0,'hips'),('L2','open'),('E2','hips'),('L4','shrug')],emo=[(0,'happy'),('L2','laugh'),('L4','happy')]); (duckS(c,S.tr(t,[('L4+1',1500),('L4+1',620,2.6)]),1010,1.25,t,-1,walk=t*14) if t>T('L4')+1 else None); c.restore()
    elif t<cl:
        cam(c,S.tr(t,[(pi_,(1230,620,1.45)),('L5-.1',(1310,640,1.8),.5)]),ww=TW); sq(c,S,t,f=False); bench(c,1230,985); sitter(c,S,t,'mayor',1095,862,1.16,face=1,pose='hold',emo='happy' if t<T('L5') else 'laugh',look=(.6,0),hold=lambda c,h:treat(c,h[0]+6,h[1]-22,.55)); sf(c,'mayor',1395,874,1.14,-1,t,1.,.94,True,S.st(t,[(0,'happy'),('E5','laugh')]),S.talk('shad',t),(.5,0),sit=True,pose='hold'); [c.drawPath(path(('M',1395+d*28,872),('L',1395+d*28-10,966),('L',1395+d*28-36,970)),K(INK,30,.95)) for d in(-1,1)]; treat(c,1318,770,.55); [c.drawCircle(1330+i*14,820+((t*60+i*17)%50),4,F(0xE8B060)) for i in range(4)]; c.restore()
    else:
        cam(c,S.tr(t,[(cl,(1180,540,1.)),(cl,(1180,620,1.25),7),('L7-.1',(1150,680,1.5),1),('late',(1290,720,1.75),.6),('L8-.1',(1290,700,1.7),.3),('E8+.4',(1200,560,1.02),2.4)]),ww=TW); sq(c,S,t,f=False); wv=T('L6')+rng(S,'L6','E6')*.72; hi=t>wv; back_=T('L7')+.6; l8=la+1.2
        L=(('rosa',560,0),('mina',870,0),('toby',1180,1),('ann',1500,0),('mayor',1820,0))
        for i,(n,x,q) in enumerate(L):
            d=l8 if q else back_; aw=t>d; sf(c,n,x,985+10,1.13 if n!='mayor' else 1.18,1,t,.62*ease((t-d)/.5),.55+.3*ease((t-d)/.5),aw,'laugh',0,(.2,0),pose='wave' if aw else ('wave' if hi and 0 else 'idle'),ln=.36,skew=1.1); char(c,n,x,985,1.13 if n!='mayor' else 1.18,1,t,pose='wave' if hi and (not q or t<la+.2 or t>l8+.3) else 'idle' if not (q and hi) else 'think',emo=('surprised' if q and T('L7')+1.2<t<l8+.2 else 'laugh' if t>back_ else 'happy'),look=(.5,.8) if hi else (.3,0),shadow=False)
        if t>l8: zig(c,1440,700,80,t,5) if t<l8+.7 else None
        puffat(c,S,t,360,460,.85,'laugh' if t>back_ else 'happy',look=(.5,.4),arms='up' if hi else 'idle'); c.restore()
    iris(c,t,S.dur)
def s11(c,S,t):
    T=S.T; cr=T('cred'); cam(c,(1700,540,1.)); sq(c,S,t,f=False); c.restore()
    for i,(n,x) in enumerate((('gus',-850),('rosa',-690),('mina',-500),('toby',-330),('bob',330),('ann',500),('lee',670),('gus',2000))): k=back(clamp((t-.3-i*.1)/.5)); X=W/2+x; po=('dance','up','wave'); f=1 if x<80 else -1; q=t-(.95 if n=='toby' else 0); sf(c,n,X,1015,1.13,f,q,0.,.5*clamp(k),t>T('L0'),'laugh',0,pose=po[(i+int(q/2.4))%3],bob=26*abs(sin(q*5+i*.8)),ln=.32); char(c,n,X,1015+(1-k)*500,1.13,f,t+i*0,pose=po[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0,shadow=False)
    j=26*abs(sin(t*5)); char(c,'mayor',W/2-110,1025,1.25,1,t,pose='dance',emo='laugh',bob=j,shadow=False); sf(c,'mayor',W/2+130,1030,1.25,-1,t,1.,.95,True,'laugh',.3*abs(sin(t*6)),pose='dance',bob=j); puff(c,190,470+sin(t*2)*30,.7,t,'laugh',.4,arms='up')
    if t<cr: title(c,t-.4,ENDT[0],250,190,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],150,88,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,245,50,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,245,50,0xFFFFFF,1,14)
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
