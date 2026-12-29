from scenes import *
import scenes as _s
HW=2600; RW=1920; LX=1720; LY=905; PC=(0xF2668B,0xFFC928,0x5FB0D8,0x7CC36A,0x9A7BE8,0xF08A3C); LIT=0xFFF0B0
SEA={'en':'SEA 300','hi':'समंदर 300','pa':'ਸਮੁੰਦਰ 300'}[CL]; WOO={'en':'WOOOOO!','hi':'भोंऽऽऽ!' if 0 else 'भोंपू!','pa':'ਪੂੰ ਪੂੰ!'}[CL]; POP={'en':'POP!','hi':'फट!','pa':'ਫਟ!'}[CL]; DING={'en':'DING DONG!','hi':'टन टन!','pa':'ਟਨ ਟਨ!'}[CL]; BUMP={'en':'BUMP!','hi':'धम्म!','pa':'ਧੱਮ!'}[CL]; ACH={'en':'ACHOO!','hi':'आछूँ!','pa':'ਆਛੂੰ!'}[CL]; LEFT={'en':'LEFT!','hi':'बाएँ!','pa':'ਖੱਬੇ!'}[CL]
CH.update(noor=dict(leg=82,tor=106,ws=42,wh=66,belly=2,skin=0xA9714C,hr=58,hy=60,shirt=0x4F86C6,sl=0x4F86C6,leg_c=0xA9714C,shoe=0xB5446E,arm=90,dress=1,hair=0xF1EEF4,bun=1),
 noork=dict(leg=58,tor=80,ws=36,wh=54,belly=0,skin=0xA9714C,hr=60,hy=58,shirt=0x4F86C6,sl=0x4F86C6,leg_c=0xA9714C,shoe=0xB5446E,arm=70,dress=1,hair=0x2B1A22,bun=1),
 pip=dict(leg=66,tor=116,ws=52,wh=58,belly=30,skin=0xA9714C,hr=62,hy=60,shirt=0x2F4A86,sl=0x2F4A86,leg_c=0xF4EEE2,shoe=0x2A2230,arm=90,hair=0xF1EEF4),
 pipk=dict(leg=44,tor=70,ws=38,wh=42,belly=8,skin=0xA9714C,hr=58,hy=54,shirt=0x5FB0D8,sl=0x5FB0D8,leg_c=0xF4EEE2,shoe=0x2A2230,arm=62,hair=0x2B1A22))
def specs(c,C,t):
    for q in(-1,1): c.drawCircle(8+q*24,-2,22,F(0xFFF6D0,.25)); c.drawCircle(8+q*24,-2,22,K(0xC9973A,5))
    c.drawLine(5,-4,11,-4,K(0xC9973A,5))
def beard(c,C,t):
    p=path(('M',-52,6),('C',-62,60,-40,104,8,112+sin(t*2)*3),('C',58,104,76,60,66,6),('Q',52,24,30,20),('Q',8,30,-14,20),('Q',-38,24,-52,6),close=True); shp(c,p,0xF1EEF4,5)
    for q in(-22,8,38): c.drawPath(path(('M',q,70),('Q',q+4,86,q-2,98)),K(0xC9C3D4,4))
def scap(c,C,t,talk=0,emo=0):
    r=C['hr']; shp(c,path(('M',-r-6,-r*.55),('C',-r-26,-r*1.5,r+26,-r*1.5,r+6,-r*.55),close=True),0xFFFFFF,5); rr(c,-r-4,-r*.72,2*r+8,20,8,0x27406B,5); shp(c,path(('M',4,-r*.44),('Q',r+10,-r*.56,r+26,-r*.3),('Q',r,-r*.24,4,-r*.36),close=True),0x1C2A4A,4); circ(c,8,-r*.95,10,0xF2C230,4)
XB['noor']=specs; XB['pip']=beard; XH['pip']=scap; XH['pipk']=scap
# ------------------------------------------------ the lighthouse
def lh(c,x,y,s=1.,t=0,lit=0.,mode='',k=1.,win=0.,climb=-1):
    """the lighthouse. y: the ground. lamp room centre is 660*s above it. mode: pepper or hat (Mayor Bumble's ideas)"""
    c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-190,-22,190,26),F(0x1A1030,.2))
    w=lambda h:lerp(128,82,h/560)
    p=poly([(-w(0),0),(w(0),0),(w(560),-560),(-w(560),-560)]); pc=mode=='pepper'
    c.drawPath(p,F(0xFFF8EC)); c.save(); c.clipPath(p,True)
    for i in range(3): a=70+i*190; c.drawPath(poly([(-140,-a),(140,-a+34),(140,-a-66),(-140,-a-100)]),F(0xE0563C if not pc else 0x8A6238))
    c.drawRect(skia.Rect.MakeLTRB(-140,-570,-52,10),F(0x201030,.10)); c.restore(); c.drawPath(p,K(OL,7))
    rr(c,-34,-112,68,112,34,0x3F6FB5,6); circ(c,16,-52,5,0xF2C230,2); rr(c,-52,-10,104,16,5,0xC9C3D4,5)
    for i,(a,h) in enumerate(((-26,190),(24,290),(-20,390),(16,480))):
        on=win>0 or climb==i; (glow(c,a,-h,70,0xFFE08A,.7) if on else None); rr(c,a-17,-h-26,34,50,17,0xFFE08A if on else 0x7FA8C8,5)
        if climb==i: c.drawCircle(a,-h-4,9,F(0x4A3A66)); c.drawOval(skia.Rect.MakeLTRB(a-12,-h+4,a+12,-h+24),F(0x4A3A66))
    rr(c,-122,-582,244,26,8,0x4A5A78,6); [c.drawLine(q,-582,q,-626,K(OL,7)) for q in range(-110,111,44)]; c.drawLine(-116,-626,116,-626,K(OL,9))
    if pc: rr(c,-78,-700,156,120,10,0xFFF8EC,6); shp(c,path(('M',-92,-696),('C',-92,-810,92,-810,92,-696),close=True),0xC9CED8,7); [c.drawCircle(a,b,8,F(OL)) for a,b in((-50,-722),(-18,-722),(18,-722),(50,-722),(-34,-748),(0,-752),(34,-748))]
    else:
        if lit>0: glow(c,0,-650,330,LIT,.75*lit)
        rr(c,-70,-716,140,134,8,mix(0x9FC8E0,LIT,lit),6); ell(c,0,-650,34,46,mix(0xDDF1F8,0xFFFFFF,lit),4,0xC9973A); [c.drawLine(q,-716,q,-584,K(OL,5)) for q in(-36,36)]
        shp(c,path(('M',-90,-712),('Q',-60,-800,0,-812),('Q',60,-800,90,-712),close=True),0xE0563C,7); circ(c,0,-820,13,0xF2C230,5); c.drawLine(0,-832,0,-866,K(OL,6))
    if mode=='hat':
        c.save(); c.translate(0,-790-(1-k)*500); c.rotate(sin(t*3)*3); ell(c,0,40,330,52,0x2E2440,8); shp(c,path(('M',-190,34),('L',-216,-330),('Q',0,-376,216,-330),('L',190,34),('Q',0,72,-190,34),close=True),0x2E2440,8); c.drawPath(path(('M',-194,-50),('Q',0,-14,194,-50)),K(0xF2C230,50)); c.restore()
    c.restore()
def beam(c,x,y,a,L=1500,al=.34,sp=.13):
    """two turning beams from the lamp at x,y"""
    for d in(0,pi):
        q=cos(a+d); f=sin(a+d); l=L*abs(q)+120; w=l*sp*(1+.5*f)+20; e=1 if q>0 else -1
        c.drawPath(poly([(x,y-16),(x+e*l,y-w*.6),(x+e*l,y+w),(x,y+16)]),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x,y),(x+e*l,y)],[(int(255*al)<<24)|LIT,LIT])))
        if f>.75: glow(c,x,y,420*(f-.6),0xFFFFFF,round((f-.75)*2.4,2))
# ------------------------------------------------ the ship
def sail(c,x,y0,y1,w,col,puffk,patch=()):
    p=path(('M',x-w*.5,y0),('L',x+w*.5,y0),('Q',x+w*.5+60*puffk,(y0+y1)/2,x+w*.56,y1),('Q',x,y1-26,x-w*.56,y1),('Q',x-w*.4+60*puffk,(y0+y1)/2,x-w*.5,y0),close=True); shp(c,p,col,6); c.save(); c.clipPath(p,True)
    for i in range(int(w/50)+2): c.drawLine(x-w*.6+i*50,y0,x-w*.6+i*50+40*puffk,y1,K(mix(col,0xE0A878,.4),5))
    for a,b,z,cc in patch: c.save(); c.translate(x+a,y0+b); c.rotate(a%17-8); rr(c,-z,-z,2*z,2*z,5,cc,4); [c.drawLine(-z+k*z*.66,-z-5,-z+k*z*.66,-z+5,K(OL,3)) for k in(0,1,2,3)]; c.restore()
    c.restore(); c.drawPath(p,K(OL,6)); c.drawLine(x-w*.55,y0,x+w*.55,y0,K(OL,16)); c.drawLine(x-w*.55,y0,x+w*.55,y0,K(0xB07A4E,8))
def fmate(c,x,y,s,t,talk=0,face=1): duck(c,x,y,s,t,face,talk=talk); c.save(); c.translate(x+22*s*face,y-101*s); c.scale(s*.36*face,s*.36); scap(c,dict(hr=50),t); c.restore()
def ship(c,x,y,s,t,face=1,rot=0,pip='happy',talk=0.,crew=True,lit=True,sails=1.,pose='idle',back=None,look=(.4,0),flag=0x5FB0D8,qk=0.):
    """the post ship; y: the waterline. bow points to the face side"""
    c.save(); c.translate(x,y); c.scale(s*face,s); c.rotate(rot)
    for mx,h in((-60,-640),(150,-560)): c.drawLine(mx,-90,mx,h,K(OL,24)); c.drawLine(mx,-90,mx,h,K(0xB07A4E,13))
    w=sin(t*4)*10; shp(c,path(('M',-60,-640),('Q',-110,-662+w,-150,-634),('Q',-170,-620-w,-200,-634),('L',-196,-584),('Q',-160,-570-w,-140,-584),('Q',-100,-606+w,-60,-590),close=True),flag,5); rr(c,-140,-626+w*.5,34,24,3,0xFFFFFF,3)
    if sails>0: sail(c,-60,-560,-560+350*sails,240,0xFFF6E0,.8,((40,120,28,0xF2668B),(-60,230,24,0x7CC36A))); sail(c,150,-490,-490+290*sails,190,0xFFE9C4,.8,((-20,110,26,0x5FB0D8),(40,210,20,0xFFC928)))
    c.drawLine(300,-150,440,-236,K(OL,22)); c.drawLine(300,-150,440,-236,K(0xB07A4E,11)); shp(c,path(('M',160,-500),('Q',330,-330,430,-232),('L',210,-190),close=True),0xFFF6E0,5) if sails>.5 else None
    if back: back(c)
    if crew: char(c,'pip',-250,-196,.92,1,t,pose=pose,emo=pip,talk=talk,look=look,shadow=False); fmate(c,220,-128,.95,t,qk)
    for i,(q,r) in enumerate(((20,0),(70,8),(46,-32))): c.save(); c.translate(q,-118+r*.3+(-34 if i==2 else 0)); c.rotate(r); rr(c,-32,-44,64,54,18,0xE9D3A0,5); rr(c,-13,-28,26,18,2,0xFFFFFF,3); c.restore()
    h=path(('M',-370,-250),('L',-160,-250),('L',-150,-150),('L',250,-140),('Q',330,-150,372,-190),('Q',350,-20,230,40),('L',-270,40),('Q',-360,-40,-370,-250),close=True); shp(c,h,0xB5653A,8); c.save(); c.clipPath(h,True)
    for k in range(6): c.drawPath(path(('M',-400,-206+k*42),('Q',0,-150+k*42,400,-216+k*42)),K(0x8F4A2A,5))
    c.drawPath(path(('M',-400,-30),('Q',0,10,420,-60),('L',420,90),('L',-400,90),close=True),F(0x3F8A7A)); c.drawPath(path(('M',-400,-30),('Q',0,10,420,-60)),K(OL,6)); c.restore(); c.drawPath(h,K(OL,8))
    c.drawLine(-380,-252,-156,-252,K(OL,22)); c.drawLine(-380,-252,-156,-252,K(0xF2C230,12)); c.drawPath(path(('M',-152,-150),('L',250,-141),('Q',330,-150,372,-190)),K(OL,20)); c.drawPath(path(('M',-152,-150),('L',250,-141),('Q',330,-150,372,-190)),K(0xF2C230,10))
    for q in(-300,-225): rr(c,q-24,-206,48,56,24,0xFFE08A if lit else 0x7FA8C8,6); c.drawLine(q,-206,q,-150,K(OL,4)); (glow(c,q,-178,80,0xFFE08A,.45) if lit else None)
    for q in(-60,50,160): circ(c,q,-84,22,0xFFE08A if lit else 0x7FA8C8,6)
    circ(c,-136,-292,36,0,0) if 0 else None; c.save(); c.translate(-150,-300); c.rotate(sin(t*1.6)*30); [c.drawLine(0,0,46*cos(k*pi/3),46*sin(k*pi/3),K(OL,9)) for k in range(6)]; c.drawCircle(0,0,32,K(OL,13)); c.drawCircle(0,0,32,K(0xC9905C,6)); circ(c,0,0,9,0xF2C230,3); c.restore(); c.drawLine(-150,-264,-150,-250,K(OL,12))
    c.restore()
# ------------------------------------------------ places
def fogimg(col,hi,seed):
    def f(c):
        for cc,dy,q in((col,0,0),(hi,34,1)):
            for i in range(44): x=i*2400/44; r=74+66*h01(seed,i,q); y=170+70*h01(seed,i,3)+dy; [c.drawCircle(x+z,y+q*10,r-q*14,F(cc)) for z in(-2400,0,2400)]
            if not q: c.drawRect(skia.Rect.MakeLTRB(0,200,2400,1400),F(col))
        c.drawRect(skia.Rect.MakeLTRB(0,250,2400,1400),grad(250,900,(hi,col)))
    return surf(2400,1400,f,True)
def tuft(c,a,b,h,col=0x62AE50): [c.drawLine(a,b,a+d,b-h,K(col,4)) for d in(-8,2,12)]
def hilltop(c):
    p=path(('M',-10,900),('C',300,860,700,842,1300,838),('C',1900,838,2300,858,HW+10,900),('L',HW+10,2600),('L',-10,2600),close=True); c.drawPath(p,F(0x8CD06F)); c.drawPath(p,K(OL,5)); c.drawPath(path(('M',LX-40,905),('C',LX-120,960,1300,960,900,1300),('L',1300,1300),('C',1500,1010,LX+60,980,LX+40,905),close=True),F(0xE8CD94))
    for i in range(150):
        a,b=h01(61,i)*HW,875+h01(62,i)*200; tuft(c,a,b,18+6*h01(i))
        if i%5==0: [c.drawCircle(a+7*cos(q*1.26),b-24+7*sin(q*1.26),6,F((0xFFFFFF,0xFFD84A,0xF2A0C0)[i%3])) for q in range(5)]; c.drawCircle(a,b-24,5,F(0xF08A3C))
def signp(c,x,y,s,txt,d=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,0,0,-250,K(OL,30)); c.drawLine(0,0,0,-250,K(0xB07A4E,18)); shp(c,poly([(-170*d,-310),(150*d,-310),(220*d,-250),(150*d,-190),(-170*d,-190)]),0xFFF6E0,7); im=ltext(txt,70,0x3A6FB5,4,0xFFF6E0); ltitle(c,txt,-8*d,-250,70,0x3A6FB5,min(.95,290/im.width()),4); c.restore()
def valley(c):
    p=path(('M',-10,760),('C',500,730,1000,820,1400,800),('C',1700,780,1840,560,2050,540),('C',2280,530,2400,700,HW+10,760),('L',HW+10,2600),('L',-10,2600),close=True); c.drawPath(p,F(0x8CD06F)); c.drawPath(p,K(OL,5)); c.drawPath(path(('M',-10,880),('Q',700,850,1400,900),('Q',2000,930,HW+10,870),('L',HW+10,2600),('L',-10,2600),close=True),F(0x79C062))
    for i in range(100): tuft(c,h01(71,i)*HW,900+h01(72,i)*170,18,0x5FA84E)
def thall(c,x,y,s,t,lit=0):
    """Dustybrook town hall with its clock tower and the mayor's new curtains"""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-240,-330,480,340,4,0xF4EBDD,7); shp(c,poly([(-270,-326),(0,-440),(270,-326)]),0x7A3FA0,7); rr(c,-64,-640,128,300,4,0xF4EBDD,7); shp(c,poly([(-84,-636),(0,-770),(84,-636)]),0x7A3FA0,7); circ(c,0,-560,46,0xFFFFFF,7); c.drawLine(0,-560,0,-594,K(OL,7)); c.drawLine(0,-560,4,-586,K(OL,9))
    for q in(-170,-60,60,170): rr(c,q-38,-270,76,110,8,0xFFE08A if lit else 0x9FC8E0,6); [shp(c,path(('M',q+d*36,-268),('L',q+d*6,-268),('Q',q+d*14,-210,q+d*36,-176),close=True),0xF2668B,4) for d in(-1,1)]
    rr(c,-50,-130,100,140,46,0x6B4A32,6); c.restore()
def roofs(c,lit=1):
    for i,(x,w,h) in enumerate(((120,200,300),(340,170,390),(1010,190,350),(1220,160,270))): building(c,x,w,h,i+1,900,lit=bool(lit))
def lroom(c):
    """the lamp room, with holes for windows"""
    er=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)
    c.drawRect(skia.Rect.MakeWH(RW,2600),F(0xF3E3C4)); [c.drawRoundRect(skia.Rect.MakeXYWH(60+i*304,130,280,480),20,20,er) for i in range(6)]
    for i in range(6): c.drawRoundRect(skia.Rect.MakeXYWH(60+i*304,130,280,480),20,20,K(OL,20)); c.drawRoundRect(skia.Rect.MakeXYWH(60+i*304,130,280,480),20,20,K(0x4F86C6,10)); c.drawLine(200+i*304,132,200+i*304,608,K(OL,9)); c.drawLine(200+i*304,132,200+i*304,608,K(0x4F86C6,3))
    c.drawRect(skia.Rect.MakeLTRB(0,0,RW,96),F(0xE0563C)); c.drawLine(0,96,RW,96,K(OL,8)); [c.drawLine(960,-300,i*240,96,K(0xB03E2C,6)) for i in range(9)]
    c.drawRect(skia.Rect.MakeLTRB(0,650,RW,830),F(0xDDBF94)); c.drawLine(0,650,RW,650,K(OL,7)); [c.drawLine(i*96+20,654,i*96+20,830,K(0xC09E70,4)) for i in range(20)]
    c.drawRect(skia.Rect.MakeLTRB(0,830,RW,2600),F(0xB98A5A)); c.drawLine(0,830,RW,830,K(OL,7)); [c.drawLine(960+(i-8)*110,832,960+(i-8)*230,1080,K(0x96693F,5)) for i in range(17)]; ell(c,960,985,470,64,0xE8607A,6); ell(c,960,985,390,48,0xF7C978,0); ell(c,960,985,300,34,0xE8607A,0)
def desk(c,x,y): rr(c,x-150,y-150,300,24,8,0xC9905C,6); [c.drawLine(x+q,y-126,x+q,y,K(OL,22)) or c.drawLine(x+q,y-126,x+q,y,K(0x8A5A3A,12)) for q in(-128,128)]
def logbook(c,x,y,s=1.,fat=1.): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-90,-22*fat,180,22*fat+4,5,0xE5484D,5); [shp(c,path(('M',0,-20*fat),('Q',d*44,-40-20*fat,d*84,-22*fat),('L',d*84,-10*fat),('Q',d*44,-26*fat,0,-6*fat),close=True),0xFFFDF2,4) for d in(-1,1)]; [c.drawLine(d*22,-30-20*fat+k*8,d*66,-32-20*fat+k*8,K(0x8FA6C8,3)) for d in(-1,1) for k in(0,1)]; c.restore()
def lamp(c,x,y,s,t,lit=1.,dead=False,bulb=True):
    c.save(); c.translate(x,y); c.scale(s,s)
    if lit>0: glow(c,0,-420,620,LIT,.7*lit)
    shp(c,poly([(-90,0),(90,0),(60,-190),(-60,-190)]),0x4A5A78,7); rr(c,-130,-216,260,34,10,0xC9973A,6)
    p=path(('M',-120,-216),('C',-210,-330,-210,-510,-120,-620),('L',120,-620),('C',210,-510,210,-330,120,-216),close=True); c.drawPath(p,F(mix(0xBFDCEB if not dead else 0x9AA3B4,LIT,lit),.92)); 
    if bulb: ell(c,0,-420,56,78,mix(0xE8F2F8 if not dead else 0x5A5A68,0xFFFFFF,lit),5); c.drawPath(path(('M',-20,-370),('L',-12,-430),('L',0,-404),('L',12,-430),('L',20,-370)),K(0xF08A3C if lit else 0x8A8A98,5)); rr(c,-26,-350,52,70,6,0xC9CED8,5)
    c.save(); c.clipPath(p,True)
    for k in range(9): c.drawOval(skia.Rect.MakeLTRB(-230,-650+k*54,230,-600+k*54),K(0xFFFFFF,6,.55))
    c.restore(); c.drawPath(p,K(OL,8)); c.drawPath(path(('M',-150,-330),('Q',-176,-420,-140,-520)),K(0xFFFFFF,14,.8)); rr(c,-130,-650,260,34,10,0xC9973A,6); circ(c,0,-664,16,0xF2C230,5)
    if dead: [c.drawCircle(sin(t*2+i)*30,-640-((t*.5+i*.25)%1)*220,18+26*((t*.5+i*.25)%1),F(0x8A8A98,round(.6*(1-(t*.5+i*.25)%1),2))) for i in range(4)]
    c.restore()
def lever(c,x,y,on): rr(c,x-46,y-300,92,300,12,0x4A5A78,7); rr(c,x-12,y-270,24,180,10,0x2A3246,4); a=y-250 if on else y-110; c.drawLine(x,y-180,x,a,K(OL,18)); c.drawLine(x,y-180,x,a,K(0xC9CED8,9)); circ(c,x,a,26,0xE5484D,6); circ(c,x,y-40,13,0x7CFF8A if on else 0xFF6B6B,4)
_im=_s.IM
def tint(f,w,col):
    def g(c): f(c); mulA(c,w,max(H,1080),col)
    return surf(w,max(H,1080),g,True)
@lc(None)
def IM2(k):
    if k=='hill': return surf(HW,max(H,1080),hilltop,True)
    if k=='val': return surf(HW,max(H,1080),lambda c:(valley(c),roofs(c,0)),True)
    if k=='valn': return surf(HW,max(H,1080),lambda c:(valley(c),roofs(c,1)),True)
    if k=='room': return surf(RW,max(H,1080),lroom,True)
    if k=='fogb': return fogimg(0x7F8CC8,0x9DA9DE,3)
    if k=='fogm': return fogimg(0x9AA6DA,0xB9C4EE,5)
    if k=='fogf': return fogimg(0xB4BFEA,0xDCE3FB,7)
    if k=='plain': return hills(2400,(0x9BD594,0x7FC47F),3,740,True)
    return _im(k)
_s.IM=IM2; IM=IM2
MORN=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffFFEAE0,skia.BlendMode.kModulate))
def moon(c,x=520,y=190): wld(c,.1); glow(c,x,y,290,0xFFF3C4,.45); c.drawCircle(x,y,80,F(0xFFF3C4)); [c.drawCircle(x+a,y+b,r,F(0xE8D9A0)) for a,b,r in((-24,-18,17),(28,14,22),(-10,38,11))]; c.restore()
def hb(c,S,t,m='day',lit=0.,mode='',k=1.,win=0.,climb=-1,sh=None,fog=0.,lh_=True):
    """hilltop: opens the world (and a tint layer); close with he()"""
    n=m=='night'; sky(c,{'day':'day','night':'night','morn':'day','eve':'sunset'}[m]); (moon(c) if n else (wld(c,.12),sun(c,620,190),c.restore()))
    lay(c,'cn' if n else 'cw',.25,-160 if n else -60,dx=-t*12,a=.6 if n else .9); lay(c,'hnight' if n else 'plain',.4,170 if n else 110)
    if fog>0: lay(c,'fogb',.5,1000-520*fog,dx=t*16); lay(c,'fogm',.7,1060-500*fog,dx=-t*24)
    wld(c); c.saveLayer(None,NIGHT if n else MORN if m=='morn' else DUSK if m=='eve' else None); c.drawImage(IM('hill'),0,0,LIN); (sh(c) if sh else None); lh(c,LX,LY,1.,t,lit,mode,k,win,climb)
def he(c,t=0,b=None,al=.3):
    c.restore()
    if b is not None: beam(c,LX,LY-650,b,1500,al)
    c.restore()
def rb(c,S,t,lit=1.,dead=False,fog=0.,on=None,sk='night',front=None,noor=True,bulb=True,book=1.):
    """lamp room: opens the world; close with one restore"""
    n=sk=='night'; sky(c,sk); (moon(c,700,260) if n else None); lay(c,'cn' if n else 'cw',.2,-120,dx=-t*8,a=.6); lay(c,'hnight' if n else 'plain',.3,60)
    if fog>0: lay(c,'fogb',.35,1000-720*fog,dx=t*16); lay(c,'fogm',.5,1060-700*fog,dx=-t*22)
    wld(c); c.saveLayer(None,NIGHT if lit<.5 and n else None); c.drawImage(IM('room'),0,0,LIN); lever(c,330,840,lit>.5 if on is None else on); c.restore(); desk(c,1560,900); logbook(c,1560,752,1.,book); lamp(c,960,965,1.,t,lit,dead,bulb)
    if lit>.5: glow(c,960,545,1100,LIT,.22)
WG=[(220,669),(1105,619),(591,724),(681,724),(1300,699),(779,724),(869,724),(425,579)]
def wb(c,S,t,fog=0.,lit=1.,b=None,shp_=None,win=1,mid=None):
    """the whole valley at night, seen from far away. shp_: drawn between the fog banks. Opens the world; close with one restore"""
    sky(c,'night'); moon(c,380,200); lay(c,'cn',.25,-200,dx=-t*10,a=.55); lay(c,'hnight',.4,60); wld(c); c.saveLayer(None,NIGHT); c.drawImage(IM('valn' if win else 'val'),0,0,LIN); thall(c,730,900,.82,t,win); lh(c,2050,548,.52,t,lit); c.restore()
    if win:
        for gx,gy in WG[:99 if win is True or win==1 else int(win)-1]: glow(c,gx,gy,74,0xFFD978,.75); rr(c,gx-14,gy-18,28,36,5,0xFFF0B0,0)
    if b is not None: beam(c,2050,548-338,b,2300,.36,.1)
    if mid: mid(c)
    c.restore()
    if fog>0: lay(c,'fogb',.8,1100-560*fog,dx=t*14)
    wld(c); (shp_(c) if shp_ else None); c.restore()
    if fog>0: lay(c,'fogm',1.,1160-520*fog,dx=-t*22); lay(c,'fogf',1.15,1200-420*fog,dx=t*30)
    wld(c)
def puffat(c,S,t,x,y,s=.75,emo='happy',**k):
    x=S.tr(t,x) if isinstance(x,list) else x; y=S.tr(t,y) if isinstance(y,list) else y; puff(c,x,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('puff',t),**k); return x,y
def fliers(c,x,y,r,t,n=9):
    for i in range(n): a=t*(1.1+.4*h01(i))+i*2.4; X,Y=x+cos(a)*r*(.3+.7*h01(i,2)),y+sin(a*1.3)*r*(.3+.7*h01(i,3)); g=.5+.5*sin(t*5+i*2); glow(c,X,Y,20,0xE8FF8A,round(.8*g,1)); c.drawCircle(X,Y,4,F(0xF6FFB0))
def lantern(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); glow(c,0,28,110,0xFFD978,.7); c.drawArc(skia.Rect.MakeLTRB(-20,-30,20,20),180,180,False,K(OL,6)); rr(c,-24,-4,48,12,4,0xC8443A,4); rr(c,-20,8,40,44,6,0xFFF0A8,5); shp(c,path(('M',0,18),('Q',12,34,0,46),('Q',-12,34,0,18),close=True),0xF08A3C,0); rr(c,-26,52,52,12,4,0xC8443A,4); c.restore()
def L_lan(c,h): lantern(c,h[0]+4,h[1]+20)
def L_bus(c,h): [(glow(c,h[0]+q,h[1]-10,120,0xFFF3C0,.7),circ(c,h[0]+q,h[1]-10,30,0xC9CED8,5),circ(c,h[0]+q,h[1]-10,21,0xFFFBE0,3)) for q in(-14,48)]
def garl(c,pts,t):
    p=path(('M',*pts[0]),*[('L',*q) for q in pts[1:]]); c.drawPath(p,K(OL,5)); [(glow(c,a,b+10,44,PC[i%6],round(.5+.3*sin(t*6+i*2),1)),circ(c,a,b+10,11,mix(PC[i%6],0xFFFFFF,.35),3)) for i,(a,b) in enumerate(pts)]
def L_par(t): return lambda c,h:garl(c,[(h[0]+cos(k*.75)*52,h[1]-20+sin(k*.75)*44+k*3) for k in range(9)],t)
def L_jar(t): return lambda c,h:(rr(c,h[0]-30,h[1]-66,64,80,14,0xDDF6FF,5),fliers(c,h[0]+2,h[1]-26,24,t,7),rr(c,h[0]-26,h[1]-78,56,15,5,0xC9973A,4))
def L_med(c,h): c.drawPath(path(('M',h[0]-16,h[1]-52),('L',h[0]+4,h[1]),('L',h[0]+24,h[1]-52)),K(0xE5484D,12)); circ(c,h[0]+4,h[1]+8,24,0xFFD84A,5); c.drawPath(poly([(h[0]+4+cos(j*pi/5-1.57)*(15 if j%2==0 else 7),h[1]+8+sin(j*pi/5-1.57)*(15 if j%2==0 else 7)) for j in range(10)]),F(0xFFFFFF))
def fpuff(c,x,y,s,t,k,emo='happy',talk=0.,**kw):
    """Puff with everybody's lights inside. k: how full"""
    glow(c,x,y,(300+220*k)*s,0xFFF0A8,round(.52*k,2)); puff(c,x,y,s,t,emo,talk,col=mix(0xFFFFFF,0xFFF2B0,k),**kw); yy=y+sin(t*2.3)*8*s
    for i in range(int(12*k)): a=i*2.4; r=(30+52*h01(i,6))*s; X,Y=x+cos(a)*r*1.1,yy+36*s+sin(a)*r*.35+(-86*s if i%3==0 else 0); glow(c,X,Y,34*s,PC[i%6] if i%2 else 0xFFE88A,round(.55+.3*sin(t*5+i),1)); c.drawCircle(X,Y,7*s,F(mix(PC[i%6],0xFFFFFF,.5)))
def cow(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); [limb(c,[(q,-90),(q,-8)],24,0xFFFFFF) for q in(-90,-50,60,96)]; b=path(('M',-130,-90),('C',-150,-210,-60,-210,20,-206),('C',130,-204,150,-160,132,-80),('Q',0,-40,-130,-90),close=True); shp(c,b,0xFFFFFF,6); c.save(); c.clipPath(b,True); [c.drawOval(skia.Rect.MakeLTRB(a-w,e-h,a+w,e+h),F(0x2E2A36)) for a,e,w,h in((-70,-170,44,34),(40,-110,40,30),(110,-190,40,32))]; c.restore(); c.drawPath(b,K(OL,6)); c.translate(-150,-196); [shp(c,path(('M',d*34,-34),('Q',d*52,-62,d*40,-74),('Q',d*24,-60,d*18,-40),close=True),0xFFF0CC,4) for d in(-1,1)]; [ell(c,d*58,-18,22,12,0xFFFFFF,4) for d in(-1,1)]; ell(c,0,0,46,50,0xFFFFFF,6); ell(c,0,30,40,26,0xF7B8C4,5); [c.drawCircle(d*13,28,5,F(OL)) for d in(-1,1)]; eyes(c,0,-12,18,10,13,'happy',t,2,(0,.1),bw=0); c.drawPath(path(('M',-14+sin(t*5)*6,42),('Q',sin(t*5)*6,50,14+sin(t*5)*6,42)),K(OL,4)); c.restore()
def scope(c,fn,x=960,y=540,r=430):
    """what somebody sees through the telescope"""
    c.drawRect(skia.Rect.MakeWH(W,H),F(0x0B0820)); c.save(); p=skia.Path(); p.addCircle(x,y,r); c.clipPath(p,True); fn(c); c.restore(); c.drawCircle(x,y,r,K(OL,40)); c.drawCircle(x,y,r,K(0xC9973A,22)); c.drawArc(skia.Rect.MakeLTRB(x-r+50,y-r+50,x+r-50,y+r-50),200,50,False,K(0xFFFFFF,14,.35))
def sheep(c,x,y,s,t,face=1,emo='happy',look=(.3,0),seed=0):
    c.save(); c.translate(x,y+2*sin(t*3+seed)-(abs(sin(t*9+seed))*14 if emo=='laugh' else 0)); c.scale(s*face,s); [c.drawLine(q,-34,q,-2,K(OL,13)) for q in(-34,-12,16,38)]
    for z,cc in((5,OL),(0,0xFFFDF6)): [c.drawCircle(a,b,r+z,F(cc)) for a,b,r in((-46,-66,34),(-14,-88,40),(24,-84,38),(46,-58,30),(0,-52,46))]
    ell(c,66,-90,30,35,0x4A3A4F,5); [ell(c,66+d*32,-104,14,8,0x4A3A4F,4) for d in(-1,1)]; circ(c,60,-122,15,0xFFFDF6,0); circ(c,76,-120,13,0xFFFDF6,0); eyes(c,70,-92,11,9,11,emo,t,seed+1,look,bw=0); mouth(c,70,-72,8,.0,'laugh' if emo=='laugh' else 'happy'); c.restore()
def P_(c,S,t,x,y,s=1.12,pose=None,emo=None,face=1,**k): A(c,S,t,'pip',x,y,s,pose=pose,emo=emo,face=face,**k)
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; ns,ni,lo,ti=map(T,('nosea','night','log','title'))
    if t<ni:
        cam(c,S.tr(t,[(0,(1640,760,1.7)),(0,(1640,430,1.35),5),('E0',(1500,540,1.),1.6),('nosea',(700,620,1.25),1.6),('L3-.2',(1190,690,1.7),.8)]),ww=HW); hb(c,S,t); signp(c,560,960,1.,SEA,-1); [sheep(c,x,y,.95,t,f,'happy',(.3,-.2),i) for i,(x,y,f) in enumerate(((250,960,1),(860,950,-1)))]; duck(c,700+sin(t*.6)*30,985,1.1,t)
        A(c,S,t,'mina',1090,985,1.14,pose=[(0,'idle'),('L3','face'),('E3','up')],emo=[(0,'happy'),('E3','laugh')],look=[(0,(.5,-.7)),('nosea',(-.6,0)),('L3',(.5,0))]); A(c,S,t,'toby',1270,992,1.14,face=[(0,1),('nosea',-1)],pose=[(0,'idle'),('L1','think'),('L3','shrug')],emo=[(0,'happy'),('nosea','surprised'),('L3','happy')],look=(.5,-.5)); he(c)
    elif t<lo:
        k=int((t-ni-1.2)/1.5); lit=ease((t-ni-7.2)/.5); cam(c,S.tr(t,[(ni,(1500,540,1.)),(ni,(1640,470,1.25),8)]),ww=HW); hb(c,S,t,'night',lit,climb=k if 0<=k<4 else -1); [sheep(c,x,960,.95,t,1,'closed',(.3,-.2),i) for i,x in enumerate((900,1060))]; he(c,t,t*.9 if lit>0 else None,.34*lit)
    elif t<ti:
        cam(c,S.tr(t,[(lo,(1300,560,1.4)),('L5-.2',(1360,600,1.9),.8),('E5+.3',(1400,620,1.7),1),('L6+2',(1160,560,1.2),4)]),ww=RW); rb(c,S,t,book=2.6); A(c,S,t,'noor',1330,985,1.14,face=1,pose=[(0,'face'),('L5-.3','hold'),('E5+1','idle')],emo=[(0,'happy'),('L5','sad'),('L6+1','happy')],look=(.6,.1),hold=lambda c,h:(c.save(),c.translate(h[0]+6,h[1]-6),c.rotate(30+sin(t*9)*5),c.drawLine(0,0,0,-56,K(OL,12)),c.drawLine(0,0,0,-56,K(0xF2B70F,6)),c.restore())); c.restore()
    else:
        q=t-ti; cam(c,(1560,235,1.)); hb(c,S,t,'night',1.); [sheep(c,x,950,.9,t,1,'happy',(.3,-.4),i) for i,x in enumerate((1180,2150))]; c.restore(); beam(c,LX,LY-650,t*.8,1500,.4); c.restore(); by=1060; k=max(0,1-q/.7)*600
        char(c,'mina',W/2-600,by+k,1.3,1,t,pose='up',emo='laugh'); char(c,'noor',W/2-400,by+k,1.25,1,t,pose='wave',emo='happy'); char(c,'toby',W/2+640,by+k,1.3,-1,t,pose='up',emo='laugh'); puff(c,W/2-170,840+k,.85,t,'laugh',0,look=(.4,-.4),arms='up')
        title(c,q-.5,TITLE[0],190,170 if CL=='en' else 185,0xFFFFFF,.05,34); title(c,q-1.1,TITLE[1],370,170 if CL=='en' else 200,0xFFD23F,.05,36)
    iris(c,t,S.dur)
def s02(c,S,t):
    T=S.T; pe,ha,sh,le=map(T,('pepper','hat','sheep','leave')); m='pepper' if pe<=t<T('L4')-.3 else 'hat' if ha<=t<T('L5')-.3 else ''; ku=back((t-ha)/.6) if m=='hat' else 1
    cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1330,620,1.3),4),('L1-.1',(1470,680,1.8),.4),('L2-.1',(1290,650,1.5),.5),('pepper-.1',(1600,470,1.05),.4),('L3-.1',(960,690,1.75),0),('L4-.1',(1290,660,1.6),0),('hat-.1',(1600,480,1.),.4),('L5-.1',(840,690,1.75),0),('L6-.1',(1290,650,1.6),0),('sheep',(600,740,1.6),0),('L8-.1',(1290,650,1.7),0),('leave',(1400,560,1.05),.8),('L9-.1',(1600,520,1.15),1.6),('L10-.1',(1480,690,1.9),.8),('L11-.1',(980,660,1.45),.6)]),5*(ha+.35<t<ha+.7),t,ww=HW); hb(c,S,t,'day',mode=m,k=ku); [sheep(c,440+i*150,970+(i%2)*20,1.05,t,1,'laugh' if T('L6')+1.2<t<T('E7')+1.4 else 'happy',(.5,-.2),i) for i in range(3)]
    if m=='pepper': [c.drawCircle(LX+(h01(i,1)-.5)*560+sin(t*3+i)*20,LY-690+((t*.6+h01(i,2))%1)*720,6,F(0x3A2E33)) for i in range(60)]
    if m and t-(pe if m=='pepper' else ha)<.5: q=(t-(pe if m=='pepper' else ha))/.5; [c.drawCircle(LX+cos(i*.7)*200*(q+.3),LY-660+sin(i*.7)*170*(q+.3),70*(1-q)+.1,F(0xFFFFFF,.85)) for i in range(9)]
    if pe+1<t<T('L3')-.1: ltitle(c,ACH,1330,470,90,0xFFE066,back((t-pe-1)/.25),24,-6)
    A(c,S,t,'mina',785,985,1.14,face=1,pose=[(0,'idle'),('pepper','face'),('L4','idle'),('L5','open'),('L11','open')],emo=[(0,'happy'),('pepper','surprised'),('L5','surprised'),('L6','sad'),('L11','happy')],look=(.6,-.1)); A(c,S,t,'toby',960,992,1.14,face=1,pose=[(0,'idle'),('L3','shrug'),('hat','face'),('L5','idle')],emo=[(0,'happy'),('pepper','surprised'),('L4','happy'),('hat','surprised'),('L6','sad'),('L11','happy')],look=(.6,-.1)); puffat(c,S,t,S.tr(t,[(0,890),('L12',1080,.8)]),S.tr(t,[(0,470),('L12',560,.8)]),.8,[(0,'happy'),('pepper','surprised'),('L4','happy'),('L6','sad'),('L11','happy'),('L12','laugh')],look=(.5,.2),arms='up' if t>T('L12') else 'idle')
    A(c,S,t,'mayor',[(0,560),(0,1190,3),('leave+.2',-200,4.)],985,1.18,face=1,pose=[(0,'up'),('L2','open'),('pepper','up'),('L4','pointup'),('hat','up'),('L5','hips'),('L6','tum'),('E6+.8','hips'),('L8','pointup')],emo=[(0,'happy'),('pepper','laugh'),('L4','happy'),('hat','laugh'),('L5','happy'),('L6','laugh'),('L8','happy')]); A(c,S,t,'noor',1480,980,1.12,face=[(0,-1),('L9',1),('L10',-1)],pose=[(0,'idle'),('L1','face'),('L2','idle'),('L9','hug'),('L10','idle'),('L12','up')],emo=[(0,'happy'),('L1','surprised'),('L2+2','surprised'),('L4','sad'),('L11','happy'),('L12','laugh')],look=[(0,(.4,0)),('L9',(.4,-.9)),('L10',(.4,0))]); he(c); iris(c,t,S.dur)
def stairs(c,t):
    c.drawRect(skia.Rect.MakeLTRB(-600,-900,2600,2600),F(0x8C86B8)); [rr(c,-600+j*210+(i%2)*105,-900+i*92,196,80,10,0x9C96C6 if h01(i,j)>.3 else 0x8680B0,0) for i in range(24) for j in range(16)]
    rr(c,1180,-30,150,230,75,0x20285C,10); glow(c,1255,60,60,0xFFF3C4,.8); c.drawCircle(1255,60,26,F(0xFFF3C4)); [c.drawCircle(1200+h01(i,1)*110,20+h01(i,2)*160,3,F(0xFFFFFF)) for i in range(8)]
    for i in range(-3,16): x=i*170; y=1050-i*85; c.drawRect(skia.Rect.MakeLTRB(x,y,x+172,y+1600),F(0xC9B79A if i%2 else 0xBDAA8C)); c.drawLine(x,y,x,y+85,K(OL,6)); c.drawLine(x-6,y,x+172,y,K(OL,20)); c.drawLine(x-6,y,x+172,y,K(0xE3D3B4,10))
    c.drawLine(-600,1050+300-330,2600,1050-1300-330,K(OL,24)); c.drawLine(-600,1050+300-330,2600,1050-1300-330,K(0xC9973A,13))
def sepia(c,t):
    """an old picture, on old paper"""
    c.drawRect(skia.Rect.MakeWH(W,H),F(0xF6E3B8)); [c.drawCircle(h01(i,1)*W,h01(i,2)*H,30+90*h01(i,3),F(0xEBD29C,.35)) for i in range(26)]
def frame(c): p=skia.Path(); p.addRect(skia.Rect.MakeWH(W,H)); p.addRoundRect(skia.Rect.MakeLTRB(90,70,W-90,H-70),40,40); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p,F(0xF6E3B8)); c.drawRoundRect(skia.Rect.MakeLTRB(90,70,W-90,H-70),40,40,K(0xA9743A,9)); [circ(c,x,y,22,0xE5484D,5) for x in(110,W-110) for y in(92,H-92)]
OLD=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffFFE9C0,skia.BlendMode.kModulate))
def tinyship(c,x,y,s,t,crew=True,rot=0,face=1):
    c.save(); c.translate(x,y); c.scale(s*face,s); c.rotate(rot); c.drawLine(0,-60,0,-330,K(OL,18)); c.drawLine(0,-60,0,-330,K(0xB07A4E,9)); sail(c,4,-310,-130,150,0xFFF6E0,.7,((20,70,18,0xF2668B),)); 
    if crew: char(c,'pipk',-90,-40,.9,1,t,pose='wave',emo='laugh',shadow=False)
    h=path(('M',-180,-90),('L',180,-90),('Q',150,30,80,30),('L',-90,30),('Q',-160,20,-180,-90),close=True); shp(c,h,0xB5653A,7); c.drawPath(path(('M',-170,-50),('Q',0,-34,170,-50)),K(0x8F4A2A,5)); c.drawLine(-186,-90,186,-90,K(OL,18)); c.drawLine(-186,-90,186,-90,K(0xF2C230,9)); c.restore()
def waves_(c,t,y0,cols=(0x5FB0E4,0x4A9FDC,0x3F8FD0),x0=-300,x1=2900):
    for j,cc in enumerate(cols): y=y0+j*64; p=skia.Path(); p.moveTo(x0,y+1200); [p.lineTo(x,y+18*sin(x*.012+t*(1.6+j*.4)+j*2)) for x in range(x0,x1,24)]; p.lineTo(x1,y+1200); p.close(); c.drawPath(p,F(cc)); c.drawPath(p,K(0xFFFFFF,5,.6))
def s03(c,S,t):
    T=S.T; ro,pa,le,sa,ba=map(T,('room','past','left','sail','back'))
    if t<ro:
        cam(c,S.tr(t,[(0,(760,560,1.1)),(0,(880,510,1.25),5),('L1-.1',(820,520,1.55),.5)])); wld(c); stairs(c,t); w=t*5 if t<T('L0')+.4 else None; o=min(0,(t-T('L0')-.4))*150; B=lambda i:abs(sin(t*5+i))*16*(w is not None)
        for i,(n,x) in enumerate((('noor',1290),('mina',950),('toby',600))): X=x+o; char(c,n,X+60,1050-math.floor((X)/170)*85+4-B(i)+ (0),1.08,1 if not(n!='toby' and t>T('L0')+2.4) else -1,t+i,walk=w+i if w else None,pose=S.st(t,[(0,'idle'),('E0-2','face')]) if n=='toby' else 'idle',emo=S.st(t,[(0,'happy'),('E0-2','sad')]) if n=='toby' else S.st(t,[(0,'happy'),('L1','laugh')]),talk=S.talk(n,t),shadow=False)
        puffat(c,S,t,800+o*.8,470-o*.4,.78,[(0,'happy'),('L1','scared')],look=(-.3,.4)); c.restore()
    elif t<pa or t>=ba:
        cam(c,S.tr(t,[(ro,(960,540,1.)),(ro,(960,480,1.2),7),('L3-.1',(560,640,1.7),.6),('L4-.1',(1340,640,1.7),.6)]) if t<pa else S.tr(t,[(ba,(1340,640,1.8)),('L10-.1',(700,640,1.65),.6),('L11-.1',(1340,630,1.9),.6),('E11',(1000,560,1.15),2.4)]),ww=RW); rb(c,S,t,book=2.6)
        A(c,S,t,'mina',530,985,1.14,face=1,pose=[(0,'face'),('L3','open'),('E3','idle')],emo=[(0,'surprised'),('L3','happy'),('back','happy'),('E11','laugh')],look=[(0,(.6,-.5)),('L3',(.6,0))]); A(c,S,t,'toby',720,992,1.14,face=1,pose=[(0,'up'),('L3','idle'),('L10','shrug'),('L11','idle')],emo=[(0,'surprised'),('L3','happy'),('L10','surprised'),('L11','happy'),('E11','laugh')],look=[(0,(.6,-.5)),('L3',(.6,0))]); puffat(c,S,t,430,560,.75,[(0,'surprised'),('L3','happy'),('E11','laugh')],look=(.6,-.1)); A(c,S,t,'noor',1330,985,1.14,face=-1,pose=[(0,'idle'),('L4','open'),('back','shy'),('L11','pointup')],emo=[(0,'happy'),('back','sad'),('L10','happy'),('E11','laugh')],look=(.5,.1)); c.restore()
    else:
        sepia(c,t); c.saveLayer(None,OLD)
        if t<le: # a boy, a ship, a hat
            cam(c,S.tr(t,[(pa,(960,560,1.05)),(pa,(960,560,1.15),8)])); wld(c); c.drawRect(skia.Rect.MakeLTRB(-200,-200,2200,820),F(0xCDEBF2)); lay_=[fluffy(c,x+sin(t*.3)*20,y,1.2,0xFFFFFF,.9,i) for i,(x,y) in enumerate(((500,300),(1500,260)))]; waves_(c,t,690,(0x8CC8E4,0x74B8DC)); c.drawPath(path(('M',-200,880),('Q',900,820,2200,900),('L',2200,1300),('L',-200,1300),close=True),F(0xF0CE84)); c.drawPath(path(('M',-200,880),('Q',900,820,2200,900)),K(OL,5)); k=ease((t-T('L5')-2.6)/.8); tinyship(c,1330,870-0,1.3,t,False) if t>T('L5')+2.6 else None; char(c,'noork',620,985,1.3,1,t,emo='happy',look=(.5,0)); CC=t>T('L5')+4.2; XH.pop('pipk',None) if not CC else None; char(c,'pipk',900,990,1.45,1 if int(t*1.2)%2 or t<T('L6') else -1,t,pose='up' if t<T('L6') else 'shrug',emo='laugh' if t<T('L6') else 'surprised',look=(.4,-.2)); XH['pipk']=scap; c.restore()
            if t>T('L6'): [ltitle(c,'?',1080+i*90,330+(i%2)*70+sin(t*3+i)*10,120,0xFFD23F,back((t-T('L6')-.4-i*.3)/.4),24,(i-1)*12) if t>T('L6')+.4+i*.3 else None for i in range(3)]
        elif t<sa: # always left
            cam(c,(960,540,1.)); wld(c); c.drawRect(skia.Rect.MakeLTRB(-200,-200,2200,2600),F(0xA9D88A)); q=t-le; P=[(1500,860),(1500,300),(420,300),(420,860),(1200,860),(1200,560),(700,560)]; pth=path(('M',*P[0]),*[('L',*p_) for p_ in P[1:]]); c.drawPath(pth,K(OL,124)); c.drawPath(pth,K(0xEBD2A0,110)); tot=[math.dist(P[i],P[i+1]) for i in range(6)]; d=min(sum(tot),q*lerp(560,560,0)*sum(tot)/(560*7.2)); i=0
            while i<5 and d>tot[i]: d-=tot[i]; i+=1
            u=d/tot[i]; x,y=lerp(P[i][0],P[i+1][0],u),lerp(P[i][1],P[i+1][1],u); [tree(c,a,b,z) for a,b,z in((960,430,1.),(1700,420,1.3),(230,560,1.2),(620,760,.8),(1010,740,.8),(1720,900,1.1))]; rr(c,1690,120,170,120,8,0xF7DDB4,6); shp(c,poly([(1670,126),(1775,50),(1880,126)]),0xC8553D,6); c.save(); c.translate(1775,190); cup(c,0,0,1.1); c.restore()
            for j in range(1,min(i+1,6)): a,b=P[j]; ltitle(c,LEFT,a+(0 if j in(0,1) else -110 if j in(2,3) else 0),b-(90 if j in(1,2,5,6) else -100),64,0xE5484D,min(1,back((t-le)/.3)),16)
            end=i==5 and u>.98; f=1 if P[i+1][0]>P[i][0] else -1; char(c,'pipk',x,y+46,.95,f,t,walk=None if end else t*9,emo='happy' if not end else 'surprised',pose='idle' if not end else 'shrug',look=(.5,0)); (cow(c,620,640,.8,t) if q>5 else None); c.restore()
        else:
            q=t-sa; cam(c,S.tr(t,[(sa,(960,560,1.1)),(sa,(960,540,1.),6)])); wld(c); c.drawRect(skia.Rect.MakeLTRB(-200,-200,2200,820),F(0xFBD9A8)); glow(c,1400,560,500,0xFFF3C4,.8); c.drawCircle(1400,600,90,F(0xFFE27A)); x=760+q*110; z=max(.35,1.15-q*.09); waves_(c,t,650,(0x8CC8E4,)); tinyship(c,x,770-q*8+sin(t*2)*8,z,t,True,sin(t*1.7)*3); waves_(c,t,740,(0x74B8DC,0x5FA8D0)); c.drawPath(path(('M',-200,940),('Q',300,860,900,1300),('L',-200,1300),close=True),F(0xF0CE84)); c.drawPath(path(('M',-200,940),('Q',300,860,900,1300)),K(OL,5)); char(c,'noork',330,1010,1.35,1,t,pose='wave',emo='happy' if q<5 else 'sad',look=(.6,-.1)); c.restore()
        c.restore(); frame(c)
    for a in(pa,ba): flash(c,max(0,1-abs(t-a)/.35),0xFFF6DC)
    iris(c,t,S.dur)
def tree(c,x,y,s,t=0,col=0x4E9A66): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-9,-70,18,74,4,0x9A6A48,4); [circ(c,a,b,r,col,4) for a,b,r in((-26,-78,28),(26,-78,28),(0,-108,34))]; [c.drawCircle(a,b,r,F(col)) for a,b,r in((-24,-80,24),(24,-80,24),(0,-92,30))]; c.restore()
def cup(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-44,-14,88,46,20,0xFFFFFF,5); ell(c,0,-12,44,13,0xF7B35A,5); [c.drawPath(path(('M',q,-30),('Q',q+12,-46,q,-62)),K(0xFFFFFF,6)) for q in(-16,12)]; c.restore()
def bowl(c,x,y,s,t,steam=True): c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',-52,-26),('L',52,-26),('Q',44,22,0,22),('Q',-44,22,-52,-26),close=True),0x5FB0D8,5); ell(c,0,-27,52,14,0xF08A3C,5); [c.drawPath(path(('M',q,-46),('Q',q+14+sin(t*3)*4,-64,q,-84)),K(0xFFFFFF,6,.7)) for q in(-18,14)] if steam else None; c.restore()
def nightcap(n): return dict(cap=True) if n=='mayor' else {}
def s04(c,S,t):
    T=S.T; co,wa,fo,ma,bo,ck,ho=map(T,('cow','wash','fog','mayor','bong','click','horn')); k=ease((t-fo-.3)/9.5)
    if co<=t<T('E1')+1. : scope(c,lambda c:(sky(c,'night'),lay(c,'hnight',.4,40),c.drawRect(skia.Rect.MakeLTRB(0,760,W,H),F(0x4A6A8A)),cow(c,1010+sin(t)*10,850,1.35 if t<T('E1')-1.3 else 1.35,t))); iris(c,t,S.dur); return
    if wa<=t<T('E2')+1.:
        def f(c): sky(c,'night'); lay(c,'hnight',.4,40); c.drawRect(skia.Rect.MakeLTRB(0,800,W,H),F(0x4A6A8A)); [(c.drawLine(q,860,q,280,K(OL,20)),c.drawLine(q,860,q,280,K(0x8A6A4A,10))) for q in(560,1360)]; c.drawPath(path(('M',560,300),('Q',960,360,1360,300)),K(OL,5)); w=sin(t*2)*16; z=1.; shp(c,path(('M',830,336),('L',1090,336),('L',1130+w,680),('L',1010+w*.6,690),('L',966,470),('L',900+w*.6,690),('L',790+w,680),close=True),0xF7A8C4,7); [circ(c,a+w*.4*(b>500),b,13,0xFFFFFF,0) for a,b in((880,410),(1010,400),(860,520),(1060,530),(850,630),(1080,630),(950,430))]; [rr(c,q,318,14,34,3,0xE9C46A,3) for q in(850,1060)]
        scope(c,f); iris(c,t,S.dur); return
    if fo<=t<ma: cam(c,S.tr(t,[(fo,(1300,560,1.)),('L4-.3',(1500,560,1.12),3)]),ww=HW); wb(c,S,t,k,1.,t*.7); c.restore()
    else:
        lit=1 if t<ck+.12 else 0; cam(c,S.tr(t,[(0,(960,540,1.)),(0,(960,560,1.15),4),(ma,(700,600,1.35)),('bong',(960,540,1.05),.8),('L6-.1',(560,600,1.6),.6),('click',(520,620,1.5),.3),('L7-.4',(1330,610,1.8),.8),('horn',(960,540,1.),0),('L8-.1',(820,640,1.6),.5),('L9-.1',(620,620,1.7),.4)]),7*(ho+.1<t<ho+2.6),t,ww=RW); rb(c,S,t,lit,fog=0 if t<fo else 1,on=lit); c.saveLayer(None,NIGHT if not lit else None)
        A(c,S,t,'mina',1190,985,1.14,face=1 if t<fo else [(0,1),('mayor',-1),('click',1),('horn',-1)],pose=[(0,'face'),('mayor','idle'),('horn','up')],emo=[(0,'happy'),('click','sad'),('horn','surprised')],look=(.5,-.2)); A(c,S,t,'toby',790 if t<ma else 830,992,1.14,face=-1,pose=[(0,'face'),('mayor','idle'),('horn','up'),('L8','point'),('E8','idle')],emo=[(0,'happy'),('click','sad'),('horn','surprised'),('L8','surprised')],look=(.5,-.1)); A(c,S,t,'noor',1350,985,1.14,face=1,pose=[(0,'idle'),('bong','shy'),('L7','hug'),('horn','face')],emo=[(0,'happy'),('bong','sad'),('L7','closed'),('E7','sad'),('horn','surprised')],look=(.5,-.3))
        if t>=ma: A(c,S,t,'mayor',[('mayor',-120),('mayor',480,1.4)],985,1.18,face=[(0,1)],cap=True,pose=[(0,'idle'),('L5','tum'),('bong','idle'),('L6','shrug'),('click-.4','up'),('click+.4','shy'),('horn','face'),('L9','shrug')],emo=[(0,'sad'),('L5','sad'),('bong','surprised'),('L6','sad'),('horn','scared'),('L9','surprised')])
        puffat(c,S,t,S.tr(t,[(0,1560),('mayor',1000,.1)]),S.tr(t,[(0,520),('mayor',330,.1)]) if t<ma else 470,.75,[(0,'happy'),('click','sad'),('horn','scared')],look=(-.4,.2),face=-1) if t<ma else puffat(c,S,t,1580,540,.72,[(0,'happy'),('click','sad'),('horn','scared')],face=-1,look=(.5,.2)); c.restore()
        if bo<t<bo+3: ltitle(c,DING,960,250,110,0xFFE066,back((t-bo)/.3)*(1+.05*sin(t*12)),24,5*sin(t*8))
        if ho+.1<t<ho+3: ltitle(c,WOO,960,300,170,0xFFFFFF,back((t-ho-.1)/.5)*(1+.04*sin(t*26)),30,-5)
        c.restore()
    iris(c,t,S.dur)
def fship(S,t,x,y,s=.62,face=1,rot=None,pip='happy',**k): return lambda c:ship(c,x,y+sin(t*1.3)*12,s,t,face,(sin(t*1.1)*2.5 if rot is None else rot),pip,S.talk('pip',t),**k)
def s05(c,S,t):
    T=S.T; po,be=T('pop'),T('bell'); X=S.tr(t,[(0,-300),(0,470,8),('L3',560,4)])
    inr=T('L0')-.1<=t<T('E0')+.4 or T('L2')-.1<=t<T('E2')+.8 or t>=T('L4')-.1
    if not inr:
        cam(c,S.tr(t,[(0,(1300,560,1.)),(0,(700,600,1.3),5),('L1-.1',(470,560,2.1),0),('L3-.1',(720,600,1.5),0)]),ww=HW); wb(c,S,t,1.,0.,None,fship(S,t,X if t<T('L1') else S.tr(t,[('L1',430),('L1+8',520,8)]),800,.72,1,pose='wave' if t<T('E1')-2 else 'shrug',pip=S.st(t,[(0,'happy'),('L1+3','sad')])),win=0); c.restore()
    else:
        lit=0; cam(c,S.tr(t,[(0,(960,560,1.05)),('L0-.1',(1000,600,1.5),.3),('L2-.2',(1340,610,1.9),0),('L4-.1',(560,600,1.7),0),('L5-.1',(1050,600,1.5),.3),('pop',(760,540,1.15),.3),('L6-.1',(520,610,1.9),0),('L7-.1',(1340,620,1.7),0),('L8-.1',(760,640,1.7),.5),('L9-.1',(1190,620,1.6),.4),('bell',(1100,540,1.15),.4)]),14*(po+.8<t<po+1.4),t,ww=RW)
        fl_=po+.35<t<po+.95 and int(t*22)%2; rb(c,S,t,1. if fl_ else 0.,dead=t>po+.95,fog=1.,on=po+.3<t); c.saveLayer(None,NIGHT)
        A(c,S,t,'mina',S.tr(t,[(0,1190),('bell-.3',1300,.4)]) if 0 else 1190,985,1.14,face=[(0,1),('L4',-1),('L8',-1),('L9',1)],pose=[(0,'up'),('L4','idle'),('L5','point'),('pop','face'),('L7','idle'),('L9','pointup'),('bell','up')],emo=[(0,'laugh'),('L4','scared'),('pop','surprised'),('L7','sad'),('L8','happy'),('bell','angry')],look=(.5,-.2)); A(c,S,t,'toby',830,992,1.14,face=[(0,1),('L4',-1),('L7',1)],pose=[(0,'up'),('L4','point'),('pop','face'),('L7','think'),('L8','up'),('bell','face')],emo=[(0,'surprised'),('L4','scared'),('L7','sad'),('L8','surprised'),('L9','happy')]); A(c,S,t,'noor',1350,985,1.14,face=[(0,1),('L4',-1)],pose=[(0,'face'),('L2','shy'),('L4','idle'),('pop','face'),('L7','shrug'),('L8','idle'),('bell','face')],emo=[(0,'surprised'),('L4','scared'),('L7','sad'),('L8','happy')],look=(.5,-.2)); A(c,S,t,'mayor',500,985,1.18,face=[(0,1),('pop',-1),('pop+1.1',1)],cap=True,pose=[(0,'face'),('L4','up'),('pop','up'),('pop+1.1','face'),('L6','shy'),('L8','idle'),('bell','face')],emo=[(0,'surprised'),('L4','scared'),('pop+1','surprised'),('L6','shy'),('L8','sad'),('bell','happy')]); puffat(c,S,t,1580,540,.72,[(0,'surprised'),('L4','scared'),('L8','happy')],face=-1,look=(.5,.2)); c.restore()
        if po+.9<t<po+2.4: ltitle(c,POP,960,270,170,0xFFE066,back((t-po-.9)/.2),30,-6); [c.drawLine(960+cos(a)*230,545+sin(a)*230,960+cos(a)*320,545+sin(a)*320,K(0xFFE066,12)) for a in(-2.7,-2.1,-1.57,-1.,-.4)]
        c.drawLine(1190+120,96,1310,330+0,K(OL,10)); c.drawLine(1310,96,1310,330,K(0xE9C46A,5)); r=sin(t*13)*26 if t>be else 0; bellicon(c,1310,360,.8,r,0xF2C230)
        if t>be: ltitle(c,DING,820,280,110,0xFFE066,back((t-be)/.3),24,5*sin(t*9))
        c.restore()
    iris(c,t,S.dur)
FOLK=(('gus',330),('bob',545),('rosa',760),('ann',975),('mayor',1190))
def s06(c,S,t):
    T=S.T; br,fi,gl=map(T,('bring','fill','glow')); H_={'gus':L_lan,'bob':L_bus,'rosa':L_par(t),'ann':L_jar(t),'mayor':L_med}
    if t<br-.3:
        n=int(1+(t/ (br-.3))*7); cam(c,S.tr(t,[(0,(780,680,1.5)),(0,(1300,560,1.),br)]),ww=HW); wb(c,S,t,0.35,0.,None,win=2+int(max(0,t-1)/.6)); 
        for i in range(9): u=clamp((t-1.8-i*.35)/4.5); x,y=lerp(900+i*20,1960,u),lerp(890,600,u**1.6)-abs(sin(t*9+i))*8; (glow(c,x,y,70,0xFFE08A,.8),c.drawCircle(x,y,9,F(0xFFF6D0))) if u>0 else None
        c.restore(); iris(c,t,S.dur); return
    k=ease((t-fi-.3)/4.6); px=1460
    cam(c,S.tr(t,[(br-.3,(960,600,1.1)),('L1-.1',(400,660,1.8),.4),('L2-.1',(590,660,1.8),.35),('L3-.1',(800,660,1.8),.35),('L4-.1',(1010,670,1.8),.35),('L5-.1',(1230,640,1.8),.35),('L6-.1',(1120,620,1.3),.5),('L7-.1',(1460,560,1.8),.5),('L8-.1',(1230,640,1.8),.35),('L9-.1',(1460,560,1.7),.35),('fill',(1160,580,1.1),.6),('L10-.1',(1460,560,1.8),.4),('glow',(1300,560,1.),.8),('L11+1',(1450,540,1.2),4)]),ww=HW); hb(c,S,t,'night',0.,win=0,fog=.55)
    for i,(n,x) in enumerate(FOLK):
        gone=t>fi+.4+i*.75; A(c,S,t,n,[(0,x-500),(br-.3,x-260),(br-.3,x,1.1)],985+(i%2)*10,1.13,face=1,pose=S.st(t,[(0,'hold'),(f'L{i+1}','reach'),(f'E{i+1}+.2','hold')]) if not gone else S.st(t,[(0,'idle'),('glow','up')]),emo=[(0,'happy'),('L7','surprised'),('fill','happy'),('glow','laugh')],hold=None if gone else H_[n],look=(.5,-.1),**nightcap(n))
        if 0<t-fi-.4-i*.75<.7: u=(t-fi-.4-i*.75)/.7; a,b=lerp(x+70,px,u),lerp(810,600,u)-140*sin(u*pi); glow(c,a,b,110,PC[i%6],.7); H_[n](c,(a,b))
    A(c,S,t,'mina',1660,985,1.14,face=-1,pose=[(0,'idle'),('L6','shrug'),('fill','point'),('glow','up')],emo=[(0,'happy'),('L6','sad'),('L7','surprised'),('L9','happy'),('glow','laugh')]); A(c,S,t,'toby',1790,992,1.14,face=-1,pose=[(0,'idle'),('fill','up'),('glow','up')],emo=[(0,'happy'),('L6','sad'),('L7','surprised'),('L9','happy'),('glow','laugh')]); A(c,S,t,'noor',1920,985,1.12,face=-1,pose=[(0,'shy'),('glow','face')],emo=[(0,'happy'),('L6','sad'),('L9','happy'),('glow','surprised')])
    c.restore(); fpuff(c,px,600,.95,t,k,S.st(t,[(0,'happy'),('L6','surprised'),('L7','happy'),('L9','happy'),('fill','laugh'),('L10','laugh'),('glow','happy')]),S.talk('puff',t),arms=S.st(t,[(0,'idle'),('fill','up')]),look=(-.3,.1),sq=.05*sin(t*18)*(fi<t<gl)); 
    if t>gl: [c.drawLine(px+cos(a)*190,600+sin(a)*170,px+cos(a)*(250+30*sin(t*4)),600+sin(a)*(230+30*sin(t*4)),K(LIT,12,.8)) for a in [i*pi/6+t*.2 for i in range(12)]]
    c.restore(); iris(c,t,S.dur)
def mapv(c,S,t,k,ang):
    """the fog, seen from above. k: how far along the three left turns"""
    cam(c,(960,540,1.)); c.drawRect(skia.Rect.MakeWH(W,H),F(0x7F8CC8)); [fluffy(c,(h01(i,1)*2300+t*20)%2300-190,h01(i,2)*H+30,1.4+h01(i,3),0x93A0D8,.6,i) for i in range(22)]
    x,y=1000,300; rr(c,x-230,y-90,460,180,8,0x5E2E80,8); c.drawPath(poly([(x-230,y-90),(x+230,y-90),(x+190,y),(x-190,y)]),F(0x8A4FB0)); c.drawLine(x-190,y,x+190,y,K(OL,6)); rr(c,x-52,y-52,104,104,6,0x9A5FC4,7); c.drawLine(x-52,y-52,x+52,y+52,K(OL,5)); c.drawLine(x-52,y+52,x+52,y-52,K(OL,5)); shp(c,poly([(x,y),(x+74,y-26),(x+74,y+6)]),0xF2668B,4)
    lx,ly=1670,820; circ(c,lx,ly,150,0x8CD06F,7); beam(c,lx,ly,t*.9,1900,.4); circ(c,lx,ly,62,0xFFF8EC,7); circ(c,lx,ly,40,0xE0563C,6); fpuff(c,lx,ly-10,.42,t,1.,'laugh')
    P=[(1000,1000),(1000,640),(560,640),(560,900),(1480,900)]; tot=[math.dist(P[i],P[i+1]) for i in range(4)]; seg=min(3,int(k)); f=min(1,k-seg) if k<4 else 1; pts=P[:seg+1]+[(lerp(P[seg][0],P[seg+1][0],f),lerp(P[seg][1],P[seg+1][1],f))]
    p=path(('M',*pts[0]),*[('L',*q) for q in pts[1:]]); c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xffFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap,PathEffect=skia.DashPathEffect.Make([26,30],0))) if len(pts)>1 and k>.02 else None
    X,Y=pts[-1]; c.save(); c.translate(X,Y); c.rotate(ang); shp(c,path(('M',0,-110),('C',58,-50,52,40,40,86),('L',-40,86),('C',-52,40,-58,-50,0,-110),close=True),0xB5653A,8); shp(c,path(('M',0,-84),('C',36,-40,34,30,28,68),('L',-28,68),('C',-34,30,-36,-40,0,-84),close=True),0xE0A46A,5); [shp(c,path(('M',-78,q),('Q',0,q-40,78,q),('Q',0,q+4,-78,q),close=True),0xFFF6E0,6) for q in(-10,46)]; c.restore(); return X,Y
def curl(c,x,y,s,k,a=0):
    """a big arrow turning left"""
    if k<=0: return
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s*back(k),s*back(k)); p=path(('M',60,110),('L',60,10),('Q',60,-60,-10,-60),('L',-40,-60)); c.drawPath(p,K(OL,52)); c.drawPath(poly([(-40,-122),(-126,-60),(-40,2)]),K(OL,20)); c.drawPath(p,K(0xFFD23F,34)); c.drawPath(poly([(-40,-122),(-126,-60),(-40,2)]),F(0xFFD23F)); c.restore()
def s07(c,S,t):
    T=S.T; se,qu,th,on,tw,tr,up,bu=map(T,('see','quack','think','one','two','three','up','bump'))
    if th<=t<up:
        ks=[(on+.7,1.),(tw+.7,2.),(tr+.7,3.)]
        if t<T('L7')-.1: # Toby's idea
            k=.35; q=clamp((t-T('L6'))/(T('E6')-T('L6'))); mapv(c,S,t,k,0); c.drawRect(skia.Rect.MakeWH(W,H),F(0x1A1450,.45)); by=1010; char(c,'toby',330,by,1.9,1,t,pose='pointup' if t>T('L6') else 'think',emo='happy' if t>T('L6')+1 else 'surprised',talk=S.talk('toby',t),look=(.6,-.3)); [curl(c,x,430,1.3,(q-a)*9,-90*i) for i,(x,a) in enumerate(((820,.22),(1130,.36),(1440,.5)))]
            if q>.78: ltitle(c,'=',1130,640,150,0xFFFFFF,back((q-.78)*9),26); c.save(); c.translate(1130,850); z=1.5*back((q-.82)*9) if q>.82 else .01; c.scale(z,z); p=path(('M',-130,0),('L',60,0)); c.drawPath(p,K(OL,52)); c.drawPath(poly([(50,-62),(136,0),(50,62)]),K(OL,20)); c.drawPath(p,K(0x7CFF8A,34)); c.drawPath(poly([(50,-62),(136,0),(50,62)]),F(0x7CFF8A)); c.restore()
        else:
            k=S.tr(t,[(th,.35),('one+.3',1.,.6),('one+1',2.,1.7),('two+.7',2.,.01),('two+.8',3.,1.9),('three+.8',3.,.01),('three+1.2',4.,3.2)]) if 0 else .35
            k=lerp(.35,1.,ease((t-on-.2)/.6)); k=k+ease((t-on-.9)/1.5) if t<tw+.1 else 2.+ease((t-tw-.5)/1.6) if t<tr+.1 else 3.+ease((t-tr-.7)/3.6); k=k if t>on+.2 else .35
            a=-90*ease((t-on-.6)/.5)-90*ease((t-tw-.2)/.5)-90*ease((t-tr-.3)/.5); X,Y=mapv(c,S,t,k,a)
            [curl(c,x,y,.9,clamp((t-m-.05)/.3)*(1-clamp((t-m-2.)/.3)),r) for m,x,y,r in((on,1240,700,0),(tw,400,560,-90),(tr,420,1000,-180))]; [ltitle(c,LEFT,330 if i else 1420,250 if i!=2 else 760,130 if CL=='en' else 150,0xFFD23F,back((t-m)/.25),30,-6) if m<t<m+1.9 else None for i,m in enumerate((on,tw,tr))]
            if t<on: by=1010; char(c,'mina',330,by,1.8,1,t,pose='up',emo='laugh',talk=S.talk('mina',t)); char(c,'toby',620,by,1.7,1,t,pose='shy',emo='laugh')
    elif t<se or T('L3')-.1<=t<T('E3')+.4 or T('L5')-.1<=t:
        if t>=up:
            q=t-up; D=bu-up; u=clamp(q/D); cam(c,S.tr(t,[(up,(900,600,1.1)),(up,(1500,560,1.1),D*.6),('bump',(1850,520,1.5),.5)]),14*max(0,1-abs(t-bu-.25)/.35),t,ww=HW)
            if t<bu: x=lerp(200,1500,ease(u*1.0)); y=800; ship_=lambda c:(ship(c,x,y+sin(t*1.3)*12-(max(0,x-1250)*.0),.62,t,1,sin(t*2)*3-6*u,'laugh',.4,pose='up',qk=abs(sin(t*8))),)
            else: k=ease((t-bu)/.35); ship_=None; sx,sy,r=lerp(1500,1800,k),lerp(790,628,k),lerp(-10,-9,k)+4*sin((t-bu)*14)*math.exp(-(t-bu)*3)
            wb(c,S,t,1.,0.,None,ship_,mid=None if t<bu else (lambda c:ship(c,sx,sy,.42,t,1,r,'laugh' if t>bu+.6 else 'surprised',0,pose='up',qk=1))); beam(c,2050,548-338,t*.9,2300,.36,.1); fpuff(c,2050,205,.34,t,1.,'laugh')
            ox,oy=730+sin(t*2)*0,900-.82*790; c.save(); c.translate(ox,oy-0); owl(c,0,-30,.62,t*(1 if 0 else .2),0); c.restore()
            if t<bu: pass
            elif t<bu+1.8: ltitle(c,BUMP,1560,380,110,0xFFE066,back((t-bu-.1)/.25),24,-8); [c.drawCircle(1800+(i-6)*42,630-abs(sin(i))*90*(1-abs((t-bu)-.5)),14,F(0x8CD06F)) for i in range(13)] if t<bu+.9 else None
            c.restore()
        else:
            cam(c,S.tr(t,[(0,(960,540,1.)),(0,(960,520,1.2),3),('L1-.1',(960,520,1.7),.4),('L3-.1',(1180,600,1.6),0),('L5-.1',(500,610,1.8),0)]),ww=RW); rb(c,S,t,1.,fog=1.,on=False,bulb=False) if 0 else rb(c,S,t,0.8,fog=1.,on=False,bulb=False); fc=1 if sin(t*2.2)>0 else -1; fpuff(c,960,545,.98*max(.35,abs(sin(t*2.2)))**.0,t,1.,S.st(t,[(0,'laugh'),('L1','surprised'),('L3','surprised')]),S.talk('puff',t),face=fc,rot=0,look=(.2,0),arms='up'); beam(c,960,540,t*2.2,1500,.22,.3)
            A(c,S,t,'toby',740+sin(t*2.2)*20,992,1.14,face=1,pose='reach',emo=[(0,'happy'),('L1','laugh'),('L3','scared')],look=(.5,-.4)); A(c,S,t,'mina',1200,985,1.14,face=[(0,-1),('L3',1)],pose=[(0,'up'),('L3','up')],emo=[(0,'laugh'),('L3','scared')]); A(c,S,t,'noor',1370,985,1.14,face=[(0,-1),('L3',1)],pose=[(0,'face'),('L3','up')],emo=[(0,'happy'),('L3','scared')]); A(c,S,t,'mayor',470,985,1.18,cap=True,face=1,pose=[(0,'idle'),('L3','face'),('L5','wave')],emo=[(0,'happy'),('L3','scared'),('L5','sad')],tears=t>T('L5')); c.restore()
    else:
        cam(c,S.tr(t,[(se,(560,600,1.6)),('quack',(640,640,2.1),.3),('L4-.1',(560,590,1.9),0)]),ww=HW); wb(c,S,t,1.,0.,None,fship(S,t,560 if t<T('L3') else 620,800,.8,1,pip=S.st(t,[(0,'laugh'),('L4','scared')]),pose=S.st(t,[(0,'up'),('L2+1','point'),('L4','shrug')]),qk=1 if qu<t<qu+.4 or qu+.6<t<qu+1 else 0)); beam(c,2050,548-338,t*.9,2300,.36,.1); c.restore()
    iris(c,t,S.dur)
def gshipn(c,t,x=700,rot=-3,**k): return lambda c:ship(c,x,905,.92,t,1,rot,**k)
def s08(c,S,t):
    T=S.T; pl,hu,cr=map(T,('plank','hug','cry')); on=t<pl+1.; kx=S.tr(t,[('plank',620),('plank+.9',1110,1.4)]); 
    cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1100,560,1.1),4),('plank',(900,560,1.25),1),('L1-.1',(1120,640,1.6),.6),('L2-.1',(1330,650,1.9),.6),('L3-.1',(1120,650,1.9),.4),('L4-.1',(1330,650,1.9),0),('L5-.1',(1120,650,2.),0),('hug',(1230,640,1.6),.6),('L6-.1',(1230,620,1.8),1),('L6+5',(1400,520,1.05),3),('L7-.1',(1230,650,1.9),0),('cry',(1620,600,1.6),0)]),ww=HW); hb(c,S,t,'night',0.,fog=.6,sh=gshipn(c,t,crew=False,sails=.35))
    if t>pl: k=back((t-pl)/.5); c.save(); c.translate(900,800); c.rotate(-60+88*min(1,k)); rr(c,0,-9,250,20,5,0xC9905C,5); c.restore()
    fmate(c,1015 if t>pl+1.6 else 905,985 if t>pl+1.6 else 800,1.05,t,0,1)
    hg=ease((t-hu)/.7)
    if t>pl+.2: 
        P_(c,S,t,kx+32*hg if t>pl+2 else kx,S.tr(t,[('plank',800),('plank+1.2',985,1.1)]),1.14,pose=[(0,'idle'),('L1','open'),('E1','idle'),('L3','face'),('L5','shy'),('hug','hug'),('hug+3.4','idle'),('L6','open'),('L8','shrug')],emo=[(0,'happy'),('L1','happy'),('L3','surprised'),('L5','shy'),('hug','closed'),('hug+3.4','happy'),('L8','shy')],look=(.5,0),tears=T('L3')+1<t<T('L6'))
    A(c,S,t,'noor',S.tr(t,[(0,1330),('hug',1262,.6),('hug+3.4',1330,.6)]),985,1.13,face=-1,pose=[(0,'shy'),('L2','hips'),('E2','shy'),('L4','idle'),('hug','hug'),('hug+3.4','idle'),('L7','open'),('E7','idle')],emo=[(0,'surprised'),('L2','happy'),('L4','happy'),('hug','closed'),('hug+3.4','happy'),('L8','laugh')],tears=T('L2')<t<T('L6'),look=(.5,0))
    if hg>.5: hearts(c,1200,640,t-hu-.3,10)
    for i,(n,x) in enumerate((('mina',1520),('toby',1640),('mayor',1800),('gus',1950),('rosa',2080))): A(c,S,t,n,x,985+(i%2)*8,1.13,face=-1,pose=[(0,'face' if i%2 else 'idle'),('hug','shy'),('L8','idle'),('cry','face' if n=='mayor' else 'idle'),('L10','shrug' if n=='mayor' else 'idle')],emo=[(0,'surprised'),('L2','happy'),('hug','happy'),('cry','sad' if n=='mayor' else 'happy'),('E10','laugh' if n!='mayor' else 'shy')],tears=n=='mayor' and t>T('L6')+3,**nightcap(n))
    c.restore(); fpuff(c,1700,520 if t<cr else S.tr(t,[('cry',520),('cry+.4',590,.6)]),.72,t,1.,S.st(t,[(0,'surprised'),('L2','happy'),('hug','laugh'),('L6','happy'),('E10','laugh')]),S.talk('puff',t),face=-1 if t<cr else 1,look=(.5,.4)); c.restore()
    if t>T('L6')+4.6 and t<T('L7')-.1: k=ease((t-T('L6')-4.6)/1.4)*(1-ease((t-T('L7')+.6)/.5)); x,y=W*.47,H*.17; glow(c,x,y,150*k+1,LIT,.8*k); z=26*k*(1+.15*sin(t*5)); c.drawPath(poly([(x+cos(j*pi/4)*z*(1.5 if j%2==0 else .5),y+sin(j*pi/4)*z*(1.5 if j%2==0 else .5)) for j in range(8)]),F(0xFFFBE0)) if k>.02 else None
    iris(c,t,S.dur)
def letter(c,h,col=0xFFF6E0,big=1.): c.save(); c.translate(h[0]+6,h[1]-20); c.rotate(-8); c.scale(big,big); rr(c,-44,-32,88,62,5,col,5); c.drawPath(path(('M',-42,-30),('L',0,6),('L',42,-30)),K(OL,4)); circ(c,0,4,9,0xE5484D,3); c.restore()
def paper(c,h): c.save(); c.translate(h[0]+10,h[1]-34); c.rotate(-5); rr(c,-46,-60,92,116,4,0xFFFDF2,5); [c.drawLine(-32,-42+i*18,32-(i==4)*24,-42+i*18,K(0x8FA6C8,4)) for i in range(5)]; c.restore()
def sack(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',-60,0),('C',-96,-60,-70,-120,-26,-136),('L',-34,-164),('L',34,-164),('L',26,-136),('C',70,-120,96,-60,60,0),close=True),0xE9D3A0,6); c.drawLine(-28,-138,28,-138,K(0xE5484D,12)); rr(c,-30,-86,60,42,4,0xFFFFFF,4); c.drawPath(path(('M',-28,-84),('L',0,-60),('L',28,-84)),K(OL,4)); c.restore()
def s09(c,S,t):
    T=S.T; po,la,ch=map(T,('post','last','cheer')); BB=t>ch
    cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1000,560,1.1),4),('L1-.1',(980,650,1.8),.4),('E1+.2',(1100,560,1.05),.5),('L2-.1',(1270,660,1.6),.5),('L3-.1',(980,650,1.7),.4),('post',(1300,600,1.2),.5),('L4-.1',(1640,640,1.9),.4),('L5-.1',(1290,680,1.8),0),('L6-.1',(1640,640,2.),0),('L7-.1',(1800,650,1.8),.4),('L8-.1',(1430,680,1.9),0),('L9-.1',(980,650,1.8),0),('last',(1130,640,1.6),.6),('L11-.1',(980,650,1.8),.4),('L12-.1',(1640,640,1.6),0),('L13-.1',(1150,660,1.9),0),('L14-.1',(1620,600,1.4),0),('cheer',(1400,540,1.),.6)]),ww=HW); hb(c,S,t,'morn',sh=gshipn(c,t,600,lit=False,crew=False,sails=.35)); fmate(c,820,985,1.05,t,0,-1 if t<T('L1') else 1); [sack(c,x,985+(i%2)*14,.95) for i,x in enumerate((700,1060 if t<la else 560))]
    P_(c,S,t,960,985,1.14,pose=[(0,'face'),('L1','shrug'),('L2','idle'),('L3','face'),('post','up'),('L4','idle'),('L9','point'),('E9','idle'),('L11','pointup'),('cheer','up')],emo=[(0,'surprised'),('L2','happy'),('L3','shy'),('post','happy'),('L11','shy'),('L12','happy'),('cheer','laugh')],face=[(0,-1),('L1',1)],look=(.5,.1),bob=20*abs(sin(t*7))*BB)
    A(c,S,t,'noor',1130,980,1.12,face=[(0,-1),('post',1),('last',-1),('L12',1)],pose=[(0,'idle'),('last','shy'),('E10+.4','hug'),('L12','idle'),('L13','face'),('L14','idle'),('cheer','up')],emo=[(0,'happy'),('L10+3','happy'),('E10','closed'),('L11','laugh'),('L12','surprised'),('L14','happy'),('cheer','laugh')],hold=paper if la<=t<T('E10')+.4 else None,look=(.5,.1),tears=T('L10')+4<t<T('L11'),bob=20*abs(sin(t*7+1))*BB)
    rd=lambda n,i,a,b:dict(hold=(lambda c,h:letter(c,h)) if po+.4+i*.2<t<T(a) else paper if T(a)<=t<T(b) else None)
    for i,(n,x,f,kw) in enumerate((('mina',1290,1,{}),('toby',1430,-1,rd('toby',0,'L8','L10')),('mayor',1640,-1,rd('mayor',1,'L4','L7')),('gus',1800,-1,rd('gus',2,'L7','L8')),('ann',1940,-1,rd('ann',3,'L12','L13')),('bob',2070,-1,rd('bob',1,'L12','L13')))):
        h=kw.get('hold'); A(c,S,t,n,x,985+(i%2)*8,1.13,face=f if not(n=='mina' and t<po) else -1,pose='shy' if h else S.st(t,[(0,'idle'),('L1','shrug' if i%2 else 'idle'),('L2','point' if n=='mina' else 'idle'),('E2','idle')]+([('L6','up'),('L7','shy'),('L12','up'),('L13','idle'),('L14','pointup')] if n=='mayor' else [])+([('E7','up'),('E7+1','idle')] if n=='gus' else [])+[('cheer','up')]),emo=S.st(t,[(0,'happy')]+([('L6','scared'),('L7','shy'),('L12','happy')] if n=='mayor' else [('L6','surprised' if n=='mina' else 'happy'),('L7','happy')])+([('L8','surprised'),('L9','laugh')] if n=='toby' else [])+[('cheer','laugh')]),look=(.4,.2) if h else (.5,0),bob=20*abs(sin(t*7+i))*BB,**kw)
    puffat(c,S,t,1540,470,.8,[(0,'happy'),('L1','laugh'),('L6','laugh'),('L10','happy'),('E10','sad'),('L11','happy'),('cheer','laugh')],face=-1,look=(.4,.4),arms='up' if BB else 'idle'); he(c)
    if BB: [(lambda k,x:(c.save(),c.translate(x+sin(t*2+i)*30,k*(H+80)-40),c.rotate(t*130+i*40),rr(c,-20,-14,40,28,3,(0xFFFDF2,0xF7D0DC,0xCDEBF2)[i%3],3),c.drawPath(path(('M',-19,-13),('L',0,3),('L',19,-13)),K(OL,3)),c.restore()))((t*.25+h01(i,1))%1,h01(i,2)*W) for i in range(26)]
    iris(c,t,S.dur)
def submarine(c,x,y,s,t,k):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,-900,500,4)); c.translate(0,(1-k)*420); c.drawPath(path(('M',60,-200),('L',60,-360),('Q',60,-392,26,-392),('L',4,-392)),K(OL,38)); c.drawPath(path(('M',60,-200),('L',60,-360),('Q',60,-392,26,-392),('L',4,-392)),K(0x7CC36A,24)); ell(c,2,-392,14,22,0xDDF1F8,6); c.drawCircle(-2+4*sin(t*2),-392,6,F(OL)); rr(c,-70,-268,150,120,26,0x7CC36A,7); ell(c,0,-70,330,120,0x7CC36A,8); [c.drawCircle(a,b,22,F(0xF2A0C0)) for a,b in((-250,-60),(260,-80),(-140,-140),(150,-150))]; [(circ(c,q,-76,40,0xFFE08A,9),puff(c,q,-68,.22,t+q,'happy') if 0 else duck(c,q-6,-40,.62,t+q,1 if int(t+q)%2 else -1)) for q in(-120,0,120)]; c.restore()
    [ (circ(c,a,-6+abs(a)*.02,r,0x8A5F3E,5)) for a,r in((-330,34),(-260,42),(-180,30),(200,32),(280,44),(340,28))] if k>.02 else None; [c.drawCircle(a,-8,r-5,F(0x9A6B46)) for a,r in((-330,34),(-260,42),(280,44))] if k>.02 else None; c.restore()
def table(c,x,y,w,t):
    p=poly([(x-w,y-150),(x+w,y-150),(x+w+10,y-60),(x-w-10,y-60)]); [c.drawLine(x+d*(w-40),y-70,x+d*(w-40),y+16,K(OL,26)) or c.drawLine(x+d*(w-40),y-70,x+d*(w-40),y+16,K(0x8A5A3A,15)) for d in(-1,1)]; c.drawPath(p,F(0xFFFFFF)); c.save(); c.clipPath(p,True); [c.drawRect(skia.Rect.MakeXYWH(x-w-10+i*60,y-150+j*30,60,30),F(0xF2668B,.7)) for i in range(int(w/30)+1) for j in range(3) if (i+j)%2]; c.restore(); c.drawPath(p,K(OL,6))
def s10(c,S,t):
    T=S.T; su,lo,sh,sb=map(T,('supper','log','shine','sub'))
    hs=lambda c:(ship(c,640,905,.92,t,1,0,crew=False,sails=0.,lit=True),rr(c,336,600,44,84,6,0xA9705A,5),[c.drawCircle(358+sin(t+i)*14,585-((t*.3+i/4)%1)*200,16+26*((t*.3+i/4)%1),F(0xFFFFFF,round(.7*(1-(t*.3+i/4)%1),2))) for i in range(4)],garl(c,[(585+193*i/5,322+72*i/5+90*(i/5)*(1-i/5)) for i in range(6)]+[(778+260*i/6,394+290*i/6+120*(i/6)*(1-i/6)) for i in range(1,7)],t)) 
    if t<lo:
        cam(c,S.tr(t,[(0,(700,560,1.15)),(0,(760,560,1.),5),('supper',(1460,640,1.15),1.),('L1-.1',(1290,700,1.8),.5),('L2-.1',(1690,690,1.8),.5),('E2+.2',(1450,560,1.05),.4)]),ww=HW); hb(c,S,t,'eve',0.,sh=hs)
        for i,(n,x,f) in enumerate((('gus',1090,1),('pip',1250,1),('noor',1410,-1),('mina',1560,1),('mayor',1730,-1),('toby',1890,-1))):
            A(c,S,t,n,x,960,1.1,face=f,pose=S.st(t,[(0,'idle'),('L1','up' if n=='pip' else 'idle'),('E1','idle'),('L2','pointup' if n=='mayor' else 'idle')]),emo=S.st(t,[(0,'happy'),('L1','laugh' if n=='pip' else 'happy'),('E2+.3','laugh' if n!='mayor' else 'surprised')]),look=(.4,.2),shadow=False)
        table(c,1490,1040,480,t); [bowl(c,x,905,.85,t) for x in(1100,1260,1420,1570,1720,1880)]; fmate(c,2080,985,1.05,t,0,-1); puffat(c,S,t,1990,560,.78,'happy',face=-1,look=(.4,.4)); he(c)
    elif t<sh:
        cam(c,S.tr(t,[(lo,(1150,540,1.1)),(lo,(1330,580,1.5),6),('L4-.2',(1370,610,1.9),.6)]),ww=RW); rb(c,S,t,1.,fog=0,book=.7,bulb=True); A(c,S,t,'noor',1330,985,1.14,face=1,pose=[(0,'hold'),('E4+.3','hug')],emo=[(0,'happy'),('E4','laugh')],look=(.6,.1),hold=(lambda c,h:(c.save(),c.translate(h[0]+6,h[1]-6),c.rotate(30+sin(t*9)*5),c.drawLine(0,0,0,-56,K(OL,12)),c.drawLine(0,0,0,-56,K(0xF2B70F,6)),c.restore())) if t<T('E4')+.3 else None); A(c,S,t,'pip',1110,985,1.12,face=1,pose='idle',emo='happy') ; c.restore()
    elif t<sb: cam(c,S.tr(t,[(sh,(1700,440,1.35)),(sh,(1300,560,1.),9)]),ww=HW); wb(c,S,t,.62,1.,t*.6,mid=None); c.restore(); [ (lambda k:None)(0) ]
    else:
        k=back((t-sb-.4)/1.2) if t>sb+.4 else 0; cam(c,S.tr(t,[(sb,(1150,600,1.15)),('L6-.1',(1430,650,1.6),.5),('L7-.1',(1560,640,1.7),.5),('E7+.4',(1200,560,1.05),1.2)]),6*(sb+.3<t<sb+1.4),t,ww=HW); hb(c,S,t,'night',1.,fog=.45); submarine(c,850,1000,1.,t,min(1.04,max(0,k)))
        for i,(n,x) in enumerate((('mina',1290),('toby',1420),('noor',1560),('pip',1700),('mayor',1850))): A(c,S,t,n,x,985+(i%2)*8,1.13,face=-1 if not(n=='toby' and T('L6')-.1<t<T('E6')) else 1,pose=[(0,'face' if i%2==0 else 'up'),('L6','shrug' if n=='toby' else 'idle'),('L7','open' if n=='noor' else 'idle'),('E7+.4','up' if i%2 else 'wave')],emo=[(0,'surprised'),('L7','happy'),('E7+.3','laugh')],**nightcap(n))
        puffat(c,S,t,1130,470,.78,[(0,'surprised'),('L7','laugh')],face=-1,look=(.4,.5)); c.restore(); beam(c,LX,LY-650,t*.8,1500,.3); c.restore()
    iris(c,t,S.dur)
def s11(c,S,t):
    T=S.T; cr=T('cred'); cam(c,(1500,530,1.)); hb(c,S,t,'night',1.,sh=lambda c:ship(c,900,905,.8,t,1,2*sin(t*2),crew=False,sails=.35)); he(c,t,t*1.1)
    for i,(n,x) in enumerate((('gus',-860),('rosa',-740),('noor',-560),('pip',-420),('mina',-250),('toby',330),('mayor',470),('ann',800),('bob',900))): k=back(clamp((t-.3-i*.1)/.5)); char(c,n,W/2+x,1040+(1-k)*500+(i%2)*14,1.12,1 if x<80 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0)
    fmate(c,W/2-90,1045-20*abs(sin(t*5)),1.2,t,.5*abs(sin(t*6))); fpuff(c,W/2+120,850+sin(t*2)*20,.8,t,1.,'laugh',.4,arms='up'); k=t-int(t/6)*6
    if t<cr: title(c,t-.4,ENDT[0],250,190,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],150,88,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,245,50,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,245,50,0xFFFFFF,1,14)
        D=T('E0')-T('L0'); [curl(c,W/2-200+i*200,430,.75,(q-D*a)/.3,-90*i) for i,a in enumerate((.42,.55,.7))]
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
