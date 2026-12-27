from scenes import *
import scenes as _s
RW=2600
DAY={'en':('MONDAY','TUESDAY','WEDNESDAY','THURSDAY'),'hi':('सोमवार','मंगलवार','बुधवार','गुरुवार'),'pa':('ਸੋਮਵਾਰ','ਮੰਗਲਵਾਰ','ਬੁੱਧਵਾਰ','ਵੀਰਵਾਰ')}[CL]
HIC={'en':'HIC!','hi':'हिक!','pa':'ਹਿੱਕ!'}[CL]
DC=(0x7FA3E8,0xFFD23F,0x7CC36A,0xF08A3C,0xF2668B,0x9A7BE8,0x5FC9C0)
# ------------------------------------------------ new things
def dayc(c,x,y,s,t,col=0xFFD23F,emo='happy',talk=0.,wings=1.,fl=1.,gl=.6,look=(.2,0),rot=0):
    """a Day: a small glowing creature with wings"""
    if gl: glow(c,x,y,190*s,mix(col,0xFFFFFF,.45),gl)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); ink=mix(col,0x5A2A1A,.62)
    if wings>0:
        for d in(-1,1):
            c.save(); c.translate(d*44,-6); c.scale(d*wings,1); c.rotate(-18+sin(t*9*fl)*26); shp(c,path(('M',0,0),('C',30,-74,112,-78,126,-34),('C',120,-14,108,-8,98,-10),('C',98,10,80,18,66,10),('C',56,26,20,26,0,14),close=True),mix(col,0xFFFFFF,.55),5,ink); c.restore()
    circ(c,0,0,60,col,6,ink); c.drawCircle(6,-10,46,F(mix(col,0xFFFFFF,.28))); c.drawPath(path(('M',-16,-60),('Q',-4,-92,14,-84)),K(ink,7)); circ(c,16,-84,9,mix(col,0xFFFFFF,.6),4,ink)
    for d in(-1,1): c.drawOval(skia.Rect.MakeLTRB(d*36-10,8,d*36+10,21),F(0xFF7FA0,.6))
    eyes(c,2,-8,21,12,16,emo,t,2,look,ic=0x4A2A1A,brow=ink,bw=6 if emo in('angry','sad') else 0); mouth(c,2,18,13,talk,emo,teeth=False); c.restore()
def crown(col=0xFFD23F,s=1.,hat=0):
    def f(c,C,t,talk,emo):
        r=C['hr']; c.save(); c.translate(0,-r*.72-hat); c.scale(s,s); c.rotate(-5); shp(c,poly([(-52,8),(-60,-46),(-32,-20),(-16,-60),(4,-22),(26,-60),(38,-20),(62,-46),(54,8)]),col,5); [circ(c,q,-4,6,PC4[i%4],2) for i,q in enumerate((-34,-10,14,38))]; c.restore()
    return f
PC4=(0xF2668B,0x5FB0D8,0x7CC36A,0x9A7BE8)
def butterfly(c,C,t):
    k=1+.05*sin(t*5)
    for d in(-1,1):
        c.save(); c.translate(8,4); c.scale(d*k,1); ell(c,31,-10,31,27,0xB98BF2,3,0x6A3A9A); ell(c,24,24,22,18,0xFF9BC8,3,0x6A3A9A); c.drawCircle(47,-22,5,F(0xFFE066)); c.drawCircle(30,28,5,F(0xFFE066)); c.restore()
def bfly(c,x,y,s,t,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for d in(-1,1): c.save(); c.scale(d*(.72+.28*sin(t*8)),1); ell(c,34,-18,34,30,0xB98BF2,4,0x6A3A9A); ell(c,26,24,24,20,0xFF9BC8,4,0x6A3A9A); c.drawCircle(42,-24,8,F(0xFFE066)); c.restore()
    c.drawLine(0,-34,0,36,K(0x6A3A9A,11)); [c.drawPath(path(('M',0,-34),('Q',d*6,-58,d*22,-62)),K(0x6A3A9A,4)) for d in(-1,1)]; c.restore()
def gap(c,C,t,talk,emo):
    if emo=='laugh' or talk>.3: c.drawRect(skia.Rect.MakeLTRB(8,29,17,42),F(0x7A1F33))
def dcap(c,C,t,talk,emo):
    r=C['hr']; shp(c,path(('M',-r-2,-r*.52),('C',-r,-r*1.62,r,-r*1.62,r+2,-r*.52),('Q',0,-r*.86,-r-2,-r*.52),close=True),0xB98A5A,5)
    for q in(-34,0,34): c.drawPath(path(('M',q*1.3,-r*.7),('Q',q*1.1,-r*1.1,q*.4,-r*1.3)),K(0x8A5F3A,4))
    shp(c,path(('M',r*.3,-r*.7),('Q',r*1.35,-r*.86,r*1.5,-r*.42),('Q',r*.9,-r*.6,r*.36,-r*.56),close=True),0x9A6E44,5); circ(c,0,-r*1.36,8,0x9A6E44,4)
def lens(c,h): c.save(); c.translate(h[0]+4,h[1]-6); c.rotate(28); c.drawLine(0,0,0,-34,K(OL,17)); c.drawLine(0,0,0,-34,K(0xB07A4E,9)); c.drawCircle(0,-66,34,F(0xDDF6FF,.5)); c.drawCircle(0,-66,34,K(OL,13)); c.drawCircle(0,-66,34,K(0xF2C230,6)); c.drawPath(path(('M',-18,-74),('Q',-12,-88,2,-88)),K(0xFFFFFF,5)); c.restore()
def book(c,h): c.save(); c.translate(h[0]+16,h[1]-18); c.rotate(-10); rr(c,-34,-30,68,58,5,0xE5484D,5); rr(c,-28,-26,58,48,3,0xFFFFFF,3); [c.drawLine(-20,-14+q*12,20,-14+q*12,K(0x5A6C9A,3)) for q in range(3)]; c.restore()
def tin(c,x,y,s,t,lid=0.,gl=0.,hum=0):
    c.save(); c.translate(x+sin(t*31)*2.4*hum,y); c.scale(s,s)
    if gl: glow(c,0,-50,(210+18*sin(t*4)),0xFFE27A,gl)
    if lid>.02: c.save(); c.translate(-76,-92); c.rotate(-105*lid); rr(c,-6,-22,164,26,9,0x2F63A8,5); c.restore(); ell(c,0,-88,74,14,0x20304F if gl<.1 else 0xFFF3B0,5)
    rr(c,-76,-90,152,90,14,0x4A86CF,6); c.drawRect(skia.Rect.MakeLTRB(-73,-58,73,-28),F(0xFFF6E0)); [c.drawCircle(-52+i*26,-43,8,F(PC4[i%4])) for i in range(5)]
    if lid<=.02:
        rr(c,-82,-108,164,28,10,0x2F63A8,5); circ(c,0,-112,9,0xF2C230,4)
        if gl: c.drawLine(-72,-79,72,-79,K(0xFFF3B0,5,round(.5+.5*abs(sin(t*3)),1)))
    c.restore()
def biscuit(c,x,y,s=1.,face=True,t=0): c.save(); c.translate(x,y); c.scale(s,s); circ(c,0,0,26,0xE0A85A,4); [c.drawCircle(a,b,4,F(0x7A4A2A)) for a,b in((-14,-10),(12,-14),(16,8),(-12,13))]; (eyes(c,0,-2,8,5,7,'happy',t,1,(0,0),bw=0),c.drawPath(path(('M',-6,8),('Q',0,14,6,8)),K(OL,3))) if face else None; c.restore()
def glit(c,x0,x1,y,t,n=26,a=1.):
    for i in range(n):
        x=lerp(x0,x1,i/(n-1))+sin(i*3.1)*14; q=y+18*sin(i*1.9); z=(5+9*h01(i,3))*(.6+.4*sin(t*5+i*1.7)); c.save(); c.translate(x,q); c.rotate(45*h01(i,5)); c.drawPath(poly([(0,-z*1.6),(z*.4,-z*.4),(z*1.6,0),(z*.4,z*.4),(0,z*1.6),(-z*.4,z*.4),(-z*1.6,0),(-z*.4,-z*.4)]),F((0xFFD23F,0xFFF3B0,0xFF9BC8,0x9BEAF7)[i%4],a)); c.restore()
def bench(c,x,y):
    for q in(-150,150): c.drawLine(x+q,y-84,x+q,y,K(OL,22)); c.drawLine(x+q,y-84,x+q,y,K(0x8A5A3A,12))
    for k in(0,1): rr(c,x-190,y-212+k*44,380,30,8,0xB07A4E,5)
    rr(c,x-200,y-104,400,30,8,0xC9905C,6)
def sitter(c,S,t,n,x,y,s=1.1,**k):
    """someone on a bench seat at height y"""
    C=CH[n]; f=k.get('face',1)
    char(c,n,x,y,s,f,t,sit=True,shadow=False,talk=S.talk(n,t),**{q:v for q,v in k.items() if q!='face'}); 
    for d in(-1,1): X=x+(d*C['wh']*.4+18*f)*s; c.drawLine(X,y+4,X+6*f,y+62*s,K(OL,32*s)); c.drawLine(X,y+4,X+6*f,y+62*s,K(C['leg_c'],22*s)); ell(c,X+16*f*s,y+70*s,25*s,12*s,C['shoe'],5)
def board(c,x,y,hole=True,t=0,thu=False):
    for q in(-300,300): c.drawLine(x+q,985,x+q,y-150,K(OL,26)); c.drawLine(x+q,985,x+q,y-150,K(0x8A5A3A,15))
    rr(c,x-340,y-150,680,250,14,0xB07A4E,7); rr(c,x-320,y-132,640,214,8,0x8FC9A8,4)
    for i,w in enumerate(DAY[1:4] if thu else DAY[:3]):
        X=x-208+i*208
        if i==1 and hole:
            c.drawPath(path(*[('M' if k==0 else 'L',X+cos(k*.4)*(82+14*h01(k,4)),y-26+sin(k*.4)*(78+16*h01(k,5))) for k in range(16)],close=True),F(0x3A2A3F)); [c.drawLine(X+q,y-112,X+q+8,y-92,K(0xFFFFFF,9)) for q in(-60,0,56)]; text(c,'?',X,y+18,120,0xFFD23F,10)
        else:
            rr(c,X-94,y-112,188,176,8,0xFFFFFF,5); c.drawRect(skia.Rect.MakeXYWH(X-91,y-109,182,46),F(DC[(i+(1 if thu else 0))%7])); im=ltext(w,52,0xFFFFFF,12); z=min(1.,160/im.width()); ltitle(c,w,X,y-84,52,0xFFFFFF,z,12); dayc(c,X,y+6,.52,t,DC[(i+(1 if thu else 0))%7],('angry','happy','happy','shy')[i+(1 if thu else 0)],gl=0,wings=.0)
        circ(c,X,y-118,7,0xE5484D,3)
def tort(c,x,y,s,t,talk=0.,emo='happy',step=0.,face=1,look=(.3,0)):
    """Madam Soon, the very slow keeper of days"""
    c.save(); c.translate(x,y); c.drawOval(skia.Rect.MakeLTRB(-150*s,-8,150*s,14),F(0x1A1030,.25)); c.scale(s*face,s); G=0x8FBF6A
    for i,q in enumerate((-84,70)): a=sin(step+i*pi)*14; limb(c,[(q,-60),(q+a,-12)],34,mix(G,0x203020,.12)); ell(c,q+a+6,-8,26,13,mix(G,0x203020,.12),5)
    limb(c,[(-140,-54),(-172,-40)],16,G)
    limbq(c,(96,-74),(168,-70),(172,-150),44,G,11)
    shp(c,path(('M',-152,-50),('C',-160,-250,120,-262,132,-50),('Q',0,-24,-152,-50),close=True),0xB07A4E,7)
    circ(c,-10,-136,56,0xFFF6E0,5); [c.drawLine(-10+cos(k*pi/6)*44,-136+sin(k*pi/6)*44,-10+cos(k*pi/6)*50,-136+sin(k*pi/6)*50,K(OL,4)) for k in range(12)]; c.drawLine(-10,-136,-10+cos(t*.6)*34,-136+sin(t*.6)*34,K(0xE5484D,5)); c.drawLine(-10,-136,-10+cos(t*.05-1)*24,-136+sin(t*.05-1)*24,K(OL,6)); circ(c,-10,-136,5,OL,0)
    for a,b in((-104,-90),(-92,-170),(82,-158),(98,-96)): circ(c,a,b,17,0xC9905C,4)
    shp(c,path(('M',-150,-52),('Q',-10,-22,132,-50),('L',126,-30),('Q',-10,-2,-144,-32),close=True),0xE9C46A,5)
    c.save(); c.translate(178,-190+sin(t*1.3)*4); c.rotate(sin(t*1.1)*3+talk*4); ell(c,0,0,60,54,G,6); [c.drawOval(skia.Rect.MakeLTRB(8+d*34-10,14,8+d*34+10,26),F(0xFF7FA0,.5)) for d in(-1,1)]; eyes(c,8,-6,23,13,17,emo,t,6,look,brow=0xF4F1EA,bw=7); [c.drawCircle(8+d*23,-6,22,K(0x9A7BE8,5)) for d in(-1,1)]; mouth(c,10,28,14,talk,emo,teeth=False)
    for a,b,r in((-30,-46,20),(-8,-58,22),(18,-54,19)): circ(c,a,b,r,0xF4F1EA,4)
    shp(c,path(('M',-44,44),('Q',0,72,46,42),('L',34,66),('Q',0,86,-36,66),close=True),0xE8607A,5); c.restore(); c.restore()
def gear(c,x,y,r,n,a,col):
    c.save(); c.translate(x,y); c.rotate(a); p=skia.Path()
    for i in range(n*4):
        q=i/(n*4)*2*pi; R=r*(1.14 if i%4 in(1,2) else .96); (p.moveTo if i==0 else p.lineTo)(cos(q)*R,sin(q)*R)
    p.close(); shp(c,p,col,6); circ(c,0,0,r*.62,mix(col,0x201030,.25),5); [c.drawLine(0,0,cos(k*pi/2.5)*r*.7,sin(k*pi/2.5)*r*.7,K(col,r*.16)) for k in range(5)]; circ(c,0,0,r*.18,0xF2C230,5); c.restore()
CX,CY,CR=1300,330,250
def room(c):
    c.drawRect(skia.Rect.MakeLTRB(0,-400,RW,800),grad(-100,800,(0x3A3560,0x6A4A6A)))
    for i in range(int(RW/110)): c.drawLine(i*110,-400,i*110,800,K(0x2E2748,4))
    c.drawRect(skia.Rect.MakeLTRB(0,800,RW,2600),F(0x8A5F4A)); c.drawLine(0,800,RW,800,K(0x241A3A,7)); [c.drawLine(0,800+i*i*9,RW,800+i*i*9,K(0x6E4838,4)) for i in range(1,8)]
    ell(c,1300,940,520,70,0xB8475F,6); ell(c,1300,940,440,54,0xD9688A,0)
    for x in(130,1760):
        rr(c,x,170,640,630,12,0x5A3A34,8,0x241A3A)
        for k in range(3): c.drawRect(skia.Rect.MakeXYWH(x+16,190+k*204,608,180),F(0x3A2430)); rr(c,x-6,366+k*204,652,24,6,0x9A6A48,5)
    clr=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear); c.drawCircle(CX,CY,CR,clr); c.drawCircle(CX,CY,CR,F(0xFFF6D8,.22)); c.drawCircle(CX,CY,CR+10,K(OL,34)); c.drawCircle(CX,CY,CR+10,K(0xC9973A,21))
    for k in range(12): a=k*pi/6; c.drawLine(CX+cos(a)*200,CY+sin(a)*200,CX+cos(a)*232,CY+sin(a)*232,K(OL,17 if k%3==0 else 9))
def party(c):
    garden(c,True)
def tint(f,w,col):
    def g(c): f(c); mulA(c,w,max(H,1080),col)
    return surf(w,max(H,1080),g,True)
_im=_s.IM
@lc(None)
def IM2(k):
    if k=='gnight': return gardenimg(True,0x6A74B8)
    if k=='gparty': return gardenimg(True,0xFFF0C0)
    if k=='room': return surf(RW,max(H,1080),room,True)
    return _im(k)
_s.IM=IM2; IM=IM2
SL=[(x,y) for x in(130,1760) for y in(366,570,774)]
def shelves(c,t,tue=0.,mon='closed',talk=0.):
    n=0
    for sx,sy in SL:
        for i in range(4):
            x,y=sx+100+i*148,sy-60; col=DC[n%7]
            if (sx,i,sy)==(1760,1,366):
                if tue>=1: dayc(c,x,y,.78,t,0xFFD23F,'closed',gl=.6,wings=.35,fl=.2)
                else: c.drawCircle(x,y,56,skia.Paint(AntiAlias=True,Color=0x88FFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=4,PathEffect=skia.DashPathEffect.Make([12,12],0)))
            elif (sx,i,sy)==(1760,0,366): dayc(c,x,y,.78,t,0x7FA3E8,mon,gl=.4,wings=.35,fl=.2 if mon!='angry' else 2,look=(-.5,.2))
            else: dayc(c,x,y+4*sin(t*1.2+n),.66,t+n,mix(col,0xFFFFFF,.15),'closed' if n%3 else 'happy',gl=.32,wings=.3,fl=.2)
            n+=1
def hsun(c,x,y,t,s=1.,face=True,amp=70,say=False):
    """a sun with hiccups: it sinks, and jumps back up"""
    p=(t%2.5)/2.5; y2=y+amp*(ease(p/.78) if p<.78 else 1-back((p-.78)/.22)); glow(c,x,y2,330*s,0xFFF0B0,.7); circ(c,x,y2,80*s,0xFFE27A,5,0xE09A3A)
    if face: c.save(); c.translate(x,y2); c.scale(s,s); eyes(c,0,-8,26,14,18,'surprised' if p>.76 or p<.1 else 'sleepy',t,3,(0,0),bw=0); mouth(c,0,26,13,.6 if p>.76 else .1,'surprised' if p>.76 else 'sad'); c.restore()
    if say and (p>.8 or p<.16): ltitle(c,HIC,x+190*s,y2-90*s,int(84*s),0xFFE066,1,20,8)
def rays(c,x,y,t,a,n=14,r=1700,col=0xFFF3B0):
    c.save(); c.translate(x,y); c.rotate(t*14)
    for i in range(n): c.rotate(360/n); c.drawPath(poly([(0,0),(-r*.09,-r),(r*.09,-r)]),F(col,round(a,2)))
    c.restore()
def puffat(c,S,t,x,y,s=.75,emo='happy',**k): puff(c,x,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('puff',t),**k)
def heads(*a,mina=True):
    XH.clear(); XB.clear(); XH['toby']=gap; XB['mayor']=butterfly
    if mina: XH['mina']=dcap
    if 'ann' in a: XH['ann']=crown(0xF2B6D0,.95)
def tday(c,S,t,sk='day',im='tday'):
    sky(c,sk); wld(c,.12); sun(c,1380,150); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,30); wld(c); c.drawImage(IM(im),0,0,LIN)
def gday(c,S,t,im='glush',sk='day',su=True):
    sky(c,sk)
    if su: wld(c,.12); sun(c,1500,160); c.restore()
    lay(c,'cw',.25,-40,dx=-t*12,a=.9 if sk=='day' else .7); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM(im),0,0,LIN)
def moon(c): wld(c,.1); glow(c,1500,190,260,0xFFF3C4,.45); c.drawCircle(1500,190,72,F(0xFFF3C4)); c.restore()
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; ne,ti=T('net'),T('title')
    if t<ti:
        cam(c,S.tr(t,[(0,(1250,440,1.)),(0,(1380,470,1.15),7),('L1',(1500,480,1.5),4),('L2-.2',(1720,560,1.15),1.2),('net',(1700,560,1.3),1.),('L3-.2',(1760,640,1.5),1.2)]),6*(0<t-ne-1.<.5),t,ww=GW); sky(c,'night'); moon(c); lay(c,'cn',.2,-200,dx=-t*8,a=.7); lay(c,'hnight',.45,20); wld(c); c.drawImage(IM('gnight'),0,0,LIN); ct=ne+1.05
        a=t*.8; dx=S.tr(t,[(0,760),(0,1500,7),('net-1',1660,3.5)]); x,y=dx+sin(a)*70,400+cos(a*1.7)*50; k=ease((t-ct)/.8)
        # the net, and whoever holds it, behind the fence
        nx=S.tr(t,[(0,2050),('L2+.5',1960,1.4),('net+.5',1760,.5)]); ny=S.tr(t,[(0,1100),('L2+.3',640,1.4),('net+.5',330,.4),('net+1.2',540,.5)]); sw=S.tr(t,[(0,20),('net+.5',-20,.4),('net+1.0',-62,.35)])
        if t>=ct: x,y=nx-70,ny+20+sin(t*17)*7
        for i in range(9): u=t-i*.12; xx=S.tr(u,[(0,760),(0,1500,7),('net-1',1660,3.5)])+sin(u*.8)*70; c.drawCircle(xx-26*i*.6,400+cos(u*1.36)*50+i*3,9-i*.8,F(0xFFF3B0,round(.7-i*.07,2))) if t<ct else None
        c.save(); c.translate(nx+60,ny+40); c.rotate(sw); c.drawLine(0,0,0,520,K(OL,20)); c.drawLine(0,0,0,520,K(0x8A6A4A,11)); c.restore()
        if t<ct: dayc(c,x,y,.85,t,0xFFD23F,S.st(t,[(0,'happy'),('L1',"sleepy"),('net+.4','surprised')]),wings=1,look=(.4,.1))
        c.save(); c.translate(nx-40,ny+20); p=path(('M',-92,-6),('Q',-70,150,6,176),('Q',80,150,92,-6),close=True)
        if t>=ct: dayc(c,-4,58+sin(t*15)*4,.8,t,0xFFD23F,'surprised',wings=.5,fl=2)
        c.drawPath(p,F(0xE8EEFF,.22)); [c.drawLine(-84+q*28,0,-52+q*20,150,K(0xE8EEFF,3,.8)) for q in range(7)]; [c.drawPath(path(('M',-86+q*8,26+q*38),('Q',0,56+q*38,86-q*8,26+q*38)),K(0xE8EEFF,3,.8)) for q in range(4)]; ell(c,0,0,96,22,0xE8EEFF,0) if 0 else c.drawOval(skia.Rect.MakeLTRB(-96,-20,96,20),K(OL,14)); c.drawOval(skia.Rect.MakeLTRB(-96,-20,96,20),K(0xC9973A,7)); c.restore()
        # two eyes in the dark
        if t>T('L2')+1: c.save(); c.translate(nx+120,742); eyes(c,0,0,26,15,20,'happy' if t<ct else 'laugh',t,2,(-.6,-.5),bw=0); c.restore()
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,796,2400,1100)); c.drawImage(IM('gnight'),0,0,LIN); c.restore(); fence(c,748,2380,806,0x68709E)
        if t>T('L3')-.2: ltitle(c,'?',nx+130,470,150,0xFFD23F,back((t-T('L3')+.2)/.5),24,sin(t*3)*8)
        c.restore()
    else:
        q=t-ti; heads(); cam(c,(960,540,1.)); sky(c,'night'); lay(c,'cn',.3,-60,dx=q*18,a=.8); lay(c,'hnight',.4,150); wld(c); rays(c,960,560,q,.07); c.restore(); by=H*.72 if VERT else 880
        for i in range(24): z=(sin(q*3+i*2)+1)*5+2; c.drawCircle(h01(i,8)*W,h01(i,9)*H*.8,z*.6,F(0xFFE9A0,.8))
        char(c,'mina',W/2-330,by+110+max(0,1-q/.6)*500,1.7,1,t,pose='hold',emo='happy' if q<4 else 'surprised',hold=lens,look=(.7,-.2)); char(c,'toby',W/2+330,by+120+max(0,1-(q-.2)/.6)*500,1.7,-1,t,pose='shrug',emo='surprised'); dayc(c,W/2+sin(q*1.4)*150,by-70+cos(q*2.4)*40,.95,t,0xFFD23F,'laugh')
        title(c,q-.5,TITLE[0],215,190,0xFFD23F,.09,34); title(c,q-1.,TITLE[1],390,130 if CL=='en' else 140,0xFFFFFF,.04,28); XH.clear(); XB.clear()
    iris(c,t,S.dur)
def s02(c,S,t):
    T=S.T; bo,cl,st=T('board'),T('clip'),T('stare'); heads('ann',mina=t>T('L10')+3); bx=2430
    cam(c,S.tr(t,[(0,(1900,520,1.)),(0,(2050,560,1.15),4),('L1-.1',(2690,680,1.7),0),('board',(2430,560,1.25),.6),('L2',(2430,600,1.4),5),('L3-.1',(2240,640,1.7),0),('L4-.1',(2400,640,1.4),0),('L5-.1',(2240,600,2.0),.4),('clip',(2690,670,1.7),0),('L6+1.2',(2690,650,2.2),.6),('L7-.1',(2010,620,1.6),0),('stare',(2010,560,2.4),.5),('stare+1.4',(2430,600,1.1),0),('L8-.1',(2800,540,1.7),0),('L9-.1',(2010,560,2.3),0),('L10-.1',(2520,680,1.7),0),('L10+3',(2520,660,1.9),.6)]),ww=TW); tday(c,S,t); fountain(c,1500,870,water=1.,t=t); board(c,bx,600,True,t)
    lk=[(0,(.35,0)),('stare-.2',(-.8,-.1)),('L8+1',(.3,0))]; stare=st-.2<t<T('L8')+1
    A(c,S,t,'mayor',2010,985,1.18,face=1,pose=[(0,'open'),('L1','hips'),('L7','shrug'),('E7','think'),('L9','hips')],emo=[(0,'happy'),('L1','surprised'),('L2','happy'),('L7','angry'),('stare','surprised'),('L9','laugh'),('L10','happy')])
    A(c,S,t,'ann',2230,985,1.14,face=1 if not stare else -1,pose=[(0,'idle'),('L3','shrug'),('E3','idle'),('L5','face'),('E5+.4','idle')],emo=[(0,'happy'),('L4+1.5','surprised'),('stare','surprised'),('L8+1','happy')],look=(.4,0))
    A(c,S,t,'mina',2470,990,1.14,face=[(0,-1),('stare',-1),('L10',1)],pose=[(0,'idle'),('L2','pointup'),('E2','idle'),('L4','point'),('E4','hips'),('stare','face'),('L8','idle'),('L10','open'),('L10+3','hold')],emo=[(0,'surprised'),('L4','happy'),('stare','surprised'),('L8+1','happy'),('L10','surprised'),('L10+3','happy')],hold=lens if t>T('L10')+3 else None)
    A(c,S,t,'toby',2690,992,1.14,face=[(0,-1),('clip',1),('stare',-1)],pose=[(0,'idle'),('L1','shrug'),('E1','idle'),('L6','open'),('L7','tum'),('stare','face'),('L10','up')],emo=[(0,'happy'),('L1','surprised'),('L6-.2','surprised'),('L7','sad'),('stare','surprised'),('L10','happy')])
    puffat(c,S,t,2850,560,.75,[(0,'happy'),('L1','surprised'),('L6','surprised'),('L8','shy'),('L9','laugh')],face=-1,look=(.6,.3),arms='hug' if T('L8')<t<T('L9') else 'idle')
    for i,(n,x) in enumerate((('rosa',1760),('lee',3060))): A(c,S,t,n,x,980,1.1,face=1 if i==0 else -1,emo='surprised' if stare else 'happy',pose='face' if stare else 'idle')
    if t>st and t<T('L8'): [c.drawPath(path(('M',2100,520+i*34),('L',2150,512+i*30)),K(0xFFFFFF,7,.8)) for i in range(3)]
    c.restore(); XH.clear(); XB.clear(); iris(c,t,S.dur)
def table(c,x,y,w=260,cloth=0xFFFFFF):
    for q in(-w/2+20,w/2-20): c.drawLine(x+q,y,x+q,y-110,K(OL,18)); c.drawLine(x+q,y,x+q,y-110,K(0x8A5A3A,10))
    shp(c,path(('M',x-w/2,y-128),('L',x+w/2,y-128),('L',x+w/2+10,y-74),*[('Q',x+w/2-(k+.5)*w/6,y-54,x+w/2+10-(k+1)*(w+20)/6,y-74) for k in range(6)],close=True),cloth,5)
def jam(c,x,y): rr(c,x-24,y-56,48,56,10,0xD93A4A,5); rr(c,x-26,y-70,52,18,5,0xF2C230,4); rr(c,x-15,y-42,30,24,3,0xFFFFFF,2)
def s03(c,S,t):
    T=S.T; hi,go=T('hide'),T('go'); heads(); hid=t>hi+.7
    cam(c,S.tr(t,[(0,(1000,480,1.)),(0,(1050,580,1.2),4),('L1-.1',(1290,660,1.6),.5),('L2-.1',(860,640,1.5),.4),('hide',(900,680,1.8),.5),('L3-.1',(1200,580,1.4),.4),('L4-.1',(840,640,1.7),0),('L5-.1',(1400,660,1.7),0),('L6-.1',(840,640,1.8),0),('L7-.1',(1240,680,1.7),0),('L8-.1',(840,620,1.7),0),('L9-.1',(1240,700,1.9),0),('L10-.1',(1350,640,1.4),.5),('go',(1650,600,1.1),1.4)]),ww=GW); gday(c,S,t); sunflower(c,1960,926,1.,t)
    glit(c,1080,2380,992,t,44); table(c,985,985,300,0xFFF6E0); jam(c,900,857); jam(c,1090,857); 
    k=ease((t-hi-.1)/.7); 
    if not hid: tin(c,lerp(995,700,k),lerp(857,900,k)-sin(k*pi)*110,.8,t,gl=.35,hum=1)
    else: tin(c,692,915,.8,t,gl=.55,hum=1)
    A(c,S,t,'gus',780,945,1.15,face=1,pose=[(0,'idle'),('L2','shrug'),('L2+3.5','open'),('hide','hips'),('L6','hips'),('L8','up'),('L8+1.5','point'),('E8','hips')],emo=[(0,'happy'),('L1+1.5','surprised'),('L2+3.5','happy'),('hide','scared'),('L4','happy'),('L5+1','scared'),('L6','happy'),('L7+1','scared'),('L9','happy')],look=[(0,(.4,0)),('hide',(.8,0)),('L4',(-.7,-.2)),('L5',(.6,0)),('L6',(-.7,-.3)),('L7',(.6,0))])
    A(c,S,t,'mina',[(0,1700),(0,1230,3.2),('go',2300,2.6)],985,1.14,face=[(0,-1),('L10',1)],pose=[(0,'idle'),('L1','hold'),('L7','hold'),('L9','hold'),('L10','point')],emo=[(0,'happy'),('L2+1','surprised'),('L4','happy'),('L10','surprised'),('go','happy')],hold=(book if T('L9')-.2<t<T('L10') else lens) if t<T('L10') and t>3.2 else None)
    A(c,S,t,'toby',[(0,1950),(0,1410,3.6),('go+.3',2400,2.8)],992,1.14,face=-1,pose=[(0,'idle'),('L5','point'),('E5','idle')],emo=[(0,'happy'),('L3','surprised'),('L10','happy')])
    puffat(c,S,t,S.tr(t,[(0,1700),(0,1130,3.5),('go+.2',2500,3)]),540,.72,[(0,'happy'),('hide+.8','surprised'),('L10','happy')],face=-1 if t<go else 1,look=(.6,.5))
    if hid and t<go:
        for i in range(4): u=(t*.5+i/4)%1; notes(c,700,830,t,2) if i==0 else None
    c.restore(); XH.clear(); XB.clear(); iris(c,t,S.dur)
def guitar(c,h): c.save(); c.translate(h[0]-44,h[1]+4); c.rotate(-24); c.drawLine(0,0,130,0,K(OL,20)); c.drawLine(0,0,130,0,K(0x8A5A3A,11)); ell(c,-22,0,48,38,0xF0A04A,6); circ(c,-10,0,13,0x5A3424,0); c.drawLine(-46,0,126,0,K(0xFFFFFF,2)); c.restore()
def candles(c,h):
    for i in range(7): x=h[0]-24+i*13; rr(c,x,h[1]-52-6*(i%3),9,46,2,PC4[i%4],2)
def mirror(c,h): c.drawLine(h[0],h[1],h[0],h[1]-30,K(OL,19)); c.drawLine(h[0],h[1],h[0],h[1]-30,K(0xF2668B,11)); ell(c,h[0],h[1]-84,44,56,0xF2668B,6); ell(c,h[0],h[1]-84,33,45,0xCFEFFB,3); bfly(c,h[0],h[1]-84,.5,0)
def s04(c,S,t):
    T=S.T; ro,le,bb,dk,qk,ma,th,do=map(T,('rosa','lee','bob','ducks','quack','mayor','think','door')); heads('ann')
    P=[(0,470),('rosa',470),('lee',1000),('bob',2240),('ducks',1560),('mayor',2760),('think',3240),('door',1840)]; X=S.st(t,P); m0=[T(a) if isinstance(a,str) else 0 for a,_ in P]; q=t-max(a for a in m0 if a<=t)
    v=S.tr(t,[(0,(1000,540,1.)),(0,(700,600,1.2),4),('L1-.1',(400,660,1.6),.5),('rosa',(460,640,1.45),0),('lee',(900,640,1.45),0),('bob',(2140,640,1.45),0),('L4+2',(2220,760,1.8),1),('L5-.1',(2020,560,1.6),.4),('L6-.1',(2220,640,1.6),.4),('ducks',(1480,700,1.45),0),('quack',(1600,800,1.9),.5),('L8-.1',(1400,600,1.5),.4),('mayor',(2670,620,1.45),0),('L10-.1',(2530,560,1.6),.4),('E10+.3',(2760,560,2.),.5),('think',(3000,660,1.5),0),('L12-.1',(2920,680,1.8),.4),('door',(1640,440,1.1),0),('door+3',(1800,700,1.7),3)])
    cam(c,v,ww=TW); tday(c,S,t); fountain(c,1480,850,water=1.,t=t); glit(c,60,3340,1012,t,110)
    # the tiny door
    if t>=do: 
        o=ease((t-T('END')+2.6)/1.); rr(c,1862,700,72,104,34,0x3A2A3F,6); glow(c,1898,760,110,0xFFE27A,.6*o) if o>0 else None; c.save(); c.translate(1862,0); c.scale(1-.75*o,1); rr(c,0,700,72,104,34,0x4E9A86,6); circ(c,56,756,5,0xF2C230,2); c.restore()
    if t>=do: A(c,S,t,'mina',[('door',1300),('door',1690,2.6)],985,1.14,face=1,pose=[(0,'hold'),('door+4','point')],emo='surprised',hold=lens if t<do+4 else None); A(c,S,t,'toby',[('door',1130),('door',1540,2.8)],992,1.14,face=1,pose='shrug',emo='surprised'); puffat(c,S,t,1560,560,.7,'surprised')
    else:
        em=[(0,'happy'),('rosa+.5','surprised'),('ducks','happy'),('mayor','surprised'),('think','sad'),('L12','happy')]
        A(c,S,t,'mina',X-200,985,1.14,face=1,pose=[(0,'hold'),('think','think'),('L12','hold')],emo=em,hold=book if t<th or t>T('L12') else None); A(c,S,t,'toby',X-350,992,1.14,face=1,pose=[(0,'idle'),('L4+2','face'),('mayor+1','face'),('think','idle'),('L12','up')],emo=[(0,'happy'),('rosa+.5','surprised'),('ducks','happy'),('L9+2','laugh'),('think','happy'),('L12','angry')])
        puffat(c,S,t,X-290,560,.72,[(0,'happy'),('L4','surprised'),('L5','happy'),('L9+2','surprised'),('L10','shy'),('think','happy')],look=(.6,.4))
        A(c,S,t,'rosa',460,985,1.12,face=-1,pose=[(0,'idle'),('L2','hold'),('E2+.3','idle')],emo=[(0,'happy'),('L2','surprised')],hold=candles if t<le else None); A(c,S,t,'lee',1000,985,1.12,face=-1,pose=[(0,'hold')],emo=[(0,'happy'),('L3','surprised')],hold=guitar)
        A(c,S,t,'bob',2240,985,1.14,face=-1,pose=[(0,'idle'),('L4','shrug'),('E4','idle'),('L6','tum')],emo=[(0,'happy'),('L4','surprised'),('L6','laugh')]); 
        c.save(); c.translate(2210,975); c.scale(.42,.42); shp(c,path(('M',-60,0),('L',-40,-70),('L',50,-60),('L',62,0),close=True),0xF7D9A8,7); c.drawPath(path(('M',-42,-66),('Q',-20,-36,0,-62),('Q',24,-34,50,-58)),K(0xF2668B,18)); circ(c,4,-78,14,0xE5484D,6); c.restore()
        ph=lambda c,x,y: shp(c,poly([(x-14,y),(x+14,y),(x,y-34)]),0xF2668B,4)
        for i in range(3): x=1570+i*110; duck(c,x,995,1.25,t+i,-1,talk=abs(sin(t*9+i))*(qk<t<T('L8'))); ph(c,x-27,995-124)
        if qk<t<qk+2.4: [ltitle(c,{'en':'QUACK!','hi':'क्वैक!','pa':'ਕੁਐਕ!'}[CL],1550+i*150,810-i%2*60,50,0xFFFFFF,back((t-qk-i*.4)/.3),14,-6+i*6) for i in range(3) if t>qk+i*.4]
        A(c,S,t,'mayor',2760,985,1.18,face=-1,pose=[(0,'hips'),('L9','hold'),('L11','hips')],emo=[(0,'angry'),('E9','surprised'),('E10','happy')],hold=mirror if t<th else None)
    c.restore(); XH.clear(); XB.clear(); iris(c,t,S.dur)
def rbase(c,S,t,su='sunset',tue=0.,mon='closed',sunon=True,say=False):
    sky(c,su); wld(c); 
    if sunon: hsun(c,CX,CY+58,t,.95,True,95,say)
    [fluffy(c,CX-200+((i*170+t*14)%520),CY-110-i*28,.6,0xFFFFFF,.7 if 0 else 1,i) for i in range(3)] if su!='night' else [c.drawCircle(CX-220+h01(i,3)*440,CY-200+h01(i,4)*400,3,F(0xFFFFFF)) for i in range(26)]
    c.drawImage(IM('room'),0,0,LIN); a=t*.1; c.drawLine(CX,CY,CX+cos(a*.1-2.3)*130,CY+sin(a*.1-2.3)*130,K(OL,15)); c.drawLine(CX,CY,CX+cos(t*.01-1.1)*190,CY+sin(t*.01-1.1)*190,K(OL,10)); circ(c,CX,CY,17,0xF2C230,5)
    for x,y,r,n,d,cc in((930,150,96,12,1,0xC9973A),(1000,310,62,8,-1.5,0xB0603A),(1650,140,82,10,-1,0xC9973A),(1690,300,56,8,1.5,0x5FA0A8)): gear(c,x,y,r,n,t*22*d,cc)
    shelves(c,t,tue,mon)
def s05(c,S,t):
    T=S.T; sl,he,gr,em_,su,li=map(T,('slow','here','grump','empty','sun','lick')); heads(); hx=1620
    cam(c,S.tr(t,[(0,(1300,545,1.)),(0,(1300,560,1.08),6),('L1-.1',(1960,680,1.6),.8),('slow',(1840,740,1.7),1),('slow+4',(1600,620,1.15),1.5),('L2-.1',(1130,680,1.8),0),('L3-.1',(1060,560,1.7),0),('here',(1560,680,1.6),0),('L5-.1',(1300,525,1.06),1),('L5+4',(1950,420,1.3),2),('L6-.1',(1890,400,1.75),.5),('L7-.1',(1700,640,1.5),.5),('grump',(1890,330,2.3),.3),('empty',(2010,340,2.2),.6),('L8+2.5',(1600,660,1.5),.8),('L9-.1',(1600,660,1.6),0),('sun-1.2',(1300,368,1.5),1),('L10-.1',(1120,680,1.8),0),('L11-.1',(1200,680,1.7),.4),('L12-.1',(1580,660,1.6),0),('lick',(1300,600,1.7),.5),('L13-.1',(1130,570,1.9),.3),('L14-.1',(1260,690,1.9),.4)]),ww=RW); rbase(c,S,t,'sunset',0,'angry' if gr-1<t<em_+1 else 'closed',say=su-.6<t<T('L10')+1)
    st=S.tr(t,[(0,2080),('L1',1900,1),('slow',1790,T('here')-sl)],lin=True) if t<he else hx; 
    if t<he: st=lerp(2060,1800,clamp((t-T('L1'))/(he-T('L1'))))
    tort(c,st+20,985,1.02,t,S.talk('tort',t),S.st(t,[(0,'happy'),('L8','sad'),('L9+4','surprised'),('L12','sad')]),step=t*1.1 if t<he else 0,face=-1,look=(.5,.1))
    if gr<t<em_: [c.drawPath(path(('M',1860+cos(a)*70,306+sin(a)*70),('L',1860+cos(a)*96,306+sin(a)*96)),K(0xE5484D,8)) for a in(-2.6,-2.,-1.2,-.6)]
    A(c,S,t,'mina',[(0,760),(.5,1250,4)],985,1.14,face=1,pose=[(0,'idle'),('L6','pointup'),('L7','face'),('L8','shy'),('sun','pointup'),('L11','hips'),('lick','reach'),('L14','hold'),('L14+1.6','face')],emo=[(0,'surprised'),('here','happy'),('L8','surprised'),('L11','angry'),('L12','surprised'),('L14','surprised'),('L14+1.6','sad')],look=(.5,-.3))
    A(c,S,t,'toby',[(0,600),(.5,1080,4)],992,1.14,face=1,pose=[(0,'idle'),('L2','open'),('here','idle'),('sun','face'),('L10','point'),('L11','idle')],emo=[(0,'surprised'),('L4','happy'),('L8','surprised'),('L10','laugh'),('L11','surprised'),('L14','sad')],look=(.5,-.3))
    jx=S.tr(t,[('L12+1',1300),('lick',1200,.8)]); 
    if t>T('L12')+.8 and t<T('L14')+1: c.save(); c.translate(1330,588); c.scale(.8,.8); [circ(c,a,b,q,0xF2557A,9,0xC9365C) for a,b,q in((-34,2,26),(34,-4,28),(0,-14,34),(4,16,28))]; [c.drawCircle(a,b,q,F(0xF2557A)) for a,b,q in((-34,2,26),(34,-4,28),(0,-14,34),(4,16,28))]; [c.drawOval(skia.Rect.MakeXYWH(a,b,6,10),F(0xFFE066)) for a,b in((-40,2),(-14,-26),(10,8),(32,-10),(-12,14),(14,-22),(44,6))]; [shp(c,path(('M',0,-44),('Q',d*14,-66,d*34,-58),('Q',d*20,-42,0,-44),close=True),0x5FB55A,4) for d in(-1,1)]; c.drawOval(skia.Rect.MakeLTRB(-34,-30,-8,-16),F(0xFFFFFF,.7)); c.restore()
    puffat(c,S,t,S.tr(t,[(0,500),(.5,1010,4),('lick',1215,.8),('L14',1100,1)]),S.tr(t,[(0,560),('lick',585,.8),('L14',560,1)]),.74,[(0,'surprised'),('L3','shy'),('here','happy'),('L8','surprised'),('lick','happy'),('lick+.8','closed'),('L13','surprised'),('L14+2','sad')],look=(.6,.1))
    c.restore(); XH.clear(); XB.clear(); iris(c,t,S.dur)
def ebase(c,S,t,im='geve',sk='sunset',hs=True):
    sky(c,sk)
    if hs: wld(c,.3); hsun(c,1500,400,t,1.,True,150); c.restore()
    lay(c,'cw',.25,-60,dx=-t*8,a=.6); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM(im),0,0,LIN)
def s06(c,S,t):
    T=S.T; op=T('open'); heads(mina=t<4); l=clamp((t-op-1.2)/1.4)
    cam(c,S.tr(t,[(0,(1500,480,1.)),(0,(1300,560,1.1),6),('L1-.1',(1290,660,1.6),.6),('L2-.1',(960,660,1.8),.6),('L3-.1',(960,680,2.0),2),('L4-.1',(1020,650,1.6),.8),('L5-.1',(960,660,1.8),.8),('L6-.1',(1300,600,1.6),0),('L7-.1',(960,660,1.8),0),('L7+5',(1100,650,1.5),3),('L8-.1',(1180,660,1.8),.5),('L9-.1',(960,680,1.9),.5),('L10-.1',(1100,660,1.6),.6),('open',(1030,680,1.9),1.2)]),ww=GW); ebase(c,S,t); sunflower(c,1960,926,1.,t); c.saveLayer(None,DUSK); bench(c,1010,985)
    sit=t>T('L4')-.5
    sitter(c,S,t,'gus',930,890,1.12,pose=S.st(t,[(0,'hug'),('L4','hold'),('L5','pointup'),('L6','hug'),('L7','open'),('E7','hug'),('L9','hug')]),emo=S.st(t,[(0,'scared'),('L2','shy'),('L3-.6','sad'),('L4+2','happy'),('L5+4','sad'),('L7+3','happy'),('L7+7','sad'),('L10','sad'),('E10','happy')]),look=(.6,.1) if t<T('L3')-1 or t>T('L4') else (.1,.8))
    tin(c,1046,868,.74,t,lid=l,gl=.45+.5*l,hum=1)
    if t<T('L4')-.5: A(c,S,t,'mina',[(0,2100),(.4,1330,T('L1')-1.2)],985,1.14,face=-1,pose=[(0,'shy'),('L1','open'),('E1','shy')],emo='sad',look=(.4,.3))
    else: k=ease((t-T('L4')+.5)/.6); char(c,'mina',lerp(1330,1150,k),lerp(985,895,k)-60*sin(k*pi),1.12,-1,t,sit=k>.8,shadow=False,pose=S.st(t,[(0,'shy'),('L8','open'),('E8','shy'),('L10','reach')]),emo=S.st(t,[(0,'sad'),('L4','happy'),('L5+4','sad'),('L8','sad'),('L10','happy')]),talk=S.talk('mina',t),look=(.5,-.2)); [(c.drawLine(X,900,X-5,955,K(OL,30)),c.drawLine(X,900,X-5,955,K(0xE5484D,20)),ell(c,X-14,962,25,12,0xE5484D,5)) for X in(1128,1164)] if k>.8 else None
    A(c,S,t,'toby',[(0,2260),(.8,1480,T('L1')-1.2)],992,1.14,face=-1,pose=[(0,'shy'),('L7+2','idle'),('open','face')],emo=[(0,'sad'),('L4+2','happy'),('L5+4','sad'),('L10','happy'),('open+1.5','surprised')]); puffat(c,S,t,S.tr(t,[(0,2300),(.6,1190,T('L1')-1)]),500,.74,[(0,'sad'),('L4+2','happy'),('L5+4','sad'),('open','happy')],face=-1,look=(.6,.4))
    if l>0: rays(c,1046,800,t,.16*l,12); dark(c,0)
    c.restore(); c.restore(); flash(c,.9*ease((t-T('END')+1.2)/1.),0xFFF3B0); XH.clear(); XB.clear(); iris(c,t,S.dur,o=False)
def cake70(c,x,y,s,t,lit=1,bite=0):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,190,22,0xFFFFFF,5)
    for w,h,b,cc in((160,86,0,0xF7D9A8),(118,72,-86,0xFFC9DC),(74,58,-158,0xF7D9A8)):
        rr(c,-w,b-h,2*w,h,14,cc,6); n=int(w/20); c.drawPath(path(('M',-w+4,b-h+8),*[('Q',-w+(k+.5)*2*w/n,b-h+44,-w+(k+1)*2*w/n,b-h+8) for k in range(n)],close=True),F(0xF2668B if cc!=0xFFC9DC else 0xFFFFFF))
        for i in range(int(w/11)):
            X=-w+14+i*(2*w-28)/max(1,int(w/11)-1); c.drawLine(X,b-h+4,X,b-h-20,K(PC4[i%4],6)); 
            if lit: c.drawOval(skia.Rect.MakeLTRB(X-5,b-h-38-3*abs(sin(t*9+i)),X+5,b-h-22),F(0xFFB02E))
    if bite: [c.drawCircle(150+a,-60+b,r,F(0xE9C48A)) for a,b,r in((8,0,34),(-2,-26,22),(0,26,24))]
    c.restore()
def pud(c,x,y,s,t,w=0.): c.save(); c.translate(x,y); c.scale(s,s); q=sin(t*16)*w; shp(c,path(('M',-120,-70),('C',-110+q*30,-190,110+q*30,-190,120,-70),close=True),0xFFE3A0,6); shp(c,path(('M',-70+q*18,-138),('Q',q*28,-176,72+q*18,-138),('Q',40,-112,10,-128),('Q',-30,-106,-70+q*18,-138),close=True),0xB0603A,4); shp(c,path(('M',-160,-76),('L',160,-76),('Q',130,0,70,0),('L',-70,0),('Q',-130,0,-160,-76),close=True),0x5FB0D8,6); c.restore()
def pbase(c,S,t):
    sky(c,'day'); wld(c,.12); sun(c,1500,170); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('gparty'),0,0,LIN)
    for a,b in((620,1360),(1360,2060)): c.drawPath(path(('M',a,470),('Q',(a+b)/2,610,b,470)),K(OL,4)); [shp(c,poly([(X-17,Y),(X+17,Y),(X,Y+36)]),PC4[i%4],3) for i in range(1,12) for u in[i/12] for X,Y in[(a+(b-a)*u,470+4*u*(1-u)*70)]]
    for i,(x,y) in enumerate(((760,330),(840,280),(900,350),(2100,300),(2180,350),(2240,270))): a=sin(t*1.6+i)*12; c.drawPath(path(('M',x+a,y+50),('Q',x-a,640,x,800)),K(OL,3)); ell(c,x+a,y,46,54,PC4[i%4],5); c.drawOval(skia.Rect.MakeLTRB(x+a-24,y-34,x+a-8,y-8),F(0xFFFFFF,.6))
def glowframe(c,t):
    for i in range(40): k=(t*.12+h01(i,1))%1; x=h01(i,2)*W+sin(t+i)*30; y=H*(1-k); r=2+5*h01(i,3); c.drawCircle(x,y,r,F(0xFFF3B0,round(.9*sin(k*pi),1)))
    c.drawRect(skia.Rect.MakeWH(W,H),F(0xFFC94A,.10)); [c.drawRect(skia.Rect.MakeXYWH(q,q,W-2*q,H-2*q),K(0xFFE9A0,26,round(.34-.1*(q/26),2))) for q in(0,26,52)]
def s07(c,S,t):
    T=S.T; ck,bi,pa,fp,gi,so,en,nw=map(T,('cake','bite','paint','flap','gift','song','end','now')); singing=so<t<en
    if t>=nw:
        heads('ann'); cam(c,S.tr(t,[(nw,(1300,540,1.)),('L7-.1',(1660,600,1.7),.5),('L7+1.4',(1660,540,2.2),.4),('L8-.1',(1300,540,1.8),0),('L9-.1',(1660,580,1.8),0),('E9+.3',(1350,560,1.),.7)]),ww=GW); ebase(c,S,t); c.saveLayer(None,DUSK); em=lambda a:[(0,'laugh'),('L7','happy'),('L9+1','laugh')]
        sunflower(c,1960,926,1.,t); dayc(c,1080,400+sin(t*2)*16,.9,t,0xFFD23F,'laugh'); A(c,S,t,'gus',760,945,1.12,face=1,pose='hips',emo='happy'); A(c,S,t,'rosa',930,985,1.1,face=1,pose='idle',emo=em(0)); A(c,S,t,'mina',1100,990,1.12,face=1,pose=[(0,'up'),('L7','idle'),('L9+1','up')],emo=em(0)); A(c,S,t,'toby',1240,995,1.12,face=1,pose=[(0,'tum')],emo=em(0)); A(c,S,t,'ann',1420,985,1.12,face=1,pose=[(0,'pointup'),('L7-.4','idle')],emo=em(0))
        A(c,S,t,'mayor',1660,985,1.18,face=-1,pose=[(0,'hold'),('L7','hold'),('E7+.2','face'),('L9','up')],emo=[(0,'happy'),('L7','surprised'),('L9','laugh')],hold=mirror if t<T('E7')+.2 else None,bob=18*abs(sin(t*7))*(t>T('E9'))); A(c,S,t,'bob',1880,985,1.1,face=-1,emo=em(0)); A(c,S,t,'lee',2050,985,1.1,face=-1,emo=em(0)); puffat(c,S,t,1290,560,.74,[(0,'laugh'),('L8','shy'),('L9+1','laugh')],look=(.7,.2)); c.restore(); c.restore(); XH.clear(); XB.clear(); iris(c,t,S.dur,i=False); return
    # ---------------- inside Tuesday
    XH.clear(); XB.clear(); cr_=t>gi-.1
    for i,n in enumerate(('mina','ann','bob','lee','rosa')): XH[n]=crown((0xFFD23F,0xF2B6D0,0x9BEAF7,0xFF9BC8,0xC79BFF)[i],.9)
    tc=crown(0x9BE8A8,.9); XH['toby']=(lambda c,C,t2,talk,emo:(gap(c,C,t2,talk,emo),tc(c,C,t2,talk,emo))) if t>bi+1.2 else tc
    if t>pa+3 : XB['mayor']=butterfly
    if t>T('E4')-.8: XH['gus']=crown(0xFFD23F,1.25,46)
    A4=(en-so)/5; ph=int((t-so)/A4) if singing else -1; u=(t-so)-ph*A4 if singing else 0
    v=S.tr(t,[(0,(1300,520,1.02)),('L0',(1300,500,.95),6),('cake',(1300,620,1.35),1.),('L1+4',(1130,660,1.7),1),('bite',(1100,690,2.1),.4),('L2-.1',(1080,650,1.6),.3),('paint',(1830,620,1.6),0),('flap',(1830,560,1.3),.5),('gift',(960,640,1.55),0),('L5-.1',(900,620,1.5),.4),('song',(1300,540,1.),.8),('end',(1300,520,.98),.4)])
    if ph==1: v=(1000,640,1.35+.01*u)
    if ph==2: v=S.tr(t,[(so+2*A4,(1780,520,1.2)),(so+2*A4+3.4,(1880,640,1.4),.6)])
    if ph==3: v=(1760,690,1.4+.01*u)
    if ph==4: v=(1300,540,1.03-.01*u)
    cam(c,v,ww=GW); pbase(c,S,t); table(c,1300,985,460,0xFFFFFF); cake70(c,1300,855,.86,t,1,t>bi+.3); 
    fj=so+2*A4+1.4; f=t-fj; pud(c,2080,985,1.1,t,max(0,1-(f-1.5)/1.6) if f>1.5 else .06); P=singing or t>=en
    emo=lambda e:'laugh' if P else e; B=lambda i:26*abs(sin(t*7+i))*P; po=lambda p:'dance' if P else p
    A(c,S,t,'gus',900,955,1.14,face=1,pose=po([(0,'open'),('gift','face'),('L5','up'),('E5','hips')]),emo=emo([(0,'happy'),('gift','surprised'),('L4+2','laugh')]),bob=B(0)); A(c,S,t,'mina',1060 if t<gi or singing else 1100,985,1.12,face=1 if t<gi else -1,pose=po([(0,'idle'),('gift','reach'),('L5','up')]),emo=emo('happy'),bob=B(1))
    bx=1185; wob=max(0,1-abs(t-bi-.3)/.4); A(c,S,t,'toby',bx,995,1.12,face=1,pose=po([(0,'up'),('L1+4','hold'),('bite+1.','up')]),emo=emo([(0,'happy'),('bite','closed'),('bite+1','surprised'),('L2+1','laugh')]),lean=14*wob,bob=B(2),hold=(lambda c,h:(shp(c,poly([(h[0]-10,h[1]),(h[0]+58,h[1]),(h[0]+58,h[1]-44),(h[0]-10,h[1]-30)]),0xF7D9A8,4),c.drawLine(h[0]-8,h[1]-32,h[0]+56,h[1]-44,K(0xF2668B,13)))) if T('L1')+4<t<pa else None)
    if bi+1<t<pa: z=back((t-bi-1)/.4); c.save(); c.translate(1250,610-20*sin(t*3)); c.scale(z*1.5,z*1.5); glow(c,0,0,70,0xFFFFFF,.8); shp(c,path(('M',-16,-16),('Q',0,-26,16,-16),('Q',20,0,12,20),('Q',6,22,4,8),('Q',0,2,-4,8),('Q',-6,22,-12,20),('Q',-20,0,-16,-16),close=True),0xFFFFFF,4); c.restore()
    A(c,S,t,'ann',1440 if t<pa or t>=so else 1700,985,1.12,face=1,pose=po([(0,'idle'),('paint+1','reach'),('E3','up')]),emo=emo('happy'),bob=B(3)); A(c,S,t,'rosa',760,1000,1.1,face=1,pose=po('up'),emo=emo('happy'),bob=B(4)); A(c,S,t,'lee',1620 if t>=so or t<pa else 1560,1000,1.12,face=-1 if not P else 1,pose='hold',emo='laugh' if P or t>T('L5') else 'happy',hold=guitar,bob=B(5)*.6)
    mx,my=1840,985; ml=0
    if singing and f>0:
        if f<1.5: mx,my=1840+f/1.5*240,985-sin(f/1.5*pi)*330-40*f/1.5
        else: mx,my=2080,970
    if f>1.5 and singing: c.save(); c.clipRect(skia.Rect.MakeLTRB(1500,0,2500,905)); char(c,'mayor',2080,1000,1.15,-1,t,pose='up',emo='laugh',talk=.4,shadow=False); c.restore(); pud(c,2080,985,1.1,t,max(0,1-(f-1.5)/1.6)) if 0 else (c.save(),c.clipRect(skia.Rect.MakeLTRB(1700,898,2500,1100)),pud(c,2080,985,1.1,t,.1),c.restore()); [c.drawCircle(2080+cos(i*.5)*(f-1.5)*400,840-abs(sin(i*.5))*(f-1.5)*420+(f-1.5)**2*500,15,F(0xFFE3A0)) for i in range(13)] if f<2.6 else None
    else: A(c,S,t,'mayor',mx,my,1.17,face=1 if singing and f>0 else -1,pose='up' if singing and f>0 else po([(0,'hips'),('L3','open'),('flap','dance')]),emo=emo([(0,'happy'),('L3','laugh'),('L4','happy')]),bob=B(6)*(f<=0) if singing else 20*abs(sin(t*6))*(fp<t<gi),shadow=not(singing and f>0),lean=16*(singing and f>0))
    if fp<t<gi or t>en: [bfly(c,1700+i*130,430+sin(t*2+i)*40,.7,t+i,sin(t+i)*20) for i in range(3)]
    # the bus driver dances with the ducks
    dX=1800 if ph==3 else 2250; A(c,S,t,'bob',dX if ph==3 else 2270,1005,1.14,face=-1,pose=po('up'),emo=emo('happy'),bob=B(7)); [(duck(c,dX-190+i*130+(60 if i==2 else 0),1040-30*abs(sin(t*7+i)),1.25,t+i,1 if int(t*1.75+i)%2 else -1,talk=abs(sin(t*7+i))),) for i in range(3)]
    puffat(c,S,t,1300,440 if ph!=2 else 420,.75,'laugh' if P else 'happy',arms='up'); 
    if P: notes(c,1300,620,t,10)
    c.restore(); glowframe(c,t)
    if P:
        for i in range(50): k=(t*.2+h01(i,1))%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
    flash(c,1-ease(t/1.6),0xFFF3B0); flash(c,ease((t-nw+.5)/.5),0xFFF3B0); XH.clear(); XB.clear()
def folks(c,S,t,look,emo,pose='idle',mn=1130,tb=1290):
    for i,(n,x,f) in enumerate((('rosa',620,1),('ann',1480,-1),('mayor',1700,-1),('bob',1900,-1),('lee',2080,-1))): A(c,S,t,n,x,985+(i%2)*14,1.12,face=f,emo=emo,pose=pose if n!='mayor' else 'hips',look=look)
def s08(c,S,t):
    T=S.T; fl,ho,se,dk,la=map(T,('fly','home','set','dark','laugh')); heads('ann',mina=False)
    if t<fl+4.2 or se<=t<dk:
        q=t-fl
        cam(c,S.tr(t,[(0,(1100,560,1.05)),(0,(1080,520,1.3),4),('L1-.1',(960,620,1.6),.7),('fly',(1300,460,1.),1.5)]) if t<se else S.tr(t,[(se,(1300,470,1.)),(se,(1350,430,1.08),6)]),ww=GW)
        if t<se: ebase(c,S,t)
        else:
            k=ease((t-T('E3')+.2)/2.6); h=T('L3')+1.2; sky(c,'sunset'); sky(c,'night',ease((k-.2)/.8)); wld(c,.3); (hsun(c,1500,400,t,1.,True,150,say=True) if k<=0 else (glow(c,1500,430+k*560,330,0xFFF0B0,.6*(1-k)+.01),circ(c,1500,430+k*560,80,0xFFE27A,5,0xE09A3A),eyes(c,1500,422+k*560,26,14,18,'closed',t,1,(0,0),bw=0),mouth(c,1500,456+k*560,13,0,'happy'))); c.restore(); lay(c,'cw',.25,-60,dx=-t*8,a=round(.6*(1-k)+.01,2)); lay(c,'hwet' if k<.6 else 'hnight',.45,20); wld(c); c.drawImage(IM('geve'),0,0,LIN); c.drawImage(IM('gnight'),0,0,LIN,skia.Paint(Alphaf=k))
        sunflower(c,1960,926,1.,t); c.saveLayer(None,DUSK if t<se or t<T('E3')+1 else NIGHT); folks(c,S,t,(.4,-.8),'happy','idle' if t<fl+1 or t>se else 'wave'); A(c,S,t,'gus',900,950,1.14,face=1,pose=[(0,'hips'),('L1','tum'),('E1','wave'),('set','hips')],emo=[(0,'happy'),('L1','shy'),('fly','happy')],look=(.5,-.8)); A(c,S,t,'mina',1130,985,1.12,face=1 if t>fl else -1,pose=[(0,'idle'),('fly+.6','wave'),('set','up')],emo='happy',look=(.4,-.8)); A(c,S,t,'toby',1290,995,1.12,face=1,pose=[(0,'idle'),('fly+.8','up'),('set','up')],emo=[(0,'surprised'),('fly','happy'),('set','laugh')],look=(.4,-.8)); puffat(c,S,t,760,560,.72,'happy',look=(.6,-.5),arms='up' if t>fl else 'idle')
        if t<se:
            k=ease(q/4.) if q>0 else 0; x,y=lerp(1090,2300,k)+sin(t*1.6)*30*(1-k),lerp(470,60,k)+sin(t*2)*16-sin(k*pi)*60; [c.drawCircle(x-i*26-10,y+i*10*(1-k)+20+sin(t*5+i)*8,9-i*.8,F(0xFFF3B0,round(.8-i*.07,2))) for i in range(10)] if k>0 else None; dayc(c,x,y,1.05*(1-.35*k),t,0xFFD23F,S.st(t,[(0,'closed'),('L0+1','happy'),('L1','happy'),('fly','laugh')]),wings=S.tr(t,[(0,.5),('L0+.8',1.25,1.2)]),look=(-.5,.4))
        c.restore(); c.restore()
    elif t<se:
        q=t-fl-4.2; cam(c,S.tr(t,[(fl+4.2,(1500,545,1.01)),('home',(1980,530,1.28),1.4)]),ww=RW); rbase(c,S,t,'sunset',1 if q>2.8 else 0,'closed' if q<2.8 else 'happy'); k=ease(q/2.8); tort(c,1900,985,1.05,t,S.talk('tort',t),'happy' if t<T('E2') else 'closed',step=0,face=1 if q<2 else -1,look=(.2,-.8))
        if q<2.8: dayc(c,lerp(CX-150,2008,k),lerp(260,306,k)-sin(k*pi)*150,lerp(.7,.78,k),t,0xFFD23F,'happy')
        c.restore(); 
        if q<.8: flash(c,(1-q/.8)*.6,0xFFF3B0)
    else:
        cam(c,S.tr(t,[(dk,(1100,520,1.05)),('L4-.1',(960,650,1.8),.6),('L5-.1',(1130,660,1.7),.5),('L6-.1',(960,640,1.7),.4),('L7-.1',(1290,680,1.7),.4),('laugh',(1200,580,1.15),.5),('L8+3',(1250,400,1.),6)]),ww=GW); sky(c,'night'); moon(c); lay(c,'cn',.2,-200,dx=-t*8,a=.6); lay(c,'hnight',.45,20); wld(c); c.drawImage(IM('gnight'),0,0,LIN)
        [ (rr(c,x,540,110,110,10,0xFFE08A,6),glow(c,x+55,595,170,0xFFD978,.6)) for x in(120,456)]; glow(c,1200,900,560,0xFFC978,.35); c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffE2D8F0,skia.BlendMode.kModulate))); L=t>T('L6')
        x0=1205; glow(c,x0,900,170+8*sin(t*5),0xFFE27A,.8); rr(c,x0-44,850,88,116,16,0xFFF3B0,6); [c.drawLine(x0+q,854,x0+q,962,K(0xC9973A,6)) for q in(-22,22)]; rr(c,x0-54,834,108,24,8,0xC9973A,6); rr(c,x0-58,958,116,24,8,0xC9973A,6); c.drawPath(path(('M',x0-30,834),('Q',x0,772,x0+30,834)),K(OL,9)); ell(c,x0,916,13,22+3*sin(t*9),0xF08A3C,0)
        folks(c,S,t,(.4,.1),'laugh' if L else 'happy','up' if L and t<T('L8') else 'idle'); A(c,S,t,'gus',900,950,1.14,face=1,pose=[(0,'shy'),('L6','up'),('E6','tum'),('L8','open')],emo=[(0,'sad'),('L5+3','surprised'),('L6','laugh')],look=(.4,-.4) if t<T('L5') else (.5,.1)); A(c,S,t,'mina',1060,985,1.12,face=[(0,-1),('L7',1)],pose=[(0,'idle'),('L5','open'),('E5','idle'),('laugh','tum')],emo=[(0,'happy'),('L6','laugh')]); A(c,S,t,'toby',1350,995,1.12,face=-1,pose=[(0,'idle'),('L7','up'),('laugh','tum')],emo=[(0,'happy'),('L6','laugh')]); puffat(c,S,t,1220,560,.72,'laugh' if L else 'happy',arms='up' if L else 'idle')
        if t>T('L8'): 
            for i in range(18): u=clamp((t-T('L8')-i*.25)/1.2); a=i*.7; x,y=1500+cos(a)*(90+i*13),190+sin(a)*(60+i*7); z=9*u*(1+.3*sin(t*4+i)); c.drawPath(poly([(x,y-z*1.6),(x+z*.4,y-z*.4),(x+z*1.6,y),(x+z*.4,y+z*.4),(x,y+z*1.6),(x-z*.4,y+z*.4),(x-z*1.6,y),(x-z*.4,y-z*.4)]),F(0xFFE27A)) if u>0 else None
        c.restore(); c.restore()
    XH.clear(); XB.clear(); iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; mu,bu,cl=T('munch'),T('butter'),T('close'); heads('ann',mina=False)
    cam(c,S.tr(t,[(0,(1500,430,1.)),(0,(1400,480,1.1),4),('L1-.1',(1560,330,1.5),1),('L1+3',(1300,560,1.),1.5),('L2-.1',(1230,660,1.5),.5),('L3-.1',(900,640,1.6),.4),('munch',(1050,640,1.25),.5),('L4-.1',(1240,680,1.9),0),('L5-.1',(1080,540,1.7),0),('butter',(1750,560,1.1),0),('L6-.1',(1700,600,1.5),.5),('close',(1250,560,1.1),0),('close',(1250,470,.98),7)]),ww=GW); sky(c,'dawn' if t<T('L1') else 'day'); wld(c,.3); hs=t; sx,sy=1560,250; glow(c,sx,sy,300,0xFFF0B0,.7); circ(c,sx,sy,74,0xFFE27A,5,0xE09A3A); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('glush'),0,0,LIN); sunflower(c,1980,926,1.1,t)
    dayc(c,S.tr(t,[(0,1200),(0,1560,4),('L3',1980,3)]),S.tr(t,[(0,760),(0,340,4),('L3',300,3)])+sin(t*2)*14,.95,t,0xF08A3C,S.st(t,[(0,'happy'),('L1','shy'),('L1+3','laugh'),('L3','happy'),('butter','laugh')]),look=(-.5,.6),gl=.4)
    table(c,985,985,300,0xFFF6E0); k=t>mu; tin(c,985,857,.86,t,lid=S.tr(t,[(0,0),('L3+.4',1,.5)]))
    if t>T('L3')+.6: [biscuit(c,945+i*40,764-6*abs(sin(t*3+i)),.95,True,t+i) for i in range(3 if t<mu else 2)]
    hb=(lambda c,h:biscuit(c,h[0]+4,h[1]-20,1.,False)) if mu<t<bu else None
    for n,x,f in(('rosa',620,1),('bob',1480,-1),('lee',2150,-1)): A(c,S,t,n,x,985,1.1,face=f,emo='happy' if t<cl else 'laugh',pose='wave' if T('L1')+2.6<t<T('L2') else 'idle',look=(.4,-.4) if t<T('L2') else None)
    A(c,S,t,'gus',800,945,1.14,face=1,pose=[(0,'idle'),('L1+2.6','wave'),('L2','hips'),('L3','open'),('E3','hips'),('close','open')],emo=[(0,'happy'),('L4','laugh')]); A(c,S,t,'mina',1130,985,1.12,face=[(0,1),('L2',-1),('butter',1),('close',-1)],pose=[(0,'idle'),('L1+2.6','wave'),('L2','idle'),('munch','hold'),('butter','idle')],emo=[(0,'happy'),('munch','closed'),('L4','laugh')],hold=hb); A(c,S,t,'toby',1290,995,1.12,face=[(0,1),('L2',-1),('L4',1),('butter',1),('close',-1)],pose=[(0,'idle'),('L1+2.6','up'),('L2','idle'),('munch','hold'),('L4','pointup'),('butter','idle')],emo=[(0,'happy'),('munch','closed'),('L4','laugh'),('butter','surprised'),('L6+2','laugh')],hold=hb if t<T('L4') else None)
    puffat(c,S,t,1130,540,.74,[(0,'happy'),('L5','laugh'),('butter','surprised'),('L6+2','laugh')],face=1,look=(.3,.4)); A(c,S,t,'ann',1640 if t<bu else 2300,985,1.1,face=-1,emo='happy',pose='idle') if t<bu or t>=bu else None
    if t>bu-.2:
        x=S.tr(t,[('butter',2500),('butter',1740,2.4)]); y=985-70*abs(sin(t*3.4))*(1-clamp((t-T('L6'))/.6)); 
        c.save(); c.translate(x,y-250); [ (c.save(),c.scale(d*(.8+.2*sin(t*6)),1),ell(c,130,-30,120,100,0xB98BF2,7,0x6A3A9A),ell(c,100,90,86,66,0xFF9BC8,7,0x6A3A9A),[c.drawCircle(a,b,14,F(0xFFE066)) for a,b in((170,-60),(120,10),(116,100))],c.restore()) for d in(-1,1)]; c.restore()
        A(c,S,t,'mayor',x,y,1.18,face=-1,pose=[(0,'dance'),('L6','open'),('E6','hips'),('close','dance')],emo='laugh',walk=None)
    c.restore(); XH.clear(); XB.clear(); iris(c,t,S.dur)
def s10(c,S,t):
    T=S.T; cr=T('cred'); heads('ann',mina=False); cam(c,(1300,540,1.),ww=GW); pbase(c,S,t); L=[('bob',-790),('ann',-630),('gus',-440),('mina',-260),('toby',-100),('mayor',290),('rosa',490),('lee',640)]
    if VERT: L=[('mina',-300),('toby',-120)]
    for i,(n,x) in enumerate(L): k=back(clamp((t-.3-i*.1)/.5)); char(c,n,CAM[0]+x,985+(1-k)*500,1.13,1 if x<80 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0)
    tin(c,CAM[0]+90,1000,1.,t,1,.5); dayc(c,CAM[0]+90,760+sin(t*2)*26,.95,t,0xFFD23F,'laugh',.4*abs(sin(t*5))); tort(c,CAM[0]+800,1010,.6,t,.3*abs(sin(t*4)),'laugh',face=-1); c.restore(); puff(c,170,440+sin(t*2)*30,.7,t,'laugh',.4,arms='up')
    if t<cr: title(c,t-.4,ENDT[0],300,210,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],200,92,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,300,52,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,295,52,0xFFFFFF,1,14)
    XH.clear(); XB.clear(); dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
