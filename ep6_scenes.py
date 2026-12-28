from scenes import *
import scenes as _s
BW=2600; PC=(0xF2668B,0xFFC928,0x5FB0D8,0x7CC36A,0x9A7BE8,0xF08A3C); SN=0xFDFEFF; SAND=0xF6DCA2
HOT={'en':'CLUNK!','hi':'खटाक!','pa':'ਖੜਾਕ!'}[CL]; PLOP={'en':'PLOP!','hi':'छपाक!','pa':'ਛਪਾਕ!'}[CL]; HAHA={'en':'HA HA HA!','hi':'हा हा हा!','pa':'ਹਾ ਹਾ ਹਾ!'}[CL]; WHEE={'en':'WHEEEE!','hi':'याहू!','pa':'ਯਾਹੂ!'}[CL]; ICE={'en':'ICE CREAM','hi':'आइसक्रीम','pa':'ਆਈਸਕਰੀਮ'}[CL]
# ------------------------------------------------ Kulfi
def kface(c,t,emo='happy',talk=0.,look=(0,0),ink=0x2F3E70,nose=True,seed=3):
    """button eyes and a plum nose; used on snow, sand, sea and in the bath"""
    for d in(-1,1):
        ex,ey=d*27+look[0]*5,-8+look[1]*5
        if emo=='laugh': c.drawPath(path(('M',ex-15,ey+5),('Q',ex,ey-19,ex+15,ey+5)),K(ink,8))
        else:
            r=17 if emo in('surprised','scared') else 15; circ(c,ex,ey,r,0x3F6FB5,4,ink); c.drawCircle(ex,ey,r-5,F(0x2F4F8F)); [c.drawCircle(ex+a*4,ey+b*4,2.2,F(0xFFFFFF)) for a in(-1,1) for b in(-1,1)]; c.drawCircle(ex-6,ey-8,3.4,F(0xFFFFFF,.9))
        a={'sad':-.4,'scared':-.4,'angry':.4}.get(emo,-.05); by=ey-29-(7 if emo in('surprised','scared') else 0); c.drawLine(ex-14,by+d*a*14,ex+14,by-d*a*14,K(ink,6))
        c.drawOval(skia.Rect.MakeLTRB(d*48-12,12,d*48+12,26),F(0xFF7FA0,.45))
    mouth(c,2,27,19,talk,emo,teeth=False)
    if nose: circ(c,4,13,12,0x9A4FA8,4,ink); c.drawPath(path(('M',4,2),('Q',8,-8,16,-8)),K(0x4FA65B,4)); c.drawCircle(0,9,3.4,F(0xFFFFFF,.8))
def pothat(c,x,y,s=1.,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.drawPath(path(('M',0,-92),('Q',-4,-118,10,-134)),K(0x4FA65B,7)); [c.drawCircle(10+11*cos(q*1.257),-140+11*sin(q*1.257),8,F(0xFFFFFF)) for q in range(5)]; c.drawCircle(10,-140,7,F(0xFFC928)); [shp(c,path(('M',0,-100),('Q',d*18,-122,d*32,-106),('Q',d*16,-96,0,-100),close=True),0x5FB55A,3) for d in(-1,1)]
    shp(c,poly([(-50,-22),(-34,-92),(34,-92),(50,-22)]),0xD9713F,5); c.drawPath(poly([(-46,-28),(-31,-88),(-14,-88),(-24,-28)]),F(0xFFFFFF,.18)); rr(c,-60,-34,120,30,8,0xE58A55,5); [c.drawLine(q,-60,q+12,-48,K(0xFFE0B0,5)) for q in(-26,-6,14)]; c.restore()
def kulfi(c,x,y,s,t,emo='happy',talk=0.,look=(0,0),face=1,pose='idle',hat=True,scarf=True,melt=0.,col=SN,nose=True,shades=False,rot=0,hold=None,shadow=True,heads=1,bob=0,arms=True,ink=0x5A6FA8):
    sh=mix(col,0x7F9AD0 if col==SN else 0xB98A4A,.28); c.save(); c.translate(x,y-bob)
    if shadow: c.drawOval(skia.Rect.MakeLTRB(-120*s,bob-12*s,120*s,bob+14*s),F(0x1A1030,.18))
    if melt>0: c.drawOval(skia.Rect.MakeLTRB(-(120+60*melt)*s,-10*s,(120+60*melt)*s,20*s),F(0xBFE6FA,.85))
    c.scale(s*face*(1+.12*melt),s*(1-.06*melt)); c.rotate(rot); br=sin(t*2)*2
    P={'idle':((104,-128),(-104,-128)),'up':((118,-236+8*sin(t*9)),(-118,-236-8*sin(t*9))),'wave':((124,-232+18*sin(t*9)),(-104,-128)),'point':((150,-190),(-104,-128)),'hips':((84,-140),(-84,-140)),'hold':((112,-160),(60,-140)),'dance':((116,-190+44*sin(t*7)),(-116,-190-44*sin(t*7))),'shrug':((126,-190),(-126,-190))}[pose]
    def arm(h,d):
        limbq(c,(d*72,-176),((d*72+h[0])/2+d*14,(-176+h[1])/2+16),h,26,col,10); circ(c,h[0],h[1],22,0xE5484D,5); circ(c,h[0]-d*14,h[1]-10,9,0xE5484D,4); rr(c,h[0]-d*20-9,h[1]-12+4,18,24,6,0xFFFFFF,4)
    if arms: arm(P[1],-1)
    ell(c,0,-88,112+br,94,sh,6,ink); c.drawOval(skia.Rect.MakeLTRB(-96,-176,98,-18),F(col)); 
    for i,(b,cc) in enumerate(((-124,0xF2668B),(-90,0x7CC36A),(-56,0xFFC928))): circ(c,8,b,10,cc,4)
    for k in range(heads):
        c.save(); c.translate(sin(t*2+k)*(k*5),-226-k*92); q=1-.13*k; c.scale(q,q); ell(c,0,0,82,74,sh,6,ink); c.drawOval(skia.Rect.MakeLTRB(-72,-66,76,58),F(col)); kface(c,t+k,emo,talk,look,nose=nose)
        if shades: [rr(c,d*28-24+0,-26,48,34,12,0x2A2230,4) for d in(-1,1)]; c.drawLine(-5,-14,5,-14,K(OL,6)); [c.drawLine(d*28-12,-16,d*28-2,-20,K(0xFFFFFF,4,.8)) for d in(-1,1)]
        c.restore()
    if scarf: c.drawPath(path(('M',-62,-172),('Q',0,-142,64,-172)),K(OL,34)); c.drawPath(path(('M',-62,-172),('Q',0,-142,64,-172)),K(0xFFC928,24)); [c.drawLine(q,-164+10*(1-abs(q)/60),q+3,-146+10*(1-abs(q)/60),K(0x5FB0D8,8)) for q in(-44,-20,6,30)]; c.save(); c.translate(-48,-160); c.rotate(10+sin(t*3)*6); rr(c,-13,0,26,66,6,0xFFC928,5); [c.drawLine(-9,q,9,q,K(0x5FB0D8,8)) for q in(18,42)]; c.restore()
    if hat: pothat(c,2,-288-(heads-1)*82,1.,-5)
    if melt>0: [drop(c,(h01(i,5)-.5)*180,-150+((t*.8+i*.31)%1)*140,.55) for i in range(5)]
    if arms: arm(P[0],1)
    if hold: hold(c,P[0])
    c.restore()
def case(c,x,y,s=1.,r=0): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.drawPath(path(('M',-24,-84),('L',-24,-104),('L',24,-104),('L',24,-84)),K(OL,14)); c.drawPath(path(('M',-24,-84),('L',-24,-104),('L',24,-104),('L',24,-84)),K(0xC9973A,7)); rr(c,-64,-86,128,86,12,0x4E9A86,6); [c.drawLine(q,-82,q,-4,K(0xF2C230,9)) for q in(-40,40)]; circ(c,0,-46,17,0xFFF3B0,3); [c.drawLine(cos(a)*22,-46+sin(a)*22,cos(a)*28,-46+sin(a)*28,K(0xFFF3B0,4)) for a in(0,.8,1.6,2.4,3.1,3.9,4.7,5.5)]; c.restore()
def umb(c,x,y,s,col,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.drawLine(0,0,0,-130,K(OL,13)); c.drawLine(0,0,0,-130,K(0xB07A4E,6)); p=path(('M',-120,-110),('C',-100,-220,100,-220,120,-110),('Q',90,-132,60,-110),('Q',30,-132,0,-110),('Q',-30,-132,-60,-110),('Q',-90,-132,-120,-110),close=True); shp(c,p,col,5); [c.drawPath(path(('M',q,-112),('Q',q*.5,-180,0,-190)),K(OL,3)) for q in(-60,0,60)]; circ(c,0,-194,7,col,4); c.restore()
def head(c,S,n,x,y,s,t,face=1,emo='happy',pose='idle',look=(.4,0),**k): C=CH[n]; char(c,n,x,y+(C['leg']+C['tor']+C['hy']-26)*s,s,face,t,emo=emo,talk=S.talk(n,t),pose=pose,look=look,shadow=False,**k)
def cone(c,x,y,s,t=0,cols=(0xFFC9DC,0xFFF6E0,0xB9E8D0)): c.save(); c.translate(x,y); c.scale(s,s); shp(c,poly([(-26,-40),(26,-40),(0,30)]),0xE0A85A,4); [c.drawLine(-18+q*12,-38,-4+q*6,0,K(0xB07A3A,3)) for q in range(4)]; circ(c,0,-52,28,cols[0],4); circ(c,0,-52-26,22,cols[1],4) if len(cols)>1 else None; circ(c,2,-108,8,0xE5484D,3) if len(cols)>1 else None; c.restore()
def van(c,S,t,x,y,s=1.,mv=0.,emo={},ken='happy',who=('mayor','mina','toby','rosa'),k=True,rot=0,cold=True,kt=None,ks=.5,open_=False):
    """Rosa's ice cream van, facing right"""
    b=abs(sin(t*11))*5*mv; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-440,-14,400,18),F(0x1A1030,.2)); c.translate(0,-b)
    c.save(); c.translate(-150,-352); c.rotate(-8+sin(t*3)*2*mv); cone(c,0,0,1.9,t); c.restore()
    shp(c,path(('M',-430,-56),('L',-430,-330),('Q',-430,-366,-394,-366),('L',210,-366),('C',300,-366,330,-250,350,-196),('C',396,-190,408,-160,408,-56),close=True),0xBFEBDD,7); c.save(); c.clipPath(path(('M',-430,-56),('L',-430,-330),('Q',-430,-366,-394,-366),('L',210,-366),('C',300,-366,330,-250,350,-196),('C',396,-190,408,-160,408,-56),close=True),True); c.drawRect(skia.Rect.MakeLTRB(-440,-150,420,-50),F(0xF7A8C4)); c.drawPath(path(('M',-440,-150),*[('Q',-440+(i+.5)*48,-122,-440+(i+1)*48,-150) for i in range(18)],('L',430,-162),('L',-440,-162),close=True),F(0xFFFFFF)); c.restore()
    W4=((-408,104,who[0],-1),(-20,150,None,0),(152,140,who[3],1))
    def win(a,w,fn,h=130,y0=-322):
        rr(c,a,y0,w,h,16,0xDFF5FB,6); c.save(); c.clipRect(skia.Rect.MakeXYWH(a+3,y0+3,w-6,h-6)); fn(); c.restore(); c.drawRoundRect(skia.Rect.MakeXYWH(a,y0,w,h),16,16,K(OL,6))
    e=lambda n:emo.get(n,'happy') if not isinstance(emo.get(n),list) else S.st(t,emo[n])
    win(-408,112,lambda:head(c,S,who[0],-352,-246,.62,t,1,e(who[0])) if who[0] else None); win(-22,158,lambda:(head(c,S,who[1],24,-248,.62,t,1,e(who[1])) if who[1] else None,head(c,S,who[2],96,-244,.62,t+1,1,e(who[2])) if who[2] else None)); win(158,126,lambda:head(c,S,who[3],206,-244,.66,t,1,e(who[3])) if who[3] else None)
    def hatch():
        c.drawRect(skia.Rect.MakeXYWH(-280,-324,240,170),F(0x9FD8F0 if cold else 0xF7D9A8)); 
        if k: kulfi(c,-160,-70-max(0,.5-ks)*300,ks*1.36,t,ken,S.talk('kulfi',t) if kt is None else kt,(.4,0),shadow=False,pose='idle' if mv<.5 else 'wave',melt=0 if cold else .7)
        if cold: [c.drawCircle(-270+h01(i,2)*220,-320+((t*.25+h01(i,1))%1)*160,4,F(0xFFFFFF,.9)) for i in range(12)]
    win(-274,230,hatch,156,-322); rr(c,-290,-172,262,18,6,0xFFFFFF,5); [shp(c,path(('M',-290+i*37.4,-334),('L',-252.6+i*37.4,-334),('L',-252.6+i*37.4,-306),('Q',-271.3+i*37.4,-288,-290+i*37.4,-306),close=True),0xF2668B if i%2 else 0xFFFFFF,4) for i in range(7)]
    im=ltext(ICE,64,0xFFFFFF,16,0xD9487A); z=min(.8,240/im.width()); ltitle(c,ICE,-160,-104,64,0xFFFFFF,z,16); circ(c,392,-120,15,0xFFF3B0,5); rr(c,376,-78,44,20,8,0xC9CED8,5)
    for q in(-290,240): circ(c,q,-44+b,50,0x3A3A48,6); circ(c,q,-44+b,24,0xF7A8C4,5); a=x*-.02+t*9*mv; c.drawLine(q-18*cos(a),-44+b-18*sin(a),q+18*cos(a),-44+b+18*sin(a),K(OL,5))
    c.restore()
# ------------------------------------------------ new places
def snowy(c):
    garden(c,True); c.drawRect(skia.Rect.MakeLTRB(0,793,GW,2600),F(0xF1F6FF)); c.drawLine(0,790,GW,790,K(OL,5))
    for i in range(50): a,b=h01(5,i,1)*GW,830+h01(5,i,2)*240; c.drawPath(path(('M',a,b),('Q',a+30,b-10,a+64,b)),K(0xC9D8F2,5))
    shp(c,path(('M',4,450),('L',150,216),('Q',340,176,530,216),('L',680,450),('Q',640,400,600,430),('Q',560,380,500,410),('Q',440,360,380,400),('Q',300,360,240,400),('Q',170,370,120,420),('Q',60,400,4,450),close=True),0xFFFFFF,5); rr(c,462,132,80,26,12,0xFFFFFF,5)
    x=740
    while x<GW: c.drawOval(skia.Rect.MakeLTRB(x-20,662,x+20,688),F(0xFFFFFF)); x+=52
    c.drawRect(skia.Rect.MakeLTRB(730,712,GW,722),F(0xFFFFFF)); [c.drawOval(skia.Rect.MakeLTRB(q-14,628,q+130,652),F(0xFFFFFF)) for q in(116,452)]
def palm(c,x,y,s,t=0,lean=.12):
    c.save(); c.translate(x,y); c.scale(s,s); p=path(('M',0,0),('Q',lean*200,-180,lean*900,-370)); c.drawPath(p,K(OL,34)); c.drawPath(p,K(0xC99660,23)); [c.drawLine(lean*(20+i*110)-10+ (0),-40-i*48,lean*(20+i*110)+12,-46-i*48,K(0x9A6A3A,4)) for i in range(7)]; c.translate(lean*900,-370)
    for i,a in enumerate((-2.9,-2.3,-1.6,-.9,-.2,.35,2.8)): c.save(); c.rotate(math.degrees(a)+sin(t*1.4+i)*3); shp(c,path(('M',0,0),('Q',70,-56,176,22),('Q',80,0,0,14),close=True),(0x5FB55A,0x4FA65B)[i%2],5); c.restore()
    [circ(c,a,b,13,0x8A5A3A,4) for a,b in((-12,14),(14,16))]; c.restore()
def sand(c):
    c.drawPath(path(('M',0,812),('Q',500,790,1100,812),('Q',1900,836,BW,806),('L',BW,2600),('L',0,2600),close=True),F(SAND)); c.drawPath(path(('M',0,812),('Q',500,790,1100,812),('Q',1900,836,BW,806)),K(OL,5)); c.drawPath(path(('M',0,826),('Q',500,804,1100,826),('Q',1900,850,BW,820)),K(0xFFFFFF,10,.8))
    for i in range(130): a,b=h01(21,i)*BW,850+h01(22,i)*220; c.drawPath(path(('M',a,b),('Q',a+18,b-8,a+38,b)),K(0xDDB873,4))
    for i in range(16):
        a,b=h01(23,i)*BW,870+h01(24,i)*190; cc=PC[i%6]
        if i%2: shp(c,path(('M',a,b),('Q',a-24,b-30,a,b-34),('Q',a+24,b-30,a,b),close=True),mix(cc,0xFFFFFF,.4),3)
        else: c.drawPath(poly([(a+cos(j*pi/5-1.57)*(17 if j%2==0 else 8),b+sin(j*pi/5-1.57)*(17 if j%2==0 else 8)) for j in range(10)]),F(0xF7962E)); c.drawPath(poly([(a+cos(j*pi/5-1.57)*(17 if j%2==0 else 8),b+sin(j*pi/5-1.57)*(17 if j%2==0 else 8)) for j in range(10)]),K(OL,3))
    for x,s,l in((190,1.25,.14),(2380,1.35,-.16),(2520,1.,.05)): palm(c,x,860,s,0,l)
def bathroom(c):
    c.drawRect(skia.Rect.MakeLTRB(0,0,1920,2600),F(0xBFE0D8)); [c.drawLine(i*96,0,i*96,820,K(0xA5CFC6,4)) for i in range(21)]; [c.drawLine(0,i*96,1920,i*96,K(0xA5CFC6,4)) for i in range(9)]; [c.drawRect(skia.Rect.MakeXYWH(i*192+(j%2)*96+3,j*192+3,90,90),F(0xD3EDE6)) for i in range(10) for j in range(5)]
    c.drawRect(skia.Rect.MakeLTRB(0,820,1920,2600),F(0xF4EBDD)); c.drawLine(0,820,1920,820,K(OL,7)); [c.drawRect(skia.Rect.MakeXYWH(i*120+(j%2)*60,830+j*60,60,60),F(0x9FC3EE,.5)) for i in range(17) for j in range(5)]
    rr(c,1360,170,300,300,150,0x20285C,10); circ(c,1560,280,40,0xFFF3C4,0); [c.drawCircle(1400+h01(9,i)*220,220+h01(9,i,1)*200,3,F(0xFFFFFF)) for i in range(12)]; c.drawLine(1510,175,1510,466,K(OL,8)); c.drawLine(1364,320,1656,320,K(OL,8))
    c.drawLine(200,330,520,330,K(OL,18)); c.drawLine(200,330,520,330,K(0xF2C230,9)); shp(c,path(('M',260,330),('L',440,330),('L',446,560),('L',254,560),close=True),0xF7A8C4,6); [c.drawLine(258,q,444,q,K(0xFFFFFF,9)) for q in(500,524)]
    ell(c,960,960,620,50,0xE8607A,6); ell(c,960,960,540,36,0xF7A8C4,0)
_im=_s.IM
def tint(f,w,col):
    def g(c): f(c); mulA(c,w,max(H,1080),col)
    return surf(w,max(H,1080),g,True)
@lc(None)
def IM2(k):
    if k=='snowg': return surf(GW,max(H,1080),snowy,True)
    if k=='snowev': return tint(snowy,GW,0xD8C8E8)
    if k=='sand': return surf(BW,max(H,1080),sand,True)
    if k=='sandeve': return tint(sand,BW,0xF4C0B0)
    if k=='bathroom': return surf(1920,max(H,1080),bathroom)
    if k=='hsnow': return hills(2400,(0xDCE8FA,0xEAF1FD),1)
    if k=='winter': return skyimg((0x8FB8E0,0xC9DFF2,0xF4F1F8))
    if k=='hot': return skyimg((0x4FB8EE,0xA8E2F5,0xFFF3C8))
    return _im(k)
_s.IM=IM2; IM=IM2
def puffat(c,S,t,x,y,s=.75,emo='happy',**k): puff(c,x,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('puff',t),**k)
def Ku(c,S,t,x,y,s,emo='happy',pose='idle',**k):
    X=S.tr(t,x) if isinstance(x,list) else x; v=(S.tr(t+.02,x)-X)/.02 if isinstance(x,list) else 0; b=k.pop('bob',0)+(abs(sin(t*9))*16*s if abs(v)>20 else 0)
    kulfi(c,X,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('kulfi',t),pose=S.st(t,pose) if isinstance(pose,list) else pose,bob=b,**k); return X
def flakes(c,t,n=90,a=.95,sp=.13,seed=0):
    for i in range(n): k=(t*sp*(1+h01(i,4+seed))+h01(i,1+seed))%1; c.drawCircle(h01(i,2+seed)*W+sin(t*1.3+i)*40,k*(H+60)-30,4+6*h01(i,3+seed),F(0xFFFFFF,a))
def wbase(c,S,t,im='snowg',sk='winter'):
    sky(c,sk); lay(c,'cw',.25,-60,dx=-t*10,a=.9); lay(c,'hsnow',.45,20); wld(c); c.drawImage(IM(im),0,0,LIN)
def sea(c,t,y0=640,y1=850,eve=False,cols=None):
    a,b=cols or ((0x3F8FD0,0x7FD0EE) if not eve else (0x5A5AA8,0xE88A9A)); c.drawRect(skia.Rect.MakeLTRB(-400,y0,BW+400,y1),grad(y0,y1,(a,b))); c.drawLine(-400,y0,BW+400,y0,K(OL,4))
    for j in range(4):
        y=y0+22+j*j*13+j*12
        for i in range(17): x=((i*180+j*77+t*(14+8*j))%(BW+600))-300; c.drawPath(path(('M',x,y),('Q',x+24+j*6,y-8-j*2,x+48+j*12,y)),K(0xFFFFFF,3+j,.75))
def bbase(c,S,t,eve=False,front=None,su=(1500,170)):
    """beach: sky, sea, then front(c) in the sea, then sand"""
    sky(c,'sunset' if eve else 'hot'); wld(c,.12); sun(c,*(su if not eve else (1300,430))); c.restore(); lay(c,'cw',.25,-80,dx=-t*10,a=.6 if eve else .85); wld(c); sea(c,t,eve=eve)
    if front: front(c)
    c.drawImage(IM('sandeve' if eve else 'sand'),0,0,LIN)
def ring(c,x,y,s=1.,col=0xF2668B): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,118,32,col,6); [c.drawOval(skia.Rect.MakeLTRB(q-15,-12+abs(q)*-.03,q+15,12),F(0xFFFFFF)) for q in(-84,-42,0,42,84)]; c.restore()
def shades(c,C,t,talk,emo):
    for d in(-1,1): rr(c,8+d*24-21,-20,42,32,11,0x2A2230,4); c.drawLine(8+d*24-10,-10,8+d*24-2,-14,K(0xFFFFFF,4,.8))
    c.drawLine(4,-8,12,-8,K(OL,6))
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; sn,on,tw,th,wk,ti=map(T,('snow','one','two','three','wake','title'))
    if t<ti:
        cam(c,S.tr(t,[(0,(1200,480,1.)),(0,(1250,500,1.1),5),('L1-.1',(1250,420,1.6),.5),('snow',(1300,520,1.),1),('L2-.1',(1060,660,1.6),.4),('one',(1420,620,1.3),.4),('L3+1.2',(1420,700,1.7),1),('two',(1420,560,1.15),.4),('three',(1420,600,1.25),.4),('L6-.1',(1560,520,1.5),.5),('wake',(1420,640,1.7),.6),('L7-.1',(1420,680,1.9),.4)]),ww=GW)
        k=ease((t-sn-.4)/3.); wbase(c,S,t) if k>=1 else None
        if k<1: sky(c,'day'); sky(c,'winter',a=k) if k>0 else None; lay(c,'cw',.25,-60,dx=-t*10,a=.9); lay(c,'hwet',.45,20); (lay(c,'hsnow',.45,20,a=k) if k>0 else None); wld(c); c.drawImage(IM('glush'),0,0,LIN); (c.drawImage(IM('snowg'),0,0,LIN,skia.Paint(Alphaf=k)) if k>0 else None)
        px=S.tr(t,[(0,1100),(0,1250,3),('snow',900,1),('snow+1',1800,2.4),('one',1700,.8)]); puffat(c,S,t,px,S.tr(t,[(0,300),('one',520,.8)]),.9,[(0,'happy'),('snow','angry'),('snow+.8','laugh'),('one','happy'),('L3','surprised'),('L4+.5','shy'),('L5','happy'),('L6','laugh'),('wake+1','surprised')],arms='up' if sn<t<on else 'idle',look=(-.3,.4),face=-1 if t>on else 1,sq=.07*sin(t*22)*(sn<t<sn+1))
        if t>T('L1')-1.5 or 1: A(c,S,t,'mina',980,985,1.14,face=1,pose=[(0,'idle'),('snow','up'),('one','idle'),('L3','shrug'),('L5','up'),('wake','face')],emo=[(0,'happy'),('snow','laugh'),('one','happy'),('L3','surprised'),('L5','laugh'),('wake+1','surprised')],look=[(.5,-.7),(.6,-.1)][t>on]); A(c,S,t,'toby',1120,992,1.14,face=1,pose=[(0,'idle'),('snow+1','up'),('L2','up'),('one','idle'),('L4','face'),('L5','up'),('wake','face')],emo=[(0,'happy'),('snow','laugh'),('L3','surprised'),('L5','laugh'),('wake+1','surprised')],look=[(.5,-.7),(.6,-.1)][t>on])
        pop_=lambda a:back(clamp((t-a)/.5))
        if on<=t<tw: k=pop_(on+.1); c.save(); c.translate(1420,985-340*k); c.scale(k+.01,-(k+.01)); kulfi(c,0,0,.95,t,'surprised',0,shadow=False,scarf=True); c.restore()
        elif tw<=t<th: k=pop_(tw+.1); kulfi(c,1420,985,.8*k+.01,t,'happy',0,heads=5,rot=sin(t*2.4)*3)
        elif t>=th: k=pop_(th+.1); kulfi(c,1420,985,1.*k+.01,t,S.st(t,[(0,'closed' if 0 else 'happy'),('wake+1','surprised'),('L7','happy')]),S.talk('kulfi',t),look=(S.tr(t,[(0,0),('wake+.8',-1,.2),('wake+1.3',1,.2),('wake+1.9',0,.2)]),0),pose=S.st(t,[(0,'idle'),('L7','wave')])); stars(c,1420,760,clamp((t-th-.1)/1.),12,260)
        if wk<t<wk+1: [c.drawLine(1420+cos(a)*150,740+sin(a)*150,1420+cos(a)*200,740+sin(a)*200,K(0xFFE066,9)) for a in(-2.6,-2.1,-1.57,-1.05,-.5)]
        c.restore(); flakes(c,t,int(100*clamp((t-sn-.3)/1.5))) if t>sn else None
    else:
        q=t-ti; cam(c,(1500,560,1.)); bbase(c,S,t+50); c.restore(); k=max(0,1-q/.7); by=H*.93 if VERT else 1050
        kulfi(c,W/2,by+k*600,1.3,t,'happy' if q<4 else 'laugh',0,pose='wave',look=(.2,0),shades=q>3); case(c,W/2+250,by+10+k*600,1.3,-4); puff(c,W/2-420 if not VERT else 220,by-330,1.,t,'surprised' if q<3 else 'happy',0,look=(.5,.3)); char(c,'mina',W/2-560 if not VERT else 160,by+10+k*700,1.3,1,t,pose='up',emo='laugh'); char(c,'toby',W/2+560 if not VERT else W-150,by+12+k*700,1.3,-1,t,pose='up',emo='laugh')
        title(c,q-.5,TITLE[0],200,185,0xFFD23F,.06,36); title(c,q-1.,TITLE[1],350,112 if CL=='en' else 150,0xFFFFFF,.03,28)
    iris(c,t,S.dur)
def bubble(c,x,y,k,w=330,h=220,tail=1):
    c.save(); c.translate(x,y); z=max(.01,back(k)); c.scale(z,z); [circ(c,tail*a,b,r,0xFFFFFF,5) for a,b,r in((60,h*.5+34,16),(84,h*.5+66,10))]; P=[(cos(i*pi/5)*w*.42,sin(i*pi/5)*h*.38) for i in range(10)]; [c.drawCircle(a,b,h*.26+5,F(OL)) for a,b in P]; [c.drawCircle(a,b,h*.26,F(0xFFFFFF)) for a,b in P]; c.drawOval(skia.Rect.MakeLTRB(-w*.45,-h*.42,w*.45,h*.42),F(0xFFFFFF))
def rduck(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',-50,-34),('Q',-30,-30,-10,-36),('L',28,-36),('Q',42,0,0,2),('Q',-44,2,-50,-34),close=True),0xFFD23F,5); circ(c,20,-56,25,0xFFD23F,5); shp(c,path(('M',40,-62),('L',64,-56),('L',40,-48),close=True),0xF08A3C,4); c.drawCircle(26,-62,4,F(OL)); c.restore()
def mtub(c,x,y,s,t,face=True):
    """the mayor in his bath, small enough for a thought bubble"""
    c.save(); c.translate(x,y); c.scale(s,s); char(c,'mayor',0,60,1.,1,t,cap=True,pose='up',emo='laugh',talk=.6,shadow=False); shp(c,path(('M',-190,-110),('L',190,-110),('Q',190,40,110,44),('L',-110,44),('Q',-190,40,-190,-110),close=True),0xFFFFFF,8); c.drawLine(-200,-110,200,-110,K(OL,26)); c.drawLine(-200,-110,200,-110,K(0xEAF0FA,15)); [circ(c,a,-126-abs(a)%30,26,0xE6F6FF,4) for a in(-150,-110,120,160)]; rduck(c,96,-112,.9); c.restore()
def s02(c,S,t):
    T=S.T; bn,cl,wh=T('been'),T('clip'),T('why'); kx=1300
    cam(c,S.tr(t,[(0,(1180,620,1.25)),('L1-.1',(1310,660,1.6),.5),('L2-.1',(1080,680,1.8),0),('L3-.1',(1310,660,1.8),0),('L4-.1',(1180,520,1.6),.4),('L5-.1',(1310,640,1.6),.4),('been',(1370,540,1.2),.6),('clip',(1560,640,1.35),0),('L8-.1',(1380,640,1.6),.4),('L9-.1',(1640,620,1.8),0),('L10-.1',(1340,560,1.3),0),('L11-.1',(1640,620,1.9),0),('L12-.1',(1100,680,1.8),0),('L13-.1',(1290,660,1.6),.4),('E13+.2',(1100,680,2.1),.3),('why',(1160,640,1.4),0),('L15-.1',(1320,560,1.35),.5),('L16-.1',(1180,500,1.6),.5)]),ww=GW); wbase(c,S,t)
    case(c,1440,1000,1.); Ku(c,S,t,kx,985,1.,[(0,'happy'),('L4','surprised'),('L5','happy'),('L8','happy'),('L11','surprised'),('L13','happy'),('L15','happy')],[(0,'idle'),('L1','wave'),('E1-1','point'),('L3','hips'),('L5','shrug'),('L6','idle'),('L8','wave'),('L10','idle'),('L13','point'),('L15','idle')],face=1 if not T('L12')<t<wh else -1,look=(-.6,0) if t<cl else (.5,0))
    A(c,S,t,'mina',920,985,1.14,face=1,pose=[(0,'face'),('L1','idle'),('L14','open')],emo=[(0,'surprised'),('L3','happy'),('L4','sad'),('L6','happy'),('E13','laugh'),('L14','happy')]); A(c,S,t,'toby',1080,992,1.14,face=1,pose=[(0,'idle'),('L2','open'),('E2','idle'),('L9','face'),('L10','idle'),('L12','open'),('E13','face')],emo=[(0,'surprised'),('L1','happy'),('L2','sad'),('L3','happy'),('L9','laugh'),('L12','happy'),('E13-.6','surprised'),('why','happy')],look=(.6,0) if not T('E13')-.4<t<wh else (.1,.6))
    puffat(c,S,t,S.tr(t,[(0,1120),('clip',980,1),('why',1130,.6)]),430,.8,[(0,'happy'),('L4','scared'),('L5','surprised'),('L6','sad'),('L8','happy'),('L15','surprised'),('L16','angry')],look=(.5,.4))
    if t>cl-.3: A(c,S,t,'mayor',[('clip-.3',2100),('clip-.3',1640,1.3)],985,1.18,face=-1,pose=[(0,'idle'),('L7','open'),('E7','hips'),('L9','shrug'),('E9','face'),('L11','up'),('L12','face'),('why','hips')],emo=[(0,'happy'),('L9','surprised'),('L11','scared'),('L12','shy')])
    if bn<=t<cl:
        d=(T('E6')-T('L6'))/3; i=min(2,max(0,int((t-T('L6'))/d))); u=t-T('L6')-i*d; bubble(c,1560,400,(t-bn)/.4 if i==0 else .6+u/.3*.4,380,250,-1)
        if i==0: c.save(); c.clipRect(skia.Rect.MakeLTRB(-170,-90,170,92)); [c.drawLine(-180,-70+j*40,180,-70+j*40,K(0xBFE6B8,41)) for j in range(5)]; w=path(('M',-190,60),('C',-90,-30,-40,110,40,30),('S' if 0 else 'C',90,-20,140,10,200,-50)); c.drawPath(w,K(0x5FB0D8,74)); c.drawPath(w,K(0x9BDDF5,50)); c.translate(0,24); c.scale(.95,.95); kface(c,t,'happy',.4*abs(sin(t*8))); c.restore()
        elif i==1: ell(c,0,38,130,44,0x7FC8EE,5); c.save(); c.translate(0,34); c.scale(.7,.5); kface(c,t,'laugh',.4*abs(sin(t*8))); c.restore(); [c.drawLine(q,-80,q-10,-50,K(0x7FC8EE,6)) for q in(-90,-30,40,100)]
        else: rr(c,-72,-30,144,110,34,0xFFFFFF,6); c.drawPath(path(('M',72,0),('Q',124,10,70,58)),K(OL,18)); c.drawPath(path(('M',72,0),('Q',124,10,70,58)),K(0xFFFFFF,8)); ell(c,0,-28,70,16,0xC98A4A,5); c.save(); c.translate(0,24); c.scale(.8,.8); kface(c,t,'happy',.4*abs(sin(t*8))); c.restore(); [c.drawPath(path(('M',q,-56),('Q',q+14,-76,q,-96)),K(0xC9D8F2,7)) for q in(-28,0,28)]
        c.restore()
    if T('L10')-.1<=t<T('L11')-.1: bubble(c,1130 if not VERT else 1240,330,(t-T('L10'))/.4,420,300); c.translate(0,70); mtub(c,0,30,.74,t); c.restore()
    if T('L15')-.1<=t<T('L16')-.1: bubble(c,1560,400,(t-T('L15'))/.4,380,250,-1); c.save(); c.scale(.36,.36); gwave(c,0,170,1.,t,'happy',0); c.restore(); c.restore()
    c.restore(); flakes(c,t,40,.9); iris(c,t,S.dur)
def gwave(c,x,y,s,t,emo='happy',talk=0.,look=(0,.2),eve=False):
    """Kulfi's grandmother, a big old wave. y: water level"""
    a,b=(0x3F8FD0,0x6FC4EE) if not eve else (0x5A62B8,0x8A8AD8); c.save(); c.translate(x,y+sin(t*1.4)*10); c.scale(s,s); w=sin(t*1.8)*14
    p=path(('M',-420,120),('C',-330,60,-310,-120,-240,-250),('C',-180,-380,40,-440,190,-360),('C',300,-300,330,-190,262,-150),('C',250,-210,200,-232,176,-200),('C',230,-120,240,40,420,120),close=True); shp(c,p,a,8); c.save(); c.clipPath(p,True); c.drawPath(path(('M',-300,140),('C',-220,20,-220,-140,-150,-240),('C',-90,-330,60,-340,150,-270),('C',180,-100,180,40,300,140),close=True),F(b)); [c.drawPath(path(('M',-330+i*40,130),('C',-250+i*36,40,-250+i*30,-120,-170+i*30,-260+i*8)),K(0xFFFFFF,7,.4)) for i in range(3)]; c.restore()
    for i,(q,r_,z) in enumerate(((-236,-262,40),(-180,-330,48),(-100,-384,54),(-10,-408,58),(80,-398,56),(168,-364,52),(240,-300,46),(276,-226,38),(262,-168,28))): circ(c,q+w*.3,r_+sin(t*2+i)*5,z,0xFFFFFF,6,0x4A6FA8)
    for i,(q,r_,z) in enumerate(((-180,-330,48),(-100,-384,54),(-10,-408,58),(80,-398,56),(168,-364,52),(240,-300,46))): c.drawCircle(q+w*.3,r_+sin(t*2+i)*5,z-6,F(0xFFFFFF))
    c.save(); c.translate(-10,-170); c.scale(1.9,1.9); eyes(c,0,-8,32,17,22,emo,t,1,look,ic=0x2A3A6A,brow=0xFFFFFF,bw=9); [c.drawOval(skia.Rect.MakeLTRB(d*58-15,16,d*58+15,34),F(0xFF8FB8,.6)) for d in(-1,1)]; mouth(c,0,34,20,talk,emo,teeth=False); [circ(c,d*88,24+4*sin(t*3+d),9,0xFFF6E0,4) for d in(-1,1)]; c.restore()
    [circ(c,-150+i*52,64+26*(1-((i-3)/3.)**2),17,0xFFF6F0,5) for i in range(7)]; c.restore()
def s03(c,S,t):
    T=S.T; p1,p2,ro,p3,va,ma,go=map(T,('p1','p2','roll','p3','van','mayor','go')); vx=S.tr(t,[('van',3000),('van',1560,2.2),('go+.4',1560),('go+.4',3000,4.6)]) if t>=va else 9999; mv=1. if va<t<va+2.2 or t>go+.4 else .15
    cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1250,560,1.1),6),('L1-.1',(1160,540,1.35),.6),('p1',(1300,560,1.15),.4),('p2',(1300,600,1.3),.4),('L4-.1',(1300,700,1.8),.4),('roll',(1500,560,1.05),.4),('p3',(1200,580,1.25),.3),('van',(1500,560,1.),.6),('L6-.1',(1780,690,1.7),.4),('L7-.1',(1500,580,1.1),1),('L8-.1',(1780,690,1.7),.3),('L9-.1',(1410,690,1.8),.4),('mayor',(1000,600,1.1),.4),('L10-.1',(640,620,1.6),.4),('L11-.1',(1560,640,1.4),.5),('go',(1560,580,1.),.6)]),ww=GW); wbase(c,S,t)
    inside=t>T('L9')-.4; aboard=t>T('L11')-.3
    if t>=va: van(c,S,t,vx,985,1.,mv,{'mina':'laugh','toby':'laugh','mayor':'happy'},'laugh',who=('mayor' if aboard else None,'mina' if aboard else None,'toby' if aboard else None,'rosa'),k=inside)
    if t<p1: Ku(c,S,t,1300,985,1.,'happy',look=(-.4,-.4)); case(c,1440,1000,1.)
    elif t<p2:
        q=t-T('L2')-.6; fall=ease((t-T('E2')-1.)/.6); Ku(c,S,t,1300,985,1.,'happy' if fall<.1 else 'surprised','up' if fall<.5 else 'shrug',hat=fall>.6)
        for i in range(6):
            k=clamp((t-p1-.3-i*.16)/.25)
            if k>0: a=sin(t*2.2)*2.5*(i+1); x=1300+sin(math.radians(a))*i*90; umb(c,lerp(x,820+i*190,fall),lerp(985-262-i*96,1000,fall)-260*sin(fall*pi)*(.5+.1*i),.95*k,PC[i],a*(1-fall)+fall*(110+i*47))
        case(c,1440,1000,1.) if fall<.5 else None
    elif t<p3:
        x=S.tr(t,[('p2',1300),('roll',2700,3.2)]); c.save(); c.translate(x,985); c.rotate(-4*(t>ro)); [circ(c,q,-14,16,0x3A3A48,5) for q in(-80,80)]; rr(c,-120,-400,240,376,22,0xDFF1F7,7); c.drawLine(-117,-270,117,-270,K(OL,6)); [rr(c,-100,b,14,h_,6,0xB8C4CE,4) for b,h_ in((-380,70),(-250,110))]
        rr(c,-34,-226,130,130,12,0x9FD8F0,5); c.save(); c.clipRect(skia.Rect.MakeXYWH(-31,-223,124,124)); c.translate(30,-146); c.scale(.72,.72); ell(c,0,0,82,74,SN,6,0x5A6FA8); kface(c,t,'surprised' if t<T('L4') or t>ro else 'happy',S.talk('kulfi',t),(sin(t*2)*.8,0)); c.restore(); rr(c,60,-150 if 0 else -132,40,26,4,0xFFE066,4); c.drawCircle(74,-122,2.6,F(OL)); c.drawCircle(86,-122,2.6,F(OL)); c.drawPath(path(('M',74,-114),('Q',80,-109,86,-114)),K(OL,2.5)); pothat(c,0,-400,1.,-5); c.restore()
        if t>ro: [c.drawLine(x-170-i*20,700+i*70,x-300-i*30,700+i*70,K(0x9FB8DC,8)) for i in range(4)]
    elif not inside: Ku(c,S,t,1300 if t<va else 1240,985,1.,[(0,'happy'),('van+1','surprised'),('L9','happy')],[(0,'shrug'),('van','idle')],look=(.4,0) if t>va else (0,0)); case(c,1150,1006,1.)
    hide=p3+.3<t<va+.4
    if not aboard: A(c,S,t,'mina',[(0,920),('roll+.3',1100,.6)],990,1.14,face=1 if not hide else -1,pose='face' if hide else [(0,'idle'),('p1','reach'),('p2','idle'),('van+1','up')],emo='closed' if hide else [(0,'happy'),('L2+2','surprised'),('L4','laugh'),('roll','surprised'),('van','laugh')]); A(c,S,t,'toby',[(0,1070),('roll+.1',2500,2.6),('p3',980)] if t<p3 else 960,996,1.14,face=1 if not hide else -1,pose='face' if hide else [(0,'idle'),('p1','up'),('p2','idle'),('roll','reach'),('van+1','up')],emo='closed' if hide else [(0,'happy'),('roll','scared'),('p3','happy'),('van','laugh')])
    puffat(c,S,t,S.tr(t,[(0,1120),('p1',1080,.5),('roll+.2',1900,1.6),('p3',1120,.1),('van+.5',1050,1),('L11',1560,1),('go+.5',1560),('go+.5',2700,4.8)]),S.tr(t,[(0,440),('L11',330,1)]),.8,[(0,'happy'),('L2+2.2','surprised'),('L3','happy'),('roll','scared'),('p3','angry'),('van','surprised'),('L7','happy'),('go','laugh')],look=(.4,.4),arms='face' if hide else 'idle')
    if ma<=t<T('L11')-.3: A(c,S,t,'mayor',[('mayor',160),('mayor',600,1.3)],985,1.18,face=1,pose=[(0,'hips')],emo='happy'); mx=S.tr(t,[('mayor',160),('mayor',600,1.3)]); ring(c,mx,840,1.25)
    if p3<t<va: [c.drawLine(1500+cos(a)*150,-0+sin(a)*150,1500+cos(a)*190,sin(a)*190,K(0xFFE066,9)) for a in(.6,1.1,1.6,2.1,2.6)]
    c.restore(); flakes(c,t,30,.9); iris(c,t,S.dur)
def cactus(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); [ (c.drawPath(p,K(OL,54)),c.drawPath(p,K(0x5FAE6B,42))) for p in(path(('M',0,-20),('L',0,-220)),path(('M',0,-90),('L',-70,-100),('L',-70,-160)),path(('M',0,-120),('L',66,-130),('L',66,-200)))]; [c.drawLine(q,b,q,b-14,K(0xD6F0C0,4)) for q,b in((-8,-60),(8,-110),(-6,-160),(8,-200),(-70,-130),(66,-170))]; [c.drawCircle(a,-246,9,F(0xF2668B)) for a in(-10,2,12)]; c.restore()
def camel(c,x,y,s,t,emo='happy',look=(-.6,-.2)):
    c.save(); c.translate(x,y); c.scale(s,s); C=0xD9A866; c.drawOval(skia.Rect.MakeLTRB(-190,-12,190,14),F(0x1A1030,.2))
    for q in(-110,-70,80,120): limb(c,[(q,-170),(q+4,-12)],26,mix(C,0x5A3A2A,.12 if q in(-70,120) else .0)); ell(c,q+0,-10,24,12,0x8A6238,4)
    p=path(('M',-150,-160),('C',-190,-250,-130,-290,-96,-290),('C',-80,-370,-20,-370,-6,-290),('C',10,-370,76,-370,90,-286),('C',170,-280,180,-190,140,-150),('Q',0,-110,-150,-160),close=True); limbq(c,(-130,-230),(-230,-190),(-220,-360),44,C,12); shp(c,p,C,7); c.save(); c.clipPath(p,True); rr(c,-70,-300,130,110,8,0xE5484D,5); [c.drawLine(-70,-280+i*26,60,-280+i*26,K((0xFFC928,0x5FB0D8,0xFFC928)[i],9)) for i in range(3)]; c.restore()
    c.save(); c.translate(-236,-386+sin(t*1.5)*4); ell(c,0,0,54,46,C,6); ell(c,-40,18,40,30,mix(C,0xFFFFFF,.35),5); [ell(c,d*22+22,-44,11,16,C,4) for d in(-1,1)]; eyes(c,-2,-10,18,12,14,emo,t,2,look,bw=0); [c.drawPath(path(('M',-16+q,-26),('L',-22+q,-36)),K(OL,4)) for q in(0,36)]; c.drawPath(path(('M',-60,24),('Q',-40,42 if emo=='laugh' or emo=='happy' else 30,-20+sin(t*5)*5,28)),K(OL,6)); [c.drawCircle(q,12,3,F(OL)) for q in(-52,-36)]; circ(c,8,-48,14,0x9A6A3A,4); c.restore(); c.drawPath(path(('M',150,-220),('Q',196,-180,184,-120+sin(t*3)*8)),K(OL,13)); c.drawPath(path(('M',150,-220),('Q',196,-180,184,-120+sin(t*3)*8)),K(C,6)); c.restore()
def road(c,S,t,b,off,sk='day'):
    """b: 0 snow, 1 grass, 2 gold; off: how far we have driven"""
    k=lambda q:clamp(b-q); g=mix(mix(0xEFF5FF,0x8CD06F,k(0)),0xF0CE84,k(1)); g2=mix(mix(0xDCE8FA,0x74BF63,k(0)),0xE3B868,k(1))
    if sk=='night': sky(c,'night'); wld(c,.1); glow(c,1500,190,260,0xFFF3C4,.45); c.drawCircle(1500,190,72,F(0xFFF3C4)); c.restore(); g,g2=mix(g,0x2A3A7C,.55),mix(g2,0x2A3A7C,.55)
    else: sky(c,'winter'); sky(c,'day',a=k(0)) if k(0)>0 else None; sky(c,'hot',a=k(1)) if k(1)>0 else None; wld(c,.1); sun(c,1500,160); c.restore()
    lay(c,'cw' if sk!='night' else 'cn',.2,-60 if sk!='night' else -200,dx=-off*.06,a=.9 if sk!='night' else .6); wld(c); x0=-off*.35
    p=skia.Path(); p.moveTo(-200,1100); [p.lineTo(x,700+44*sin((x-x0)*.004)+22*sin((x-x0)*.011)) for x in range(-200,2300,24)]; p.lineTo(2300,1100); p.close(); c.drawPath(p,F(g2)); c.drawPath(p,K(mix(g2,OL,.4),4))
    c.drawRect(skia.Rect.MakeLTRB(-200,810,2300,2600),F(g)); c.drawLine(-200,810,2300,810,K(OL,5))
    for i in range(-1,8):
        j=math.floor(off/340)+i; x=j*340-off+200*h01(j&1023,7); q=h01(j&1023,9)
        if b<.6: c.save(); c.translate(x,816); [shp(c,poly([(-70+m*14,-40-m*50),(0,-130-m*50),(70-m*14,-40-m*50)]),0x4E8A76,5) for m in range(3)]; [c.drawPath(poly([(-34+m*8,-85-m*50),(0,-128-m*50),(34-m*8,-85-m*50)]),F(0xFFFFFF)) for m in range(3)]; rr(c,-10,-42,20,44,3,0x8A5A3A,4); c.restore()
        elif b<1.55: c.save(); c.translate(x,816); z=1.1+.5*q; c.scale(z,z); rr(c,-10,-70,20,74,4,0x9A6A48,4); [circ(c,a,e,r,0x4E9A66,4) for a,e,r in((-28,-80,30),(28,-80,30),(0,-112,36))]; [c.drawCircle(a,e,r,F(0x4E9A66)) for a,e,r in((-26,-82,26),(26,-82,26),(0,-94,32))]; c.restore()
        elif q<.6: cactus(c,x,816,.8+q*.5)
        else: ell(c,x,812,90,34,0xD9A866,5)
    rd=mix(0x8E93A8,0xC9A878,k(1)); rd=mix(rd,0x20285C,.5) if sk=='night' else rd; c.drawRect(skia.Rect.MakeLTRB(-200,900,2300,1060),F(rd)); [c.drawLine(-200,y,2300,y,K(OL,5)) for y in(900,1060)]
    for i in range(14): x=((i*180-off*1.)%2520)-300; c.drawLine(x,980,x+90,980,K(0xFFF6E0,10,.8))
def s04(c,S,t):
    T=S.T; ca,ni=T('camel'),T('night'); sp=520
    if t<ni:
        b=S.tr(t,[(0,0),('L0+1.5',1,2.4),('E0-1.2',2,2.4)]); stop_=ca+1.6; off=sp*min(t,stop_)-(0)+(sp*max(0,t-T('E4')-.6)); go=t<stop_ or t>T('E4')+.6; zz=lambda n:(1290,650,1.75) if n=='r' else (1150,650,1.8)
        cam(c,S.tr(t,[(0,(960,540,1.)),(0,(960,560,1.06),6),('L1-.1',(1080,740,2.),.4),('L2-.1',(1230,740,2.),.4),('camel',(960,560,1.),.5),('L3-.1',(1100,680,1.4),.8),('L4-.1',(1560,640,1.5),.7),('L5-.1',(660,740,2.),0),('L6-.1',(1230,740,2.),.4)]),2*go,t,ww=1920); road(c,S,t,b,off)
        if t>ca-1.4: cx=1730-(sp*(min(t,stop_)-stop_))-(sp*max(0,t-T('E4')-.6)); camel(c,cx,1040,1.05,t,'happy' if t>T('E3')-.6 else 'surprised')
        van(c,S,t,1000,1040,1.,1. if go else .1,{'toby':[(0,'laugh'),('L1','sad'),('camel','surprised'),('L4','laugh')],'mina':[(0,'laugh'),('camel','surprised'),('L4','laugh')],'rosa':[(0,'happy'),('L6','angry')],'mayor':[(0,'happy'),('L5','sad')]},S.st(t,[(0,'laugh'),('camel','happy')])); puffat(c,S,t,540+sin(t*1.2)*40,330+sin(t*2)*20,.75,[(0,'happy'),('camel','surprised'),('L4','laugh')],look=(.5,.3),arms='up' if go else 'idle'); notes(c,800,560,t,4) if go else None; c.restore(); flakes(c,t,int(70*clamp(1-b)),.9)
    else:
        cam(c,S.tr(t,[(ni,(960,520,1.)),(ni,(960,560,1.1),6),('L8-.4',(780,640,1.6),1.2),('L10-.1',(700,620,1.9),.6),('L11-.1',(840,660,1.8),.6),('L14-.1',(700,620,1.9),.5),('L15-.1',(840,660,1.8),.5),('E15+.2',(860,560,1.2),2.)]),ww=1920); road(c,S,t,2,4000,'night'); c.saveLayer(None,NIGHT); van(c,S,t,1000,1040,1.,0,{n:'closed' for n in('mina','toby','mayor','rosa')},S.st(t,[(0,'happy'),('L13','happy')])); camel(c,1760,1050,.9,t,'closed')
        puffat(c,S,t,S.tr(t,[(0,520),('L8-1',545,1)]),S.tr(t,[(0,560),('L8-1',670,1)]),.78,[(0,'closed'),('L8-1','sad'),('L11','surprised'),('L12','happy'),('L14','shy'),('L15','happy')],look=(.7,-.1)); [text(c,'z',xx+k*30,yy-k*70,int(26+k*26),0xFFFFFF,7,0x5A4A8A) for xx,yy in((1060,690),(1210,680)) for k in((t*.35+xx*.01)%1,)]; c.restore(); c.restore()
        if t>T('E15'): 
            for i in range(16): k=clamp((t-T('E15')-i*.1)/.8); x,y=h01(i,31)*W,h01(i,32)*H*.36; z=8*k*(1+.4*sin(t*4+i)); c.drawPath(poly([(x,y-z*1.6),(x+z*.4,y-z*.4),(x+z*1.6,y),(x+z*.4,y+z*.4),(x,y+z*1.6),(x-z*.4,y+z*.4),(x-z*1.6,y),(x-z*.4,y-z*.4)]),F(0xFFF3B0)) if k>0 else None
    iris(c,t,S.dur)
def topbase(c,S,t):
    """the last hill, with the sea waiting on the far side"""
    sky(c,'hot'); wld(c,.12); sun(c,1200,150); c.restore(); lay(c,'cw',.25,-80,dx=-t*8,a=.7); wld(c); sea(c,t,600,1100); c.drawPath(path(('M',2050,1100),('Q',2300,800,2700,790),('L',2700,1100),close=True),F(SAND)); [palm(c,x,840,.5,t,l) for x,l in((2380,.1),(2470,-.12))]
    d=path(('M',-300,1000),('L',-300,560),('C',200,500,500,600,900,540),('C',1250,490,1450,560,1900,900),('L',1900,1100),close=True); c.drawPath(d,F(0xE3B868)); c.drawPath(d,K(OL,5)); [c.drawPath(path(('M',q,620+(q%7)*9),('Q',q+60,604+(q%7)*9,q+130,624+(q%7)*9)),K(0xCFA050,5)) for q in range(-80,1300,190)]
    p=path(('M',-300,822),('L',1500,822),('C',1800,830,2000,960,2300,1300),('L',2300,2600),('L',-300,2600),close=True); c.drawPath(p,F(0xF0CE84)); c.drawPath(p,K(OL,6)); c.drawPath(path(('M',-300,900),('L',1480,900),('C',1720,912,1880,1040,2100,1300),('L',1900,1400),('C',1720,1130,1600,1062,1440,1060),('L',-300,1060),close=True),F(0xC9A878)); [c.drawLine(x,980,x+90,980,K(0xFFF6E0,10,.8)) for x in range(-200,1400,180)]; cactus(c,180,830,1.); cactus(c,1330,826,.7)
def s05(c,S,t):
    T=S.T; ck,bl,se,pu,wh,sp=map(T,('clunk','blow','sea','push','whee','splat')); sm=S.tr(t,[(0,1.),('clunk',1.),('L3',.8,2),('sea',.66,6),('push',.6,3)])
    if t<wh:
        vx=S.tr(t,[(0,-300),(0,700,ck)]) if t<ck else S.tr(t,[('push+.4',700),('push+1',1440,2.6)]); mv=1 if t<ck else (.7 if t>pu+1 else 0)
        cam(c,S.tr(t,[(0,(770,560,1.25)),('clunk',(800,600,1.3),.3),('L1-.1',(960,720,1.8),.5),('L2-.1',(620,560,1.4),.4),('L3-.1',(560,740,1.7),.4),('L4-.1',(540,750,2.0),.4),('L5-.1',(1070,660,1.7),0),('L6-.1',(1080,660,1.6),.4),('sea',(1700,560,1.),1.6),('L8-.1',(560,750,1.9),0),('L9-.1',(1100,640,1.4),.5),('push',(1000,600,1.05),.5)]),8*(ck<t<ck+.7),t,ww=2300); topbase(c,S,t); out=t>T('L1')-1.2
        van(c,S,t,vx,1040,1.,mv,{'rosa':[(0,'happy'),('clunk','surprised'),('L1','sad'),('L9','happy')],'mayor':'surprised'},S.st(t,[(0,'happy'),('clunk','surprised'),('L4','happy')]),who=(None if out else 'mayor',None if out else 'mina',None if out else 'toby','rosa'),cold=t<ck,ks=.5*sm)
        if ck<t<pu: [c.drawCircle(vx+392+sin(t*2+i)*16,880-((t*.7+i*.2)%1)*230,14+26*((t*.7+i*.2)%1),F(0xFFFFFF,round(.75*(1-((t*.7+i*.2)%1)),2))) for i in range(5)]
        if out:
            pz=t>pu+.2; A(c,S,t,'mina',[('L1-1.2',820),('L1-1',1190,1.4),('push',vx-640 if 0 else 230,1.)] if t<pu+1 else vx-500,1075,1.12,face=1,walk=(t*9 if t>pu+1 else None) if t>pu+1 else None,pose=[(0,'idle'),('blow','face'),('L3','idle'),('L6','pointup'),('sea','up'),('L9','up'),('push+.3','reach')],emo=[(0,'surprised'),('L6','happy'),('sea','laugh'),('push+.3','angry')]) if t<pu+1 else char(c,'mina',vx-490,1075,1.12,1,t,walk=t*9,pose='reach',emo='angry')
            if t<pu+1: A(c,S,t,'toby',[('L1-1.2',820),('L1-1',320,1.),('sea-.5',1330,1.6),('push',130,1.)],1080,1.12,face=1,pose=[(0,'idle'),('blow','face'),('L3','face'),('sea','up'),('push+.3','reach')],emo=[(0,'surprised'),('L3','scared'),('sea','laugh'),('push+.3','angry')]); A(c,S,t,'mayor',[('L1-1.2',640),('L1-1',1080,1.6),('push',-10,1.2)],1068,1.18,face=[(0,-1),('L6+.6',1)],pose=[(0,'hips'),('blow','face'),('L5','up'),('L6','shrug'),('sea','face'),('push+.3','reach')],emo=[(0,'surprised'),('L5','scared'),('sea','surprised'),('L9','happy'),('push+.3','angry')])
            else: char(c,'toby',vx-600,1082,1.12,1,t+1,walk=t*9+2,pose='reach',emo='scared'); char(c,'mayor',vx-730,1070,1.18,1,t,walk=t*8,pose='reach',emo='angry')
        puffat(c,S,t,S.tr(t,[(0,-500),(0,500,ck),('L2',560,.4),('sea-.6',900,1),('push',120,.8),('push+1',880,2.4)]),S.tr(t,[(0,330),('L2',560,.4),('sea-.6',400,1),('push',640,.8)]),.8,[(0,'happy'),('clunk','surprised'),('L2','angry'),('blow','angry'),('L3','sad'),('sea','surprised'),('L8','happy'),('push','angry')],look=(.5,.3),talk_=0) if 0 else puffat(c,S,t,S.tr(t,[(0,-500),(0,500,ck),('L2',400,.4),('sea-.6',900,1),('push',120,.8),('push+1',880,2.4)]),S.tr(t,[(0,330),('L2',620,.4),('sea-.6',400,1),('push',640,.8)]),.8,[(0,'happy'),('clunk','surprised'),('L2','angry'),('L3','sad'),('sea','surprised'),('L8','happy'),('push','angry')],look=(.5,.3))
        if bl<t<T('L3'): [c.drawPath(path(('M',480+((t*600+i*80)%260),650+i*40),('Q',520+((t*600+i*80)%260),630+i*40,560+((t*600+i*80)%260),650+i*40)),K(0xFFFFFF,8,.9)) for i in range(5)]
        if ck<t<ck+1.6: ltitle(c,HOT,vx+330,430,120,0xFFE066,back((t-ck)/.25),26,8)
        c.restore()
    elif t<sp:
        off=(t-wh)*1500; cam(c,(960,560,1.05),7,t,ww=1920); sky(c,'hot'); wld(c,.12); sun(c,1200,150); c.restore(); lay(c,'cw',.25,-80,dx=-t*300,a=.8); wld(c); c.save(); c.translate(960,540); c.rotate(13); c.translate(-960,-540); c.drawRect(skia.Rect.MakeLTRB(-900,620,2900,1100),grad(620,860,(0x3F8FD0,0x7FD0EE))); c.drawRect(skia.Rect.MakeLTRB(-900,840,2900,2800),F(0xF0CE84)); c.drawLine(-900,840,2900,840,K(OL,6)); c.drawRect(skia.Rect.MakeLTRB(-900,920,2900,1070),F(0xC9A878))
        for i in range(12): x=((i*330-off)%3960)-800; (cactus(c,x,846,.8+.3*h01(i,3)) if i%2 else palm(c,x,860,.7,t,.1)); c.drawLine(x*1.,990,x+120,990,K(0xFFF6E0,10,.8))
        j=abs(sin(t*5))*36; van(c,S,t,940,1050-j,1.,1.,{'mina':'laugh','toby':'scared','mayor':'scared','rosa':[(0,'surprised'),('L11','angry')]},'laugh',cold=False,ks=.32,rot=sin(t*5)*3); puff(c,330+sin(t*3)*30,430,.8,t,'scared',0,arms='up',look=(.6,.3)); [c.drawLine(300-i*60,500+i*110,60-i*60,500+i*110,K(0xFFFFFF,9,.8)) for i in range(5)]
        ltitle(c,WHEE,1000,300,130,0xFFFFFF,1+.05*sin(t*14),28,-6) if t<T('L10') or t>T('E11') else None; c.restore(); c.restore()
    else:
        q=t-sp; cam(c,(1300,560,1.05),16*max(0,1-abs(q-.5)/.4),t,ww=BW); bbase(c,S,t); k=min(1,q/.45); x=lerp(300,1300,k); van(c,S,t,x,1010-300*sin(k*pi)*(k<1)+0,1.,0,{'mina':'laugh','toby':'surprised','mayor':'surprised'},'laugh',cold=False,ks=.32,rot=0 if k<1 else 6*sin((q-.45)*12)*math.exp(-(q-.45)*3))
        if q>.4: [c.drawCircle(1300+(h01(i,3)-.5)*1000*(1+(q-.4)),1000-abs(h01(i,4))*420*sin(clamp((q-.4)/1.3)*pi),14*(1-clamp((q-.4)/1.4))+.1,F(SAND)) for i in range(50)]; hk=ease((q-1.)/.5); c.save(); c.drawCircle(1620,760-0,0.1,F(0xffffff)); c.restore()
        if q>1.2: [ (lambda y:circ(c,1180+i*140,y,18,0x8A5A3A,4))(lerp(100,640 if 0 else 610,min(1,(q-1.2-i*.2)/.35)) if q>1.2+i*.2 else -500) for i in range(2)] if 0 else None
        puff(c,S.tr(t,[('splat',-100),('splat',820,1.3)]),430,.8,t,'surprised' if q<2 else 'laugh',0,look=(.5,.3)); c.restore()
    iris(c,t,S.dur)
def castle(c,x,y,s,k=1.):
    c.save(); c.translate(x,y); c.scale(s,s*max(.01,k)); [ (rr(c,a-w/2,-h,w,h,4,SAND if 0 else 0xEFCB85,5),[c.drawRect(skia.Rect.MakeXYWH(a-w/2+i*w/5,-h-16,w/5,18),F(0xEFCB85)) for i in(0,2,4)],[c.drawRect(skia.Rect.MakeXYWH(a-w/2+i*w/5,-h-16,w/5,18),K(OL,4)) for i in(0,2,4)]) for a,w,h in((0,200,120),(-110,80,190),(110,80,190),(0,90,250))]; rr(c,-24,-70,48,70,24,0x8A6238,4); c.drawLine(0,-262,0,-330,K(OL,7)); shp(c,poly([(2,-330),(52,-312),(2,-294)]),0xF2668B,4); [c.drawCircle(a,b,6,F(0xF2A0C0)) for a,b in((-110,-150),(110,-150),(0,-190))]; c.restore()
def ball(c,x,y,r,a): c.save(); c.translate(x,y); c.rotate(a); circ(c,0,0,r,0xFFFFFF,6); [c.drawPath(path(('M',0,0),('L',cos(i*pi/3)*r,sin(i*pi/3)*r),('Q',cos(i*pi/3+pi/6)*r*1.15,sin(i*pi/3+pi/6)*r*1.15,cos(i*pi/3+pi/3)*r,sin(i*pi/3+pi/3)*r),close=True),F(PC[i])) for i in(0,2,4)]; c.drawCircle(0,0,r,K(OL,6)); c.restore()
def hump(c,x,y,w,h,col=0x6FC4EE): p=path(('M',x-w,y+60),('C',x-w*.5,y+40,x-w*.45,y-h,x,y-h),('C',x+w*.45,y-h,x+w*.5,y+40,x+w,y+60),close=True); shp(c,p,col,7,0x2F5FA0); c.drawPath(path(('M',x-w*.36,y-h*.62),('Q',x-w*.24,y-h*.95,x+w*.02,y-h*.94)),K(0xFFFFFF,14,.9))
def s06(c,S,t):
    T=S.T; li,fr,so,en=map(T,('list','friend','song','end')); n=6; A6=(en-so)/n; ph=int((t-so)/A6) if so<=t<en else -1; u=t-so-max(0,ph)*A6; B=lambda i:26*abs(sin(t*7+i)); XH['mayor']=shades
    if t<so or ph==0:
        z=.5; cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1240,720,1.6),2),('L1-.1',(1240,700,1.4),.6),('list',(1240,740,1.7),.5),('friend',(1330,700,1.5),.5),('L4-.1',(1620,640,1.5),.4),('L5-.1',(1280,740,1.8),.4),('L6-.1',(1120,600,1.6),.4),('L7-.1',(1240,680,1.6),.4),('song',(1300,560,1.),.7)]),ww=BW); bbase(c,S,t); van(c,S,t,2080,960,.8,0,{},who=(None,None,None,'rosa'),k=False); XH['mayor']=shades; P=ph==0
        A(c,S,t,'mina',980,1000,1.14,face=1,pose='dance' if P else [(0,'up'),('L1','idle'),('friend','reach'),('L3','idle')],emo='laugh' if P else 'happy',look=(.6,.3),bob=B(1)*P); A(c,S,t,'toby',830,1006,1.14,face=1,pose='dance' if P else [(0,'up'),('L1','idle'),('friend','up')],emo='laugh' if P else [(0,'laugh'),('L1','happy')],look=(.6,.3),bob=B(2)*P)
        lst=lambda c,h:(rr(c,h[0]-20,h[1]-90,80,250,6,0xFFF6E0,5),[c.drawLine(h[0]-6,h[1]-70+i*22,h[0]+44,h[1]-70+i*22,K(0x5A6C9A,5)) for i in range(10)])
        Ku(c,S,t,1240,1010,.5,'laugh' if P else [(0,'laugh'),('L1','happy'),('friend','happy'),('L4','happy'),('L5','surprised'),('L6','happy'),('L7','laugh')],'dance' if P else [(0,'up'),('L1','idle'),('list','hold'),('friend','up'),('L3','point'),('L4','idle'),('L5','shrug'),('L7','up')],hold=lst if li<=t<fr else None,melt=.5,bob=B(0)*P,look=(.4,0) if T('L3')-.3<t<T('L5') else (0,0))
        if t>fr: k=back((t-fr-.3)/1.); kulfi(c,1430,1010,.5*k+.01,t,'happy',0,col=0xEFCB85,scarf=False,hat=False,nose=True,arms=False,ink=0x8A6238); ell(c,1430,1010-150*k-6,42,9,0x7A4A2A,4)
        cn=lambda c,h:cone(c,h[0]+6,h[1]-26,.9); A(c,S,t,'mayor',[(0,1900),('L4-1',1660,1.)],1000,1.18,face=-1,pose='dance' if P else [(0,'hold'),('L4','hold')],emo='laugh' if P else 'happy',hold=cn if t<so else None,bob=B(3)*P); ring(c,S.tr(t,[(0,1900),('L4-1',1660,1.)]),850-B(3)*P,1.2,0x5FB0D8); puffat(c,S,t,1100,540,.78,'laugh' if P else [(0,'laugh'),('L1','happy'),('L6','shy'),('L7','laugh')],look=(.4,.5),arms='up' if P else 'idle'); notes(c,1250,600,t,8) if P else None; c.restore()
    elif ph==1:
        cam(c,S.tr(u,[(0,(1300,640,1.2)),(0,(1300,620,1.3),A6)]),ww=BW); bbase(c,S,t); castle(c,1300,1000,1.15,ease(u/2.5)); A(c,S,t,'mina',960,1010,1.12,face=1,pose='up' if u>2.6 else 'reach',emo='laugh',bob=B(0)*(u>2.6)); A(c,S,t,'toby',1640,1010,1.12,face=-1,pose='up' if u>2.6 else 'reach',emo='laugh',bob=B(1)*(u>2.6)); k=ease((u-2.4)/.6); Ku(c,S,t,lerp(1130,1300,k),lerp(1040,1000-250*1.15,k)-120*sin(k*pi),.46,'laugh','up',melt=.4*(k<1)); puffat(c,S,t,1550,500,.75,'laugh',arms='up',face=-1); notes(c,1300,520,t,6); c.restore()
    elif ph==2:
        def fr_(c):
            for i in range(3): x=1000+i*340; hump(c,x+sin(t*2+i)*20,810,330,120+16*sin(t*2+i),(0x4A9FDC,0x5FB0E4)[i%2])
            x=S.tr(u,[(0,900),(0,1500,A6)]); y=690+sin(u*3)*26; c.save(); c.translate(x,y); c.rotate(sin(u*3)*8); ell(c,0,4,150,16,0xFFC928,6); c.drawLine(-120,4,120,4,K(0xF2668B,6)); kulfi(c,0,-4,.46,t,'laugh',.5*abs(sin(t*6)),pose='dance',shades=True,shadow=False); c.restore()
            XH['mayor']=shades; mx=1760; char(c,'mayor',mx,900+sin(t*3)*12,1.05,-1,t,pose='up',emo='laugh',talk=.4,shadow=False); ring(c,mx,772+sin(t*3)*12,1.2,0x5FB0D8); hump(c,mx,850,300,40)
        cam(c,(1300,600,1.15),ww=BW); bbase(c,S,t,front=fr_); [A(c,S,t,m,x,1020,1.1,face=1,pose='up',emo='laugh',bob=B(i)) for i,(m,x) in enumerate((('mina',600),('toby',750)))]; puffat(c,S,t,1060,430,.75,'laugh',arms='up'); notes(c,1300,480,t,6); c.restore()
    elif ph==3:
        cam(c,(1300,600,1.1),ww=BW); bbase(c,S,t); P=((800,560),(1100,760),(1400,560),(1750,600)); q=(u/1.1)%4; i=int(q); f=q-i; order=(0,2,1,3); a,b=P[order[i]],P[order[(i+1)%4]]; hit=lambda j:max(0,1-abs(((q-order.index(j)+2)%4)-2)/.3)
        A(c,S,t,'mina',800,1010,1.12,face=1,pose='up',emo='laugh',bob=60*hit(0)); Ku(c,S,t,1100,1020,.42,'laugh','up',melt=.4,bob=70*hit(1)); puffat(c,S,t,1400,640-40*hit(2),.8,'laugh',arms='up'); A(c,S,t,'mayor',1760,1000,1.16,face=-1,pose='up',emo='laugh',bob=50*hit(3)); ball(c,lerp(a[0],b[0],f),lerp(a[1],b[1],f)-260*sin(f*pi),46,t*200); A(c,S,t,'rosa',2050,1000,1.1,face=-1,pose='up',emo='laugh'); notes(c,1300,480,t,6); c.restore()
    elif ph==4:
        cam(c,S.tr(u,[(0,(1300,640,1.3)),(0,(1300,680,1.5),A6)]),ww=BW); bbase(c,S,t); XH.clear(); XH.update({n_:shades for n_ in('mina','toby','mayor')}); umb(c,1300,960,2.4,0xF2668B,4)
        for i,(m,x) in enumerate((('mina',990),('toby',1130),('mayor',1620))): C=CH[m]; ell(c,x,1020,120,26,(0x5FB0D8,0xFFC928,0x9A7BE8)[i],5); char(c,m,x,1010,1.,1 if x<1300 else -1,t+i,sit=True,shadow=False,pose='hold',emo='happy' if int(t*1.7+i)%2 else 'laugh',hold=lambda c,h:cone(c,h[0]+6,h[1]-26,.8),lean=5*sin(t*3.5)); [ell(c,x+d*30+40*(1 if x<1300 else -1),1016,30,14,C['shoe'],5) for d in(-1,1)]
        ell(c,1340,1024,110,24,0xFFFFFF,5); kulfi(c,1340,1018,.4,t,'happy',0,shades=True,melt=.4,rot=5*sin(t*3.5)); XH.clear(); puff(c,1500,560,.7,t,'happy',0,look=(-.3,.4)); notes(c,1300,520,t,6); c.restore()
    elif ph==5:
        cam(c,(1300,560,1.03),ww=BW); bbase(c,S,t); XH['mayor']=shades; [A(c,S,t,m,x,1000+(i%2)*14,1.12,face=1 if x<1300 else -1,pose='dance',emo='laugh',bob=B(i)) for i,(m,x) in enumerate((('rosa',700),('mina',860),('toby',1010),('mayor',1720)))]; ring(c,1720,850-B(3),1.2,0x5FB0D8); Ku(c,S,t,1240,1010,.38,'laugh','dance',melt=.5,bob=B(2)); kulfi(c,1430,1010,.5,t,'laugh',0,col=0xEFCB85,scarf=False,hat=False,arms=False,ink=0x8A6238,rot=6*sin(t*7)); puffat(c,S,t,1330,480,.8,'laugh',arms='up'); [shp(c,path(('M',x,1040),('Q',x-10,1010,x-26,1006),('Q',x+0,990,x+26,1006),('Q',x+10,1010,x,1040),close=True),0xE5484D,4) for x in()]; notes(c,1300,560,t,12); c.restore()
        for i in range(50): k=(t*.2+h01(i,1))%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
    else:
        cam(c,S.tr(t,[(en,(1300,540,1.)),(en,(1240,640,1.4),T('E8')-en+1)]),ww=BW); bbase(c,S,t,True); c.saveLayer(None,DUSK); A(c,S,t,'mina',1160,1005,1.14,face=1,pose='hold',emo='happy',look=(.7,.2),hold=conek(t,'happy',S)); A(c,S,t,'toby',1000,1010,1.14,face=1,emo='happy',look=(.6,.2)); A(c,S,t,'mayor',1560,1000,1.18,face=-1,emo='happy',pose='hips'); A(c,S,t,'rosa',1720,1000,1.12,face=-1,emo='happy'); puffat(c,S,t,1380,620,.78,'happy',face=-1,look=(.5,.3)); c.restore(); c.restore()
    if so<=t<=en+.3: [flash(c,max(0,1-abs(t-so-i*A6)/.12)*.7,0xFFF3C4) for i in range(1,n+1)]
    XH.clear(); iris(c,t,S.dur)
def conek(t,emo,S,hat=True,z=.36):
    """Kulfi, the size of a scoop, sitting in an ice cream cone"""
    def f(c,h):
        x,y=h[0]+8,h[1]-20; shp(c,poly([(x-36,y-22),(x+36,y-22),(x,y+62)]),0xE0A85A,5); [c.drawLine(x-24+q*14,y-20,x-6+q*6,y+26,K(0xB07A3A,3)) for q in range(4)]; kulfi(c,x,y-14,z,t,emo,S.talk('kulfi',t),look=(.2,0),hat=hat,shadow=False,pose='idle')
    return f
def s07(c,S,t):
    T=S.T; ha,sw=T('hat'),T('swim'); big=1.; cx,cy=1262,775
    cam(c,S.tr(t,[(0,(1300,560,1.05)),('L0-.1',(1290,700,2.),1),('L1-.1',(1080,680,1.8),.4),('L2-.1',(1290,720,2.3),.4),('L3-.1',(1440,560,1.7),.4),('L4-.1',(1290,720,2.1),0),('L5-.1',(1440,560,2.),0),('L6-.1',(1330,660,1.7),.6),('hat',(1330,640,1.7),.4),('L8-.1',(1430,570,2.),0),('L9-.1',(1290,720,2.1),0),('swim',(1300,600,1.15),1.2),('swim+2.4',(1320,680,1.4),2)]),ww=BW)
    q=t-sw; jump=sw+2.2
    def fr_(c):
        if t>jump+.9: [c.drawOval(skia.Rect.MakeLTRB(1330-r,806-r*.1,1330+r,806+r*.1),K(0xFFFFFF,5,.8)) for r in(20+((t-jump-.9)*70)%150,20+((t-jump-.9)*70+75)%150)]
    bbase(c,S,t,True,front=fr_); c.saveLayer(None,DUSK); has=t>ha+1.2 and t>T('L7')+.8
    A(c,S,t,'toby',1010,1010,1.14,face=1,pose=[(0,'idle'),('L1','open'),('E1','idle'),('L5','shy'),('swim+1','wave')],emo=[(0,'happy'),('L3','surprised'),('L5','sad'),('L7','happy'),('L9+2','laugh'),('swim','happy')],look=(.6,0))
    A(c,S,t,'mina',1160,1005,1.14,face=1,pose='hold' if q<.3 else [(0,'reach'),('swim+1.6','idle')],emo=[(0,'happy'),('L5','sad'),('L7','happy'),('L9+2','laugh'),('swim','happy')],look=(.7,.1),hold=conek(t,S.st(t,[(0,'happy'),('L2','laugh'),('L3','surprised'),('L4','happy'),('L6','happy'),('L9','happy')]),S,not has,.4) if q<.3 else (lambda c,h:shp(c,poly([(h[0]-28,h[1]-42),(h[0]+44,h[1]-42),(h[0]+8,h[1]+42)]),0xE0A85A,5)))
    A(c,S,t,'mayor',1700,1000,1.18,face=-1,pose=[(0,'hips'),('L5','shy'),('swim+1','wave')],emo=[(0,'happy'),('L3','surprised'),('L5','sad'),('L7','happy')]); A(c,S,t,'rosa',1850,1000,1.12,face=-1,pose=[(0,'idle'),('swim+1','wave')],emo=[(0,'happy'),('L5','sad'),('L7','happy')])
    if q>=.3: # hop, hop, hop, down to the water
        k=clamp((q-.3)/1.9); x=lerp(1262,1330,k); y=lerp(800,838,k) if 0 else lerp(1000,846,k); s_=.42*lerp(1,.8,k); hop=abs(sin(k*pi*4))*46
        if t<jump: kulfi(c,x,y-hop,s_,t,'laugh',0,hat=False,pose='up')
        elif t<jump+.9: f=(t-jump)/.9; c.save(); c.translate(1330,846-160*sin(f*pi*.86)-20*f); c.rotate(f*360); c.save(); c.clipRect(skia.Rect.MakeLTRB(-300,-600,300,600)); kulfi(c,0,40,s_*(1-.25*f),t,'laugh',.6,hat=False,pose='up',shadow=False); c.restore(); c.restore()
        if 0<t-jump-.9<1.4: p_=t-jump-.9; ltitle(c,PLOP,1430,690,84,0xFFFFFF,back(p_/.2),22,-8); [c.drawCircle(1330+(i-6)*16*p_*2.4,800-abs(sin(i*1.3+1))*300*p_+420*p_*p_,8,F(0xBFE9FF)) for i in range(13)] if p_<.9 else None
    puffat(c,S,t,S.tr(t,[(0,1440),('L3',1450,.2),('swim',1480,1)]),S.tr(t,[(0,600),('swim',560,1)]),.8,[(0,'happy'),('L2','surprised'),('L3','scared'),('L4','angry'),('L5','sad'),('L6','sad'),('hat','surprised'),('L8','sad'),('L9+2','happy'),('swim','sad')],face=-1,look=(.4,.4),tears=T('L5')<t<T('L6')+3,arms='hug' if has else 'idle')
    if t>ha and t>T('L7')+.3: k=ease((t-T('L7')-.4)/.7); hx,hy=lerp(1262,1423,k),lerp(690,541,k)-60*sin(k*pi); px=S.tr(t,[(0,1440),('L3',1450,.2),('swim',1480,1)]); (hon(c,px,S.tr(t,[(0,600),('swim',560,1)]),t,.8) if k>=1 else pothat(c,hx,hy,lerp(.42,.46,k),lerp(-5,-8,k)) if k>0 else None)
    c.restore(); c.restore(); iris(c,t,S.dur)
def hon(c,px,py,t,z,rot=-8): pothat(c,px-34*z,py+8*z*sin(t*2.3)-74*z,.58*z,rot)   # the hat, safe on Puff's head
def straw(c,x0,y0,x1,y1): p=path(('M',x0,y0),('L',x1,y1)); c.drawPath(p,K(OL,30)); c.drawPath(p,K(0xFFFFFF,20)); n=14; [c.drawLine(lerp(x0,x1,(i+.15)/n)-6,lerp(y0,y1,(i+.15)/n),lerp(x0,x1,(i+.45)/n)+6,lerp(y0,y1,(i+.45)/n),K(0xF2668B,10)) for i in range(n)]
def s08(c,S,t):
    T=S.T; gi,gr,dr=map(T,('giggle','gran','drink')); XH.clear(); inn=ease((t-dr-4.)/.8); K_=t>gi+.6
    cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1300,640,1.3),7),('L1-.1',(1420,520,1.9),.4),('giggle',(1300,640,1.3),.3),('L2-.1',(1300,560,1.),.3),('L3-.1',(1010,680,1.6),.4),('L4-.1',(1260,580,1.05),.5),('gran',(1560,560,1.),.8),('L5-.1',(1780,520,1.35),.5),('L6-.1',(1240,600,1.3),.5),('L7-.1',(1700,500,1.25),.6),('L8-.1',(1430,470,1.9),.5),('L9-.1',(1220,600,1.4),.4),('drink',(1360,520,1.05),.4),('L10-.1',(1330,460,1.7),.5),('L11-.1',(1330,460,1.6),.3)]),5*(gi<t<gi+1.5),t,ww=BW)
    kx=S.tr(t,[(0,1300),('L4+1',1200,1.2),('L4+2.4',1520,1.2),('gran-.4',1235,1.)]); 
    def fr_(c):
        if gr<t: k=back((t-gr-.2)/1.2); gwave(c,1800,lerp(1250,800,k)-0,1.02,t,S.st(t,[(0,'happy'),('L7+3','laugh'),('L8','happy')]),S.talk('wave',t),(-.6,.2),True)
        if K_ and inn<1:
            k=back((t-gi-.6)/.9)*(1-ease((t-dr-1.)/3.2)); hh_=250*k*(1+.04*sin(t*5)); hump(c,kx,820,400,hh_,0x7F8EDC); c.save(); c.translate(kx,820-hh_*.5); z=1.75*max(.05,k); c.scale(z,z); kface(c,t,S.st(t,[(0,'laugh'),('L3','happy'),('gran','happy'),('L7','happy'),('L9','laugh')]),S.talk('kulfi',t),nose=False); c.restore(); [circ(c,kx+(i-2)*46,820-hh_+abs(i-2)*20-10,24*k+.1,0xFFFFFF,5,0x4A6FA8) for i in range(5)]
        elif gi<t<gi+.6: [c.drawCircle(1300+(h01(i,2)-.5)*260,800-((t*2+h01(i,3))%1)*70,8,F(0xFFFFFF)) for i in range(16)]
    bbase(c,S,t,True,front=fr_); c.saveLayer(None,DUSK); em=[(0,'sad'),('giggle','surprised'),('L3','laugh'),('L5','surprised'),('L6','happy'),('drink','surprised'),('L10','laugh')]
    A(c,S,t,'toby',900,1010,1.12,face=1,pose=[(0,'shy'),('giggle','face'),('L3','up'),('L5','face'),('L6','idle'),('drink+1','up')],emo=em,look=(.6,-.3)); A(c,S,t,'mina',1040,1006,1.12,face=1,pose=[(0,'shy'),('giggle','face'),('L3','up'),('L4+1','wave'),('L5','idle'),('drink+1','up')],emo=em,look=(.6,-.3)); A(c,S,t,'mayor',760,1000,1.16,face=1,pose=[(0,'shy'),('giggle','face'),('L4','wave'),('L5','idle')],emo=em,look=(.6,-.3)); A(c,S,t,'rosa',630,1000,1.1,face=1,pose=[(0,'shy'),('L4','wave'),('L5','idle')],emo=em,look=(.6,-.3))
    px=S.tr(t,[(0,1430),('drink',1330,1)]); py=S.tr(t,[(0,560),('giggle',500,.4),('L2',440,.4)]); z=.8*(1+.75*ease((t-dr-1.)/3.6)); 
    if dr+.3<t<dr+4.8: straw(c,px-40,py+50,kx+60,790); [c.drawCircle(lerp(kx+60,px-40,f),lerp(790,py+50,f),9,F(0x7FD0EE)) for f in((t*1.4)%1,(t*1.4+.33)%1,(t*1.4+.66)%1)]
    puffat(c,S,t,px,py,z,[(0,'sad'),('giggle','surprised'),('L2+1','laugh'),('L5','surprised'),('L7+2','happy'),('L8','happy'),('drink','angry'),('drink+2','closed'),('L10','surprised'),('L11','laugh'),('L12','happy')],face=-1,look=(.3,.4),col=mix(0xFFFFFF,0xBFE0FA,ease((t-dr-1.)/3.6)),arms='idle',sq=.05*sin(t*16)*(dr+1<t<dr+4.6))
    hon(c,px,py,t,z)
    if inn>0: inside(c,S,t,px+60*z,py+8*z*sin(t*2.3)+34*z,.36*z*inn)
    if gi+.6<t<T('L3')-.2: ltitle(c,HAHA,1690,390,110,0xFFFFFF,back((t-gi-.6)/.3)*(1+.04*sin(t*16)),26,6)
    c.restore(); c.restore(); iris(c,t,S.dur)
def inside(c,S,t,x,y,s,emo='happy'):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawCircle(0,0,84,F(0x7FC8F2,.75)); c.drawCircle(0,0,84,K(0xFFFFFF,6,.9)); kface(c,t,'laugh' if not S.speaking('kulfi',t) else 'happy',S.talk('kulfi',t),nose=False); c.drawPath(path(('M',-60,-34),('Q',-46,-62,-18,-70)),K(0xFFFFFF,8,.9)); c.restore()
def s09(c,S,t):
    T=S.T; sn,bu,wa,fl_,hg=map(T,('snow','build','wait','flip','hug'))
    if t<sn:
        cam(c,S.tr(t,[(0,(960,540,1.)),('L1-.1',(960,600,1.5),.5),('L2-.1',(960,520,1.6),.4),('E2+.5',(960,540,1.),1)]),ww=1); sky(c,'dawn'); lay(c,'cw',.3,200,dx=-t*90,a=.8); lay(c,'cw',.55,520,dx=-t*170,a=.9); wld(c); 
        for i in range(5): x=((i*430-t*230)%2300)-200; y=200+i*70+sin(t*2+i)*20; w=sin(t*9+i)*16; c.drawPath(path(('M',x-28,y-w),('Q',x-12,y-6,x,y),('Q',x+12,y-6,x+28,y-w)),K(OL,6))
        py=540+sin(t*1.6)*30; puffat(c,S,t,960,py,1.45,[(0,'happy'),('L1','surprised'),('L2','sleepy' if 0 else 'angry'),('E2+.4','happy')],col=0xCDE6FA,look=(.5,.1)); inside(c,S,t,960-58*1.45,py+8*1.45*sin(t*2.3)+36*1.45,.5); hon(c,960,py,t,1.45); [c.drawLine(500-i*70,440+i*70,300-i*70,440+i*70,K(0xFFFFFF,8,.7)) for i in range(4)]; c.restore()
        c.save(); van_y=H-40; c.restore()
    else:
        cam(c,S.tr(t,[(sn,(1250,460,1.)),('build',(1250,600,1.15),1),('wait',(1330,690,1.45),1.4),('L5-.1',(1440,560,1.6),.4),('L6-.1',(1300,760,1.7),0),('flip',(1300,600,1.2),.3),('L7-.1',(1420,560,1.5),.4),('L8-.1',(1300,660,1.6),.4),('hug',(1300,620,1.35),.6),('L9-.1',(1300,650,1.6),.4),('E10+.2',(1300,580,1.1),1.2)]),6*(sn+1<t<sn+2.5),t,ww=GW); k=ease((t-sn-2.)/3); wbase(c,S,t); 
        if k<1: a=1-k; c.drawImage(IM('glush'),0,0,LIN,skia.Paint(Alphaf=a))
        z=S.tr(t,[(0,1.4),('L3+3',.85,2.4)]); px=S.tr(t,[(0,1250),('build',1560,1)]); py=S.tr(t,[(0,330),('build',520,1),('hug',640,.6)]); px=S.tr(t,[(0,1250),('build',1560,1),('hug',1440,.6)])
        up_=t>=fl_+.4; r_=S.tr(t,[(0,180),('flip+.2',0,.5)]); by_=985-340*(r_/180.)
        if t>bu:
            b1=ease((t-bu)/2.4); b2=ease((t-bu-1.)/2.4)
            if t<wa-.2: # rolling
                x=lerp(960,1300,b1); r=30+80*b1; c.save(); c.translate(x,985-r); c.rotate(b1*400); circ(c,0,0,r,SN,6,0x5A6FA8); c.drawPath(path(('M',-r*.5,0),('Q',0,r*.6,r*.5,0)),K(0xC9D8F2,6)); c.restore(); x2=lerp(820,1300,b2); r2=22+56*b2; k2=ease((t-bu-3.2)/.7); circ(c,x2,lerp(985-r2,985-r*2-r2*.7,k2),r2,SN,6,0x5A6FA8)
            else:
                c.save(); c.translate(1300,985-170*1.); c.rotate(r_); kulfi(c,0,170,1.,t,S.st(t,[(0,'happy'),('L6-.3','surprised'),('L7','happy'),('hug','laugh'),('L9','happy'),('L10','surprised')]),S.talk('kulfi',t),shadow=r_<5,pose=S.st(t,[(0,'idle'),('L6','shrug'),('flip','up'),('L8','point'),('hug','up'),('L9','idle')]),hat=t>T('L8')+1.2,scarf=True,look=(S.tr(t,[(0,0),('L5',.6,.3)]),0)) if t>wa+.4 else (c.save(),c.scale(1,1),kulfi(c,0,170,1.,t,'laugh' if 0 else 'happy',0,shadow=False,hat=False,scarf=False),c.restore()); c.restore()
        pat=[('hug',1130)]; A(c,S,t,'mina',[(0,1000),('build',900,.1),('build+.1',1160,2.3),('wait',1040,.6)],990,1.13,face=1,pose=[(0,'up'),('build','reach'),('wait','idle'),('L5','shy'),('L6','face'),('flip','reach'),('L7','up'),('L9','idle')],emo=[(0,'laugh'),('wait','happy'),('L6','surprised'),('L7','laugh')]); A(c,S,t,'toby',[(0,850),('build',760,.1),('build+1.',1010,2.3),('wait',900,.8)],998,1.13,face=1,pose=[(0,'up'),('build','reach'),('wait','shy'),('L6','face'),('flip','reach'),('L7','up'),('L9','idle')],emo=[(0,'laugh'),('wait','happy'),('L6','laugh'),('L7','laugh')])
        A(c,S,t,'mayor',1800,985,1.17,face=-1,pose=[(0,'up'),('build','hips'),('L6','shrug'),('L7','up'),('L9','hips')],emo=[(0,'laugh'),('build','happy'),('L6','surprised'),('L7','laugh')]); A(c,S,t,'gus',1960,985,1.12,face=-1,pose=[(0,'idle'),('L7','up')],emo='happy')
        puffat(c,S,t,px,py,z,[(0,'angry'),('snow+1.6','laugh'),('build','happy'),('wait','sad'),('L6','surprised'),('L7','laugh'),('L10','angry')],face=-1,col=mix(0xCDE6FA,0xFFFFFF,ease((t-T('L3')-3)/2.4)),look=(.3,.4),arms='hug' if hg<t<T('L9') else 'idle',sq=.07*sin(t*22)*(sn<t<sn+2))
        if t<T('L8')+1.2: hon(c,px,py,t,z)
        hearts(c,1250,640,t-hg-.2,12) if t>hg else None; case(c,1160,1010,.0001) if 0 else None; c.restore(); flakes(c,t,110 if t<wa else 40)
    iris(c,t,S.dur)
def brook(c,t):
    p=path(('M',1000,2600 if VERT else 1100),('C',1120,980,1500,1010,1700,950),('C',1900,890,2100,900,2420,860),('L',2420,960),('C',2100,990,1960,1000,1840,1060),('L',1800,2600 if VERT else 1100),close=True); c.drawPath(p,F(0x7FD0EE)); c.drawPath(p,K(OL,5)); [c.drawPath(path(('M',1340+i*150+((t*60)%150),1030-i*24),('Q',1370+i*150+((t*60)%150),1020-i*24,1400+i*150+((t*60)%150),1026-i*24)),K(0xFFFFFF,6,.9)) for i in range(6)]
def s10(c,S,t):
    T=S.T; sl,ba,ju,cl=map(T,('slide','bath','jump','close'))
    if t<ba:
        cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1300,580,1.12),6),('L1-.1',(1290,680,1.6),.5),('slide',(1450,660,1.25),.6)]),ww=GW); sky(c,'day'); wld(c,.12); sun(c,1500,160); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('glush'),0,0,LIN); brook(c,t); [c.drawOval(skia.Rect.MakeLTRB(x-w,y-w*.16,x+w,y+w*.16),F(0xFFFFFF,.95)) for x,y,w in((1180,975,150),(620,990,110),(2150,850,90))]
        q=t-sl; k=ease(q/1.4); x=lerp(1250,1560,k); y=985-120*sin(k*pi); 
        if q<1.4: kulfi(c,x,y if q>0 else 985,.72,t,'happy' if q<0 else 'laugh',S.talk('kulfi',t),pose=S.st(t,[(0,'idle'),('L1','wave')]),melt=.6 if q<0 else 0,rot=k*20); case(c,lerp(1370,1660,k),lerp(1000,990,k)-140*sin(k*pi),.75,k*20)
        else:
            f=q-1.4; X=1560+f*150; c.save(); c.translate(X,975-f*20+sin(t*5)*5); c.scale(1.05,.8); kface(c,t,'laugh',.4*abs(sin(t*7)),nose=False); c.restore(); pothat(c,X-5,935-f*20+sin(t*5)*5,.7,sin(t*4)*8); case(c,X+130,985-f*24+sin(t*4)*5,.7,8*sin(t*3)); [c.drawCircle(1560+(i-6)*30*f*2,960-abs(sin(i*1.3+1))*420*f+700*f*f,10,F(0xBFE9FF)) for i in range(13)] if f<.8 else None
            if f<1.2: ltitle(c,PLOP,1620,760,100,0xFFFFFF,back(f/.2),24,-8)
        A(c,S,t,'mina',960,985,1.13,face=1,pose=[(0,'idle'),('L1','wave'),('slide','up')],emo='happy'); A(c,S,t,'toby',820,992,1.13,face=1,pose=[(0,'idle'),('L1','wave'),('slide','up')],emo='happy'); puffat(c,S,t,1110,500,.82,[(0,'happy'),('L1','laugh')],arms='up' if t>T('L1') else 'idle',look=(.5,.4)); c.restore()
    elif t<cl:
        jm=ease((t-ju-.2)/.25)*(1-ease((t-ju-2.6)/.8)); cam(c,S.tr(t,[(ba,(960,540,1.)),(ba,(960,580,1.15),4),('L3-.1',(900,560,1.6),.5),('L4-.1',(1080,700,1.8),.4),('L5-.1',(860,540,1.7),.4),('L6-.1',(1060,690,1.7),.4),('jump',(960,540,1.05),.2)]),12*max(0,1-abs(t-ju-.4)/.4),t,ww=1920); wld(c); c.drawImage(IM('bathroom'),0,0,LIN); sway=sin(t*3)*12*S.speaking('mayor',t)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,-300,1920,880)); char(c,'mayor',860+sway,985-240*jm,1.5,1,t,cap=True,pose='up' if S.speaking('mayor',t) and t<T('L4') or jm>.1 else 'idle',emo=S.st(t,[(0,'happy'),('L3','laugh'),('L4','surprised'),('L5','surprised'),('jump','scared'),('jump+2.4','laugh')]),talk=S.talk('mayor',t) if t<ju else .7*(t<ju+2),shadow=False,look=(.5,.2)); c.restore()
        X,Y=960,985; c.save(); ell(c,X,Y-262,400,46,0x8FD8F2,6); 
        c.save(); c.translate(1130,Y-262); c.scale(1.2,.9); 
        if t>T('L4')-.3: b=back((t-T('L4')+.3)/.4); circ(c,0,-30*b,86*b+.1,0xBFEBFA,5,0x4A6FA8); c.translate(0,-34*b); c.scale(b,b); kface(c,t,'happy' if t<ju else 'laugh',S.talk('kulfi',t),(-.6,-.2),nose=False)
        c.restore(); rduck(c,1000,Y-254+sin(t*3)*6,1.); [circ(c,X-380+i*52+sin(t+i)*4,Y-262+(i%2)*18,30+8*(i%3),0xFFFFFF,4,0x8FB0D8) for i in range(6)]; [circ(c,X+280+i*44,Y-256+(i%2)*14,28,0xFFFFFF,4,0x8FB0D8) for i in range(3)]
        shp(c,path(('M',X-430,Y-250),('Q',X,Y-190,X+430,Y-250),('C',X+430,Y-60,X+330,Y,X+240,Y),('L',X-240,Y),('C',X-330,Y,X-430,Y-60,X-430,Y-250),close=True),0xFFFFFF,8); c.drawPath(path(('M',X-440,Y-250),('Q',X,Y-186,X+440,Y-250)),K(OL,32)); c.drawPath(path(('M',X-440,Y-250),('Q',X,Y-186,X+440,Y-250)),K(0xEAF0FA,20)); [shp(c,path(('M',q-26,Y-4),('Q',q-36,Y+34,q,Y+40),('Q',q+36,Y+34,q+26,Y-4),close=True),0xF2C230,5) for q in(X-230,X+230)]; c.restore()
        for i in range(9): k=(t*.3+i/9)%1; c.drawCircle(560+h01(i,6)*800+sin(t*2+i)*20,740-k*560,14+18*h01(i,7),K(0xFFFFFF,5,round(.9*(1-k),2)))
        if 0<t-ju-.2<1.2: f=t-ju-.2; [c.drawCircle(860+(i-9)*44*f*1.6,720-abs(sin(i*1.7+1))*620*f+720*f*f,15,F(0xBFE9FF)) for i in range(19)]
        c.restore()
    else:
        q=t-cl; cam(c,S.tr(t,[(cl,(1080,680,1.6)),(cl,(1200,560,1.08),5),('E7',(1300,480,1.),4)]),ww=GW); sky(c,'day'); wld(c,.12); sun(c,1500,160); rainbow(c,960,860,720,ease((q-2)/3)*.65) if q>2 else None; c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('glush'),0,0,LIN); brook(c,t)
        c.save(); c.translate(1700+sin(t)*30,975); c.scale(1.05,.8); kface(c,t,'laugh' if int(t/2)%2 else 'happy',.4*abs(sin(t*6)),nose=False); c.restore()
        for w,y in((130,985),): 
            rr(c,1060,860,240,20,8,0xC9905C,6); [c.drawLine(z,880,z,1000,K(OL,18)) or c.drawLine(z,880,z,1000,K(0x8A5A3A,10)) for z in(1084,1276)]; X=1180; shp(c,poly([(X-52,740),(X+52,740),(X+42,860),(X-42,860)]),0xEAF8FF,6); c.drawPath(poly([(X-46,768),(X+46,768),(X+39,856),(X-39,856)]),F(0x8FD8F2)); c.save(); c.translate(X,810); c.scale(.55,.55); kface(c,t,'laugh' if int(t/2+1)%2 else 'happy',.4*abs(sin(t*6+1)),nose=False); c.restore()
        A(c,S,t,'mina',940,990,1.13,face=1,pose='wave',emo='laugh'); A(c,S,t,'toby',1430,996,1.13,face=-1,pose='wave',emo='laugh'); A(c,S,t,'gus',780,980,1.12,face=1,pose='wave',emo='happy'); puffat(c,S,t,1560,470,.85,'laugh',arms='up',face=-1); [c.drawLine(1500+i*30,560+((t*400+i*90)%330),1496+i*30,586+((t*400+i*90)%330),K(0x7FC8EE,6)) for i in range(5)]; c.restore()
    iris(c,t,S.dur)
def s11(c,S,t):
    T=S.T; cr=T('cred'); XH['mayor']=shades; cam(c,(1300,540,1.),ww=BW); bbase(c,S,t,front=lambda c:gwave(c,CAM[0]+655,840,.8,t,'laugh',.3*abs(sin(t*5)),(-.4,.2)) if not VERT else None); L=[('gus',-840),('ann',-700),('bob',-560),('mina',-380),('toby',-230),('mayor',330),('rosa',460),('lee',890)]
    if VERT: L=[('mina',-300),('toby',300)]
    for i,(n,x) in enumerate(L): k=back(clamp((t-.3-i*.1)/.5)); char(c,n,CAM[0]+x,1000+(1-k)*500,1.12,1 if x<80 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0)
    kulfi(c,CAM[0]+40,1010,1.,t,'laugh',.4*abs(sin(t*5)),pose='dance',bob=26*abs(sin(t*5)),shades=int(t/3)%2==1); case(c,CAM[0]+200,1030,1.,4*sin(t*5)); c.restore(); puff(c,190,470+sin(t*2)*30,.7,t,'laugh',.4,arms='up'); XH.clear()
    if t<cr: title(c,t-.4,ENDT[0],250,190,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],150,88,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,245,50,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,245,50,0xFFFFFF,1,14)
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
