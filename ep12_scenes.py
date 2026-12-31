from kit import *
INK=0x2E2658
def lt(c,s,x,y,z,col=INK): text(c,s,x,y,z,col) if CL=='en' else ltitle(c,s,x,y-z*.32,int(z*1.02),col,1,0)
def rng(S,a,b): return S.T(b)-S.T(a)
KN={'en':'KNOCK! KNOCK!','hi':'ठक! ठक!','pa':'ਠੱਕ! ਠੱਕ!'}[CL]; TH_={'en':'THUD!','hi':'धड़ाम!','pa':'ਧੜਾਮ!'}[CL]; AT={'en':'ATCHOO!','hi':'आक छूँ!','pa':'ਆਛੀਂ!'}[CL]; SP={'en':'SPLOSH!','hi':'छपाक!','pa':'ਛਪਾਕ!'}[CL]; FL={'en':'FLUMP!','hi':'धप्प!','pa':'ਧੱਪ!'}[CL]
SG={'en':('Please be gentle.','We live here.'),'hi':('प्यार से छूना।','हम यहाँ रहते हैं।'),'pa':('ਪਿਆਰ ਨਾਲ ਛੂਹਣਾ.','ਅਸੀਂ ਇੱਥੇ ਰਹਿੰਦੇ ਹਾਂ.')}[CL]
MID=1720
# ------------------------------------------------ the snowy town
def snowtown(c):
    town(c,[]); rr(c,1620,560,160,240,60,0x3E9C98,6); c.drawLine(1700,562,1700,800,K(OL,5)); [c.drawCircle(1700+d*16,690,6,F(0xF2C230)) for d in(-1,1)]; W_,G=0xFFFFFF,0xEAF1FC; x=-40; i=0
    c.drawRect(skia.Rect.MakeLTRB(0,798,TW,2600),F(G)); [ell(c,q*150+40*h01(11,q),812+8*h01(12,q),130,30,W_,0) for q in range(25)]; c.drawLine(0,846,TW,846,K(0xC4D4EE,5)); [c.drawOval(skia.Rect.MakeLTRB(a-90,b-7,a+90,b+9),F(0xD3E0F4,.8)) for a,b in((h01(3,j,1)*TW,880+h01(3,j,2)*190) for j in range(60))]; [c.drawCircle(h01(4,j)*TW,860+h01(5,j)*220,4,F(W_)) for j in range(160)]
    while x<TW-60:
        w=210+int(120*h01(7,i)); h=330+int(190*h01(8,i))
        if 1380<x+w and x<2010:
            if x<1390: w=1390-x
            else: x=2010; i+=1; continue
        if w>90:
            w2=min(w,TW-x); y=800-h; k=i%3
            p=path(('M',x-14,y-4),('L',x+w2/2,y-w2*.42-6),('L',x+w2+14,y-4)) if k==0 else path(('M',x-6,y-20),('L',x+30,y-88),('L',x+w2-30,y-88),('L',x+w2+6,y-20)) if k==1 else path(('M',x-6,y-24),('C',x+8,y-134,x+w2-8,y-134,x+w2+6,y-24))
            c.drawPath(p,K(0xB8C8E4,34)); c.drawPath(p,K(W_,25))
        x+=w+(10 if w>90 else 0); i+=1
    p=path(('M',1380,330),('L',1700,186),('L',2020,330)); c.drawPath(p,K(0xB8C8E4,36)); c.drawPath(p,K(W_,27)); [ell(c,q,520,30,14,W_,4,0xB8C8E4) for q in(480,1200,2230,2950)]
def attic(c):
    c.drawRect(skia.Rect.MakeLTRB(-400,-500,2400,850),F(0xC48F62)); [c.drawLine(-400,q,2400,q,K(0xA9764C,6)) for q in range(-460,850,74)]
    for a,b in((-400,560),(1360,2400)): c.drawPath(path(('M',a,-500),('L',b,-500),('L',b if a<0 else a,-500),('L',b-560 if a<0 else a+640,850),('L',a if a<0 else b,850),close=True),F(0x9A6A46))
    for (x0,y0,x1,y1) in((560,-500,0,850),(1360,-500,1960,850)): c.drawLine(x0,y0,x1,y1,K(OL,46)); c.drawLine(x0,y0,x1,y1,K(0x7A5236,33))
    c.drawRect(skia.Rect.MakeLTRB(-400,850,2400,2600),F(0x8A5E3E)); c.drawLine(-400,850,2400,850,K(OL,7)); [c.drawLine(-400,890+j*j*16,2400,890+j*j*16,K(0x6E482E,5)) for j in range(8)]
    # boxes and trunk on the right
    rr(c,1620,690,250,170,8,0xD9A566,7); c.drawLine(1620,730,1870,730,K(0xB88548,8)); rr(c,1660,560,180,130,8,0xC99252,7); rr(c,1710,540,80,30,4,0xF2E0B0,5); shp(c,path(('M',1700,540),('Q',1750,470,1800,540),close=True),0x9A7BE8,6)
    c.drawPath(path(('M',2010,-100),('L',2010,200)),K(OL,5)); [c.drawPath(path(('M',760+i*20,-300),('Q',760+i*20,-200,700+i*50,-180)),K(0xFFFFFF,2,.4)) for i in range(4)]
def oval_win(c,view,x=960,y=360,r=200):
    """the round attic window: view(c) paints what is outside"""
    c.save(); p=skia.Path(); p.addCircle(x,y,r); c.clipPath(p,True); view(c); c.restore(); c.drawCircle(x,y,r,K(OL,40)); c.drawCircle(x,y,r,K(0xF4EBDD,27)); c.drawLine(x,y-r,x,y+r,K(OL,17)); c.drawLine(x,y-r,x,y+r,K(0xF4EBDD,9)); c.drawLine(x-r,y,x+r,y,K(OL,17)); c.drawLine(x-r,y,x+r,y,K(0xF4EBDD,9)); c.drawArc(skia.Rect.MakeLTRB(x-r+30,y-r+30,x+r-30,y+r-30),200,50,False,K(0xFFFFFF,10,.6))
def bootp(c,x,y,s,col): c.save(); c.translate(x,y); c.scale(-s,s); shp(c,path(('M',-26,-120),('L',26,-120),('L',26,-40),('Q',80,-34,76,0),('L',-28,0),close=True),col,6); rr(c,-32,-130,64,22,6,mix(col,0xFFFFFF,.4),5); c.drawLine(-28,-8,76,-8,K(0x3A2A20,8)); c.restore()
def clockb(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); c.rotate(-7); rr(c,-70,-270,140,270,14,0x7A4A2E,7); circ(c,0,-200,50,0xFFF6E0,6); [c.drawLine(cos(i*pi/6)*38,-200+sin(i*pi/6)*38,cos(i*pi/6)*45,-200+sin(i*pi/6)*45,K(OL,4)) for i in range(12)]; c.drawLine(0,-200,18,-222,K(OL,6)); c.drawLine(0,-200,-6,-160,K(OL,5)); rr(c,-40,-130,80,104,6,0x4A2C1C,5); c.drawPath(path(('M',0,-126),('Q',10,-90,40,-66),('Q',10,-60,30,-40)),K(0xF2C230,6)); c.restore()
IM=images({'tsnow':lambda:surf(TW,max(H,1080),snowtown,True),'tsnowd':lambda:tint(snowtown,TW,0x6A5A9A),'tsnown':lambda:tint(snowtown,TW,0x7C8AD0),'attic':lambda:surf(1920,max(H,1080),attic,True) if not VERT else surf(1920,2200,lambda c:(c.translate(0,400),attic(c)),True)})
def wsky(c,t,k='day'): sky(c,k); wld(c,.12); (sun(c,1380,150,0xFFF6D8) if k=='day' else None); c.restore(); lay(c,'cw' if k in('day','grey','gold') else 'cn',.25,-40,dx=-t*10,a=.8)
def snowf(c,t,n=70,a=.95,sw=1.): [c.drawCircle((h01(i,3)*W+sin(t*.9+i)*50*sw)%W,(t*(70+70*h01(i,6))+h01(i,4)*H)%H,4+6*h01(i,7),F(0xFFFFFF,a)) for i in range(n)]
SKY=[None]
def TS(c,S,t,v,m='tsnow',k='day',sh=0,far=None,rot=0):
    """the town square in the snow; far(c) paints giant things in the sky, behind the houses"""
    cam(c,v,sh,t,ww=TW); wsky(c,t,k)
    if rot: c.save(); c.translate(W/2,H*.75); c.rotate(rot); z=1+min(abs(rot),20)*.012; c.scale(z,z); c.translate(-W/2,-H*.75)
    if far: far(c)
    wld(c); c.drawRect(skia.Rect.MakeLTRB(-3000,1060,TW+3000,3400),F({'tsnow':0xEAF1FC,'tsnowd':0x615590,'tsnown':0x727FCD,'tday':0xE3C08E}.get(m,0xEAF1FC))); c.drawImage(IM(m),0,0,LIN)
def TE(c,rot=0): c.restore(); (c.restore() if rot else None)
def giant(c,fn,a=.9):
    """something enormous outside the glass: a little bit pale"""
    c.saveLayerAlpha(None,int(a*255)); fn(c); c.restore()
def head(c,n,x,y,s,t,emo='happy',look=(0,.4),talk=0,face=1):
    """an enormous face; x, y = where the chin is"""
    C=CH[n]; char(c,n,x,y+s*(C['leg']+C['tor']-10),s,face,t,emo=emo,look=look,talk=talk,noarms=True,shadow=False)
def finger(c,x,y,s,col,rot=0,pr=0.):
    """a big finger pointing down; the tip is at x,y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*(1-.05*pr)); d=mix(col,0xB05A40,.28)
    [rr(c,-150+i*84+(26 if i>0 else 0),-560,84,300-i*12+(0 if i else 0),42,col,9) for i in(1,2)]; p=path(('M',-52,-900),('L',-52,-60),('C',-52,6,52,6,52,-60),('L',52,-420),('Q',70,-470,200,-470),('L',210,-900),close=True); shp(c,p,col,9); rr(c,-32,-66,64,54,24,mix(col,0xFFFFFF,.5),5); [c.drawPath(path(('M',-30,q),('Q',0,q+10,30,q)),K(d,6)) for q in(-170,-184,-330)]; c.restore()
def eye1(c,x,y,r,t,ic=0x3A2418,look=(0,0),skin=0x9C6240):
    c.drawRect(skia.Rect.MakeLTRB(x-r*3,y-r*3,x+r*3,y+r*3),F(skin)); b=(t%3.2); q=1-clamp(1-abs(b-1.6)/.12); ell(c,x,y,r*1.15,max(8,r*q),0xFFFFFF,9)
    if q>.3: c.save(); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-r*1.15,y-r*q,x+r*1.15,y+r*q)); c.clipPath(p,True); circ(c,x+look[0]*r*.4,y+look[1]*r*.4,r*.62,ic,6); circ(c,x+look[0]*r*.4,y+look[1]*r*.4,r*.32,0x120A10,0); c.drawCircle(x+look[0]*r*.4-r*.2,y+look[1]*r*.4-r*.26,r*.17,F(0xFFFFFF)); c.restore()
    [c.drawLine(x+cos(a)*r*1.2,y+sin(a)*r*1.05,x+cos(a)*r*1.55,y+sin(a)*r*1.4,K(0x2B1A22,13)) for a in(-2.2,-1.85,-1.57,-1.28,-.95)] if q>.3 else None
# ------------------------------------------------ the globe
DK=((1560,0),(1610,1),(1660,2),(1712,3))
def innert(c,t,folk=True,m='tsnow',extra=None):
    """the tiny town, in town coordinates, centred on the fountain square"""
    c.drawRect(skia.Rect.MakeLTRB(500,-600,2900,1000),F(0x9AD6F2)); c.drawImage(IM(m),0,0,LIN)
    ell(c,1330,960,120,30,0x9FC8E8,8); rr(c,1318,850,24,110,8,0xC9C3D4,7); ell(c,1330,850,60,16,0xBFE9FF,7); [c.drawPath(path(('M',1330,840),('Q',1330+d*50,790,1330+d*70,856)),K(0xEAF8FF,9)) for d in(-1,1)]
    if folk: [duck(c,x,1010+(i%2)*14,1.3,t+i,1) for x,i in DK]; char(c,'mayor',1880,985,1.15,-1,t,emo='happy'); char(c,'bob',2060,985,1.15,-1,t+1); char(c,'rosa',1490,960,1.1,1,t+2)
    if extra: extra(c)
def globe(c,x,y,R,t,inner=None,snow=.5,rot=0,crack=0,plas=0,dark_=0,cork=0.,base=True,glowa=0,z=None):
    """x,y: the centre of the glass"""
    c.save(); c.translate(x,y); c.rotate(rot); u=R/100
    if glowa: glow(c,0,0,R*2.1,0xCFE8FF,glowa)
    if base: shp(c,path(('M',-66*u,78*u),('L',66*u,78*u),('L',84*u,128*u),('Q',0,142*u,-84*u,128*u),close=True),0x9A5E38,max(4,5*u**.5)); rr(c,-72*u,72*u,144*u,17*u,8*u,0xC98A52,max(3,4*u**.5)); shp(c,poly([(cos(j*pi/5-pi/2)*(12 if j%2==0 else 5)*u,108*u+sin(j*pi/5-pi/2)*(12 if j%2==0 else 5)*u) for j in range(10)]),0xFFD23F,0)
    c.save(); p=skia.Path(); p.addCircle(0,0,97*u); c.clipPath(p,True); c.save(); 
    if inner: q=z or R/640; c.scale(q,q); c.translate(-MID,-640); inner(c)
    else: c.drawRect(skia.Rect.MakeLTRB(-R,-R,R,R),F(0x9AD6F2))
    c.restore(); c.drawOval(skia.Rect.MakeLTRB(-90*u,66*u,90*u,120*u),F(0xF4F8FF)) if not inner else None
    n=int(46*snow)
    for i in range(n): k=(t*(.09+.1*h01(i,1))+h01(i,2))%1; a=(h01(i,3)-.5)*1.9; c.drawCircle((a*95+sin(t*1.3+i)*9)*u,(-95+k*175)*u,(1.6+1.5*h01(i,5))*u,F(0xFFFFFF))
    if dark_: c.drawRect(skia.Rect.MakeLTRB(-R,-R,R,R),F(0x20204A,dark_))
    c.restore(); c.drawCircle(0,0,97*u,F(0xDFF4FF,.10)); c.drawCircle(0,0,97*u,K(OL,max(5,7*u**.5))); c.drawCircle(0,0,93*u,K(0xFFFFFF,3*u**.7,.55)); c.drawArc(skia.Rect.MakeLTRB(-78*u,-78*u,78*u,78*u),200,46,False,K(0xFFFFFF,9*u**.9,.75)); c.drawCircle(-34*u,-72*u,4.5*u,F(0xFFFFFF,.8))
    if crack: crackp(c,34*u,-46*u,.34*u)
    if plas: c.save(); c.translate(34*u,-46*u); c.rotate(24); plaster(c,0,0,.34*u*plas); c.restore()
    c.save(); c.translate(0,-97*u-cork*60*u); c.rotate(cork*40); rr(c,-15*u,-13*u,30*u,17*u,4*u,0xB07A4E,max(3,4*u**.5)); c.restore(); c.restore()
def crackp(c,x,y,s,k=1.,w=9):
    P=[(0,-70),(16,-34),(-14,-8),(20,26),(-4,64)]; Q=[((16,-34),(58,-52)),((-14,-8),(-62,4)),((20,26),(64,44)),((-62,4),(-84,30))]; c.save(); c.translate(x,y); c.scale(s*k,s*k); [c.drawPath(path(('M',*P[0]),*[('L',*q) for q in P[1:]]),K(cc,ww)) for cc,ww in((0x3A5A8A,w+9),(0xFFFFFF,w))]; [c.drawLine(*a,*b,K(cc,ww)) for cc,ww in((0x3A5A8A,w+4),(0xFFFFFF,w-3)) for a,b in Q]; c.restore()
def plaster(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-150,-52,300,104,50,0xF7C99A,8); rr(c,-52,-52,104,104,6,0xFCE3C4,6); [c.drawCircle(d*(82+i*22),(j-1)*24,4.5,F(0xD9A070)) for d in(-1,1) for i in range(3) for j in range(3)]; duck(c,-4,44,.86,1.,1); [ (ell(c,d*106,2,20,14,0xFFD84A,4),circ(c,d*106+12,-12,9,0xFFD84A,4),c.drawCircle(d*106+15,-14,2.4,F(OL))) for d in(-1,1)]; c.restore()
def biscuit(c,x,y,r,rot=0,bite=0,st=0):
    c.save(); c.translate(x,y); c.rotate(rot); q=r/100; c.scale(q,q); n=22
    for i in range(bite): bp_=skia.Path(); a=-.6+i*.34; bp_.addCircle(cos(a)*98,sin(a)*98,27); c.clipPath(bp_,skia.ClipOp.kDifference,True)
    p=poly([(cos(i*2*pi/n/2)*(100 if i%2 else 92),sin(i*2*pi/n/2)*(100 if i%2 else 92)) for i in range(2*n)])
    if st: c.save(); c.translate(0,20); shp(c,p,0xB87A3A,8); c.restore()
    shp(c,p,0xE8B066,8); c.drawCircle(0,0,74,K(0xC98C44,5)); [c.drawCircle(cos(i*pi/4)*48,sin(i*pi/4)*48,6,F(0xB87A3A)) for i in range(8)]; heart(c,0,8,1.5); c.restore()
def cube(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); shp(c,poly([(-100,-150),(60,-180),(130,-130),(-20,-96)]),0xFFFFFF,8); shp(c,poly([(-100,-150),(-20,-96),(-20,14),(-100,-36)]),0xDDE6F6,8); shp(c,poly([(-20,-96),(130,-130),(130,-20),(-20,14)]),0xF2F6FF,8); [c.drawCircle(-10+h01(i,3)*130,-90+h01(i,4)*76,4,F(0xC4D0E8)) for i in range(20)]; c.restore()
def pea(c,x,y,r,rot): c.save(); c.translate(x,y); c.drawOval(skia.Rect.MakeLTRB(-r,r-10,r,r+16),F(0x1A1030,.2)); circ(c,0,0,r,0x7CC34A,8); c.drawCircle(-r*.3,-r*.35,r*.3,F(0xC8F09A,.7)); c.rotate(rot); c.drawArc(skia.Rect.MakeLTRB(-r*.7,-r*.7,r*.7,r*.7),20,70,False,K(0x5A9A34,8)); c.drawCircle(r*.55,r*.2,r*.09,F(0x5A9A34)); c.restore()
def cup(c,h,tea=1): x,y=h; c.drawArc(skia.Rect.MakeLTRB(x+22,y-40,x+58,y-8),0,360,False,K(OL,13)); c.drawArc(skia.Rect.MakeLTRB(x+22,y-40,x+58,y-8),0,360,False,K(0xFFFFFF,6)); shp(c,path(('M',x-26,y-52),('L',x+38,y-52),('Q',x+36,y+4,x+20,y+6),('L',x-8,y+6),('Q',x-24,y+4,x-26,y-52),close=True),0xFFFFFF,5); ell(c,x+6,y-52,32,8,0xB5733A if tea else 0xE8ECF8,4)
def toffee(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); [shp(c,poly([(d*80,0),(d*150,-56),(d*132,0),(d*150,56)]),0xF2668B,8) for d in(-1,1)]; rr(c,-92,-52,184,104,30,0xF2668B,8); [c.drawLine(q,-46,q+24,46,K(0xFFD84A,14)) for q in(-50,0,50)]; c.drawRoundRect(skia.Rect.MakeXYWH(-92,-52,184,104),30,30,K(OL,8)); c.restore()
def tablet(c,x=960,y=840): rr(c,x-150,y,300,24,8,0xC9905C,6); [c.drawLine(x+q,y+24,x+q*1.1,y+150,K(OL,24)) or c.drawLine(x+q,y+24,x+q*1.1,y+150,K(0xA9743A,13)) for q in(-116,116)]
def view(t,m='tsnow',far=None,k='day'):
    """what you see from the attic window"""
    def f(c): c.save(); c.translate(960,360); c.scale(.62,.62); c.translate(-960,-560); c.drawRect(skia.Rect.MakeLTRB(-200,-200,2100,1300),grad(0,900,(0x6FC4EE,0xE4F5FA) if k=='day' else (0x18204E,0x4A5AA8) if k=='night' else (0x5B4F9E,0xF2B0A0))); (far(c) if far else None); c.translate(-780,190); c.drawImage(IM(m),0,0,LIN); c.restore()
    return f
def AT_(c,S,t,v,win=None,ev=0): 
    cam(c,v,ww=1920); wld(c); c.drawImage(IM('attic'),0,-400 if VERT else 0,LIN); oval_win(c,win or view(t)); 
    if ev: c.drawRect(skia.Rect.MakeLTRB(-400,-500,2400,2600),F(0x2A2458,ev*.42)); glow(c,1500,760,520,0xFFD978,.5*ev)
    for i,(x,s,col) in enumerate(((120,.9,0xE5484D),(210,.8,0x5FB0D8),(300,.95,0x7CC36A),(60,.75,0xFFC928))): bootp(c,x+60,[985,1010,980,1030][i],s,col)
    clockb(c,330,900,.95,t) if 0 else clockb(c,420,870,.8,t)
# ------------------------------------------------ the snowy hill
def pine_(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-12,-40,24,44,3,0x7A5236,5); [(shp(c,poly([(-w,-30-i*62),(w,-30-i*62),(0,-150-i*62)]),0x4E8F6E,6),c.drawPath(path(('M',-w*.55,-82-i*62),('L',0,-146-i*62),('L',w*.55,-82-i*62)),K(0xFFFFFF,14))) for i,w in enumerate((86,68,48))]; c.restore()
def slope(c,S,t,u,wall=False,k='day'):
    """a hill running down to the right; u = how far the world has moved"""
    sky(c,k); c.save(); c.translate(-u*.1%W if 0 else 0,0); fluffy(c,W*.25-u*.05,H*.2,1.3,0xFFFFFF,.9,3); fluffy(c,W*.85-u*.05,H*.14,1.,0xFFFFFF,.9,5); c.restore()
    c.save(); c.translate(W/2,H*.62); c.rotate(17); c.drawRect(skia.Rect.MakeLTRB(-2600,0,2600,2600),F(0xEAF1FC)); [c.drawOval(skia.Rect.MakeLTRB(x-100,y-8,x+100,y+10),F(0xD0DDF2)) for i in range(16) for x,y in(((i*330-u)%5280-2600,60+h01(31,i)*400),)]; [pine_(c,(i*760-u)%4560-2300,-2,1.1+.4*h01(32,i)) for i in range(6)]; c.drawLine(-2600,0,2600,0,K(OL,7)); c.restore()
def GX(x): return W/2+x*cos(.2967), H*.62+x*sin(.2967)
def HB_(c,S,t,v,m=0,k='day'):
    """the bottom of the hill, by the wall"""
    cam(c,v,ww=2400); sky(c,k); wld(c,.1); (sun(c,1400,160,0xFFF6D8) if k=='day' else None); c.restore(); lay(c,'cw',.25,-40,dx=-t*10,a=.8); wld(c); [ell(c,x,860,r,h,q,0) for x,r,h,q in((300,700,300,0xDCE8F8),(1300,800,240,0xE6EFFB),(2200,700,320,0xDCE8F8))]; [pine_(c,x,790+(i%2)*20,1.+.2*(i%3)) for i,x in enumerate((120,430,700,1130,1500))]; c.drawRect(skia.Rect.MakeLTRB(-400,800,2900,2800),F(0xF2F6FF)); c.drawLine(-400,800,2900,800,K(0xB8C8E4,6)); [c.drawOval(skia.Rect.MakeLTRB(a-90,b-7,a+90,b+9),F(0xD3E0F4)) for a,b in((h01(3,j,1)*2400,850+h01(3,j,2)*220) for j in range(36))]
    rr(c,1900,560,700,300,10,0xB8B4C8,8); [rr(c,1910+(i%6)*112+(i//6%2)*50,570+(i//6)*56,104,48,12,mix(0xC9C5D8,0x9A94B0,h01(41,i)),5) for i in range(30)]; [c.drawOval(skia.Rect.MakeLTRB(1880+i*110,524,2030+i*110,590),F(0xFFFFFF)) for i in range(7)]
def handg(c,x,y,R,t,**k): globe(c,x,y,R,t,lambda q:innert(q,t),**k)
FOLK=(('mayor',1700),('bob',1420),('rosa',2010),('lee',2230),('ann',1200),('gus',960))
def folk(c,S,t,emo='happy',pose='idle',look=(.3,0),only=None,bob=0,y=985,**k): [A(c,S,t,n,x,y+(i%2)*14,1.14,face=1 if x<1700 else -1,pose=pose,emo=emo,look=look,bob=bob*abs(sin(t*7+i)),**k) for i,(n,x) in enumerate(FOLK) if not only or n in only]
def rip(c,x,y,q,n=3): [c.drawCircle(x,y,(q*620-i*70),K(0xFFFFFF,13,round(clamp(1-q)*.9,1))) for i in range(n) if q*620-i*70>0] if 0<q<1 else None
WV=(1700,330,.76)
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; du,gl,ne,ta,kn,ti=map(T,('dust','globe','near','tap','knock','title'))
    if t<ne:
        AT_(c,S,t,S.tr(t,[(0,(960,540,1.)),(0,(1180,620,1.35),3.),('L1',(360,800,1.9),.9),('dust-.3',(1330,560,1.5),.6),('globe',(1180,660,1.7),.6),('L3+1.5',(1200,600,1.9),1.)])); g=t>gl; XM=1210
        rr(c,1130,800,330,190,8,0xB07A4E,8); c.drawLine(1130,850,1460,850,K(0x7A5236,9)); [rr(c,q,800,26,190,4,0x8A5A38,5) for q in(1160,1404)]
        if not g: A(c,S,t,'mina',1060,985,1.16,face=1,pose='reach',emo=[(0,'happy'),('L2+.6','closed')],look=(.6,.5),lean=8)
        hold=lambda c,h:globe(c,h[0]+34,h[1]-60,70*max(.05,back((t-gl)/.5)),t,lambda q:innert(q,t),glowa=.5)
        if g: A(c,S,t,'mina',1080,985,1.16,face=1,pose='reach',emo=[(gl,'surprised'),('L3+1','laugh')],look=(.6,-.1),hold=hold)
        rr(c,1130,850,330,140,8,0xB07A4E,8); A(c,S,t,'toby',1590,985,1.15,face=-1,pose=[(0,'think'),('dust','face'),('globe','idle'),('L3','up')],emo=[(0,'happy'),('dust','closed'),('globe','surprised'),('L3','laugh')],look=(.6,.1))
        q=t-T('E2')+.35; sz=0<q<.5; [c.drawCircle(1330+sin(t*2+i*2)*(60+i*22),620-((t-du)*50+i*30)%260,(16+8*(i%3)),F(0xD9C4A8,.6)) for i in range(12)] if du-.2<t<gl+.6 else None
        puffat(c,S,t,1440,500-(60 if sz else 0),.85,[(0,'happy'),('dust','surprised'),('L2','sleepy'),('E2-.35','closed'),('globe','surprised'),('L3','laugh')],look=(-.4,.6),sq=.2*sin((t-T('L2'))*3)*(T('L2')<t<T('E2')-.4)); [c.drawCircle(1440-q*900*h01(i,1)-60,560+(h01(i,2)-.5)*q*900,30*(1-q)+4,F(0xE8D8C0,.8)) for i in range(16)] if 0<q<.9 else None; c.restore()
    elif t<T('L7')+.4 :
        q=t-ta; w=W/2; c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x7A5236,0xB98458))); glow(c,w,H*.45,900,0xFFE9B0,.55); z=S.tr(t,[(ne,.85),(ne,1.,1.2),('L4',1.),('L4+.5',1.12,3.),('L5',1.,.6)]); c.save(); c.translate(w,H*.45); c.scale(z,z); pr=max(0,1-abs(q-.45)/.14)+max(0,1-abs(q-.85)/.14); globe(c,sin(q*40)*5*(pr>0),0,400,t,lambda qq:innert(qq,t),snow=.6); c.restore()
        char(c,'toby',w+720,H+330,2.5,-1,t,pose='idle',emo=S.st(t,[(ne,'surprised'),('L4+.4','laugh'),('L6','happy'),('tap+.4','surprised')]),talk=S.talk('toby',t),look=(.6,-.1),shadow=False); char(c,'mina',w-760,H+340,2.5,1,t,emo=S.st(t,[(ne,'happy'),('L5','surprised')]),talk=S.talk('mina',t),look=(.6,-.1),shadow=False); puff(c,w-640,H*.2,1.2,t,S.st(t,[(ne,'happy'),('L5','surprised')]),S.talk('puff',t),look=(.6,.4))
        if t>T('L6')+.2: k=ease((t-T('L6')-.2)/.6); finger(c,lerp(w+900,w+210,k)+20*(1-pr),lerp(-200,H*.45-230,k)-46*(1-pr)*(q>.2),.82,CH['toby']['skin'],30,pr)
        rip(c,w+190,H*.45-220,q-.45,2); rip(c,w+190,H*.45-220,q-.85,2)
    elif t<ti:
        q=t-kn; hits=(.3,.75,1.9,2.35); p=max([max(0,1-abs(q-h)/.13) for h in hits]); TS(c,S,t,S.tr(t,[(0,(1700,560,1.)),('L7+1',(1700,560,1.)),('knock-.4',WV,.8),('L8-.1',(1700,640,1.8),.3)]),sh=12*(p>.3),far=lambda c:giant(c,lambda c:finger(c,960,250+(-80*(1-p) if q>-.6 else -600)+(ease((-q)/.6)*-500 if q<0 else 0),1.25,CH['toby']['skin'],14,p)) if q>-.6 else None)
        folk(c,S,t,emo='happy' if q<.3 else 'surprised',look=(.3,-.8) if q>.3 else (.3,0),pose='idle' if q<.3 else 'face' if t<T('L8')-.1 else 'idle') if t<T('L8')-.1 else (folk(c,S,t,'surprised','face',(.3,-.8),only=('bob','rosa')),A(c,S,t,'mayor',1700,985,1.14,pose='open',emo='surprised',look=(.2,-.9))); [duck(c,1500+i*70,1050,1.05,t,1) for i in range(3)]; TE(c); [rip(c,W/2,250,q-h,3) for h in hits]; snowf(c,t,40+int(60*(q>.3))); ltitle(c,KN,W/2,H*.52,110,0xFFFFFF,back((q-.3)/.2)*(1+.05*p),28,-4) if .3<q<3.2 and t<T('L8')-.1 else None
    else:
        q=t-ti; w=W/2; c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x2A3A8A,0x8A9AE0))); snowf(c,t,60); k=back(q/.8); sk=sin(t*16)*max(0,1-abs(q-3.6)/1.)*7; globe(c,w,H*.60,340*max(.02,k),t,lambda qq:innert(qq,t,extra=lambda e:None),snow=.5+1.6*(q>2.8),rot=sk,glowa=.5); title(c,q-.6,TITLE[0],150,130 if CL=='en' else 140,0xFFFFFF,.05,32); title(c,q-1.2,TITLE[1],290 if CL=='en' else 300,130 if CL=='en' else 140,0xFFD23F,.05,32)
        for n,x,f in(('mina',-690,1),('toby',690,-1)): char(c,n,w+x,H+60+(1-ease((q-.4)/.6))*500,1.75,f,t,pose='reach',emo='laugh' if q>3 else 'happy',look=(.6,-.2),shadow=False)
        puff(c,w+500,H*.42,.9,t,'laugh' if q>3 else 'happy',look=(-.5,.4))
    iris(c,t,S.dur)
def trioA(c,S,t,mx=690,tx=1230,mina=None,toby=None,pf=None,gl=True,**k):
    tablet(c); globe(c,960,690,110,t,lambda q:innert(q,t),glowa=.35,**k) if gl else None; A(c,S,t,'mina',mx,985,1.16,face=1,**(mina or {})); A(c,S,t,'toby',tx,985,1.15,face=-1,**(toby or {})); puffat(c,S,t,1440,470,.85,**(pf or {}))
def dro(c,S,t,d):
    c.drawImage(IM('attic'),0,-400 if VERT else 0,LIN); oval_win(c,view(t)); tablet(c); C=(960,690); k=.2; c.save(); p=skia.Path(); p.addCircle(960,690,107); c.clipPath(p,True)
    if d>0: c.translate(*C); c.scale(k,k); c.translate(-C[0],-C[1]); dro(c,S,t,d-1)
    else: c.drawRect(skia.Rect.MakeLTRB(800,500,1100,800),F(0xC48F62))
    c.restore(); globe(c,960,690,110,t,None,base=True) if 0 else None
    c.drawCircle(960,690,107,K(OL,9)); c.drawCircle(960,690,102,K(0xFFFFFF,4,.6)); c.drawArc(skia.Rect.MakeLTRB(874,604,1046,776),200,46,False,K(0xFFFFFF,9,.8)); shp(c,path(('M',887,776),('L',1033,776),('L',1052,830),('Q',960,846,868,830),close=True),0x9A5E38,6); rr(c,880,768,160,18,8,0xC98A52,5); rr(c,944,570,32,18,4,0xB07A4E,5)
    A(c,S,t,'mina',735,985,1.16,face=1,pose='reach',emo='surprised' if t<S.T('L11') else 'happy',look=(.6,.1)); A(c,S,t,'toby',1190,985,1.15,face=-1,pose='idle' if t<S.T('L11') else 'pointup' if 0 else 'hug',emo='surprised' if t<S.T('L11')+1 else 'laugh',look=(.6,.1)); puffat(c,S,t,1440,470,.85,'surprised',look=(-.6,.4))
def s02(c,S,t):
    T=S.T; tb,wa,ey,cr,dr,th,dk,ins=map(T,('tapb','wave','eye','crumb','drop','thud','ducks','inside'))
    if t<wa:
        q=t-tb; hits=(.5,.95); p=max([max(0,1-abs(q-h)/.13) for h in hits]); AT_(c,S,t,S.tr(t,[(0,(1000,640,1.4)),('tapb',(1000,520,1.5),.4),('L1-.1',(1240,620,1.7),.4)]),view(t,far=(lambda c:finger(c,980,430-70*(1-p),1.1,CH['toby']['skin'],10,p)) if -.0<q<3.4 else None))
        trioA(c,S,t,mina=dict(pose=[(0,'pointup'),('E0','idle'),('tapb+.6','face')],emo=[(0,'surprised')],look=[(0,(.6,0)),('tapb+.6',(.5,-.9))]),toby=dict(pose=[(0,'idle'),('tapb','reach'),('tapb+1.4','idle'),('L1','hug')],emo=[(0,'surprised'),('L1+1','laugh')],look=[(0,(.6,.1)),('tapb+1.2',(.5,-.9)),('L1',(.4,0))]),pf=dict(emo='surprised',look=(-.7,-.3))); [rip(c,1020,650,q-h,2) for h in hits] if 0 else None; c.restore()
    elif t<cr:
        ev=t>ey-.4; AT_(c,S,t,S.tr(t,[(wa,(900,640,1.5)),('eye',(1000,470,1.7),.5),('L3-.1',(1180,480,1.5),.4)]),view(t,far=(lambda c:eye1(c,960,480,300,t,look=(.3*sin(t*1.3),.1))) if ev else None)) 
        if ev: oval_win(c,lambda c:eye1(c,960,360,140,t,look=(.35*sin(t*1.3),.1)))
        trioA(c,S,t,mx=760,mina=dict(pose=[(0,'idle'),('L2+.6','wave')],emo=[(0,'happy'),('L2+.5','laugh'),('L3+1','surprised')],look=(.7,.1)),toby=dict(pose=[(0,'idle'),('eye+.5','pointup')],emo=[(0,'happy'),('eye','surprised')],look=[(0,(.6,.1)),('eye',(.5,-.9))]),pf=dict(emo=[(0,'happy'),('eye','surprised'),('L3','scared')],look=(-.8,-.4),arms=[(0,'idle'),('eye','face')])); c.restore()
    elif t<T('L5')-.2:
        q=t-dr; AT_(c,S,t,S.tr(t,[(cr,(1050,640,1.45)),('drop-.2',(990,600,2.),.5)])); ck=ease((t-T('E4')+.4)/.4); trioA(c,S,t,tx=1200,mina=dict(pose=[(0,'idle'),('drop+.6','face')],emo=[(0,'happy'),('L4+1','surprised')],look=(.6,.1)),toby=dict(pose=[(0,'hold'),('drop-.3','reach')],emo=[(0,'happy'),('drop','laugh')],look=(.6,.1),hold=(lambda c,h:biscuit(c,h[0]+14,h[1]-12,34,t*20,2)) if 1 else None),pf=dict(emo=[(0,'happy'),('drop','surprised')],look=(-.6,.4)),cork=ck*.9); (biscuit(c,968,lerp(560,672,clamp(q/.5)**2),8,q*300)) if 0<q else None; c.restore()
    elif t<ins:
        q=t-th; BX=1330; fall=clamp((q+.55)/.65); hit=q>.1; v=S.tr(t,[(0,(1700,560,1.2)),('L6-.1',(1700,560,1.5),.4),('E6+.05',(1560,330,.8),.3),('thud+.7',(1480,600,1.2),.4),('L7-.1',(1480,640,1.5),.4),('L8-.1',(1740,600,1.7),.3),('L9-.1',(1900,600,1.6),.3),('ducks',(1400,700,1.4),.5)]); TS(c,S,t,v,sh=16*max(0,1-abs(q-.35)/.4)*(q>.1)); by=lerp(-900,800,fall**2)
        if -.55<q<.1: c.drawOval(skia.Rect.MakeLTRB(BX-230*fall,960,BX+230*fall,1010),F(0x1A1030,.35))
        if hit: biscuit(c,BX,800+(-60*sin(clamp((q-.1)/.35)*pi) if q<.45 else 0),215,-12,int(clamp((t-dk)/2.6)*5),1)
        rr(c,1610,926,220,74,8,0xB07A4E,6); rr(c,1594,912,252,24,6,0xC9905C,5); up=0
        A(c,S,t,'mayor',1720,916,1.14,face=[(0,1),('thud+.2',-1),('L8',1)],pose=[(0,'open'),('L6+1','pointup'),('thud','face'),('L8','hips'),('L9','shrug')],emo=[(0,'happy'),('L6','laugh'),('thud','scared'),('L7','surprised'),('L8','shy'),('L9','surprised')],look=[(0,(.2,.1)),('thud',(.6,-.5)),('thud+.7',(.6,.1)),('L8',(-.3,0))]); [A(c,S,t,n,x,985,1.14,face=f,pose=S.st(t,[(0,'idle'),('thud','face'),('L7' if n=='bob' else 'L9','point' if n=='bob' else 'up'),('ducks','idle')]),emo=S.st(t,[(0,'happy' if n!='bob' else 'sleepy'),('thud','scared'),('L7','surprised'),('L9','laugh')]),look=(.5,-.1)) for n,x,f in(('bob',1010,1),('rosa',2060,-1),('lee',2260,-1),('ann',2430,-1))]
        [duck(c,1180+i*88+(0 if t<dk else 0),1050 if t<dk else 1040-26*abs(sin(t*8+i)),1.15,t,1,walk=t*14+i if t>dk else 0,talk=abs(sin(t*9+i)) if t>dk else 0) for i in range(4)]; [c.drawRect(skia.Rect.MakeXYWH(1160+h01(i,1)*330,940-((t-dk)*160*h01(i,2)+i*20)%150,11,9),F(0xE8B066)) for i in range(16)] if t>dk else None
        poof(c,BX,960,(q-.1)*.8,300) if .1<q<.9 else None; TE(c); snowf(c,t,36); ltitle(c,TH_,W*.42 if not VERT else W/2,H*.3,150,0xFFD23F,back((q-.1)/.2)*(1+.03*sin(t*40)),34,-7) if .1<q<1.5 else None
    elif t<T('L12')-.1:
        a,b=T('L10')+.3,T('E11')+.6; z=5**(2*clamp((t-a)/(b-a))); z=z if z<5 else z/5; z=max(1.,z); c.save(); c.translate(W/2,H/2); zz=z*(1. if not VERT else 1.); oy=lerp(540,690,clamp((z-1)/.9)); 
        c.translate(0,(690-oy)*1.); c.scale(zz,zz); c.translate(-960,-690); dro(c,S,t,3); c.restore()
    else:
        AT_(c,S,t,S.tr(t,[(ins,(1440,480,1.9)),('L13+1',(1180,560,1.3),1.2),('E13+.3',(960,420,1.25),1.6)]),view(t)); trioA(c,S,t,mina=dict(pose=[(0,'idle'),('E13','hug')],emo=[(0,'happy'),('L13','surprised')],look=[(0,(.6,-.3)),('E13',(.1,-.95))]),toby=dict(emo=[(0,'happy'),('L13','surprised')],look=[(0,(-.4,-.4)),('E13',(.1,-.95))]),pf=dict(emo=[(0,'shy'),('L13','surprised')],look=[(0,(.8*cos(t*5),.8*sin(t*5))),('L13',(0,0)),('L13+1',(0,-.9))],rot=6*sin(t*4)*(t<T('L13')),arms=[(0,'face'),('L13','idle')])); [ (c.save(),c.translate(1440+cos(t*3+i*2.1)*120,390+sin(t*3+i*2.1)*26),c.drawPath(poly([(cos(j*pi/5)*(18 if j%2 else 8),sin(j*pi/5)*(18 if j%2 else 8)) for j in range(10)]),F(0xFFD84A)),c.restore()) for i in range(3)] if t<T('L13') else None; c.restore()
    iris(c,t,S.dur)
def lampg(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,-900,0,-250,K(OL,34)); c.drawLine(0,-900,0,-250,K(0xE5484D,20)); glow(c,0,40,560,0xFFE98A,.85); circ(c,0,-20,86,0xFFF3B0,8); shp(c,path(('M',-70,-250),('L',70,-250),('C',170,-190,230,-80,240,-10),('L',-240,-10),('C',-230,-80,-170,-190,-70,-250),close=True),0xE5484D,9); c.drawPath(path(('M',-170,-60),('Q',-140,-160,-70,-210)),K(0xFFFFFF,13,.6)); c.restore()
def deskl(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-50,-14,100,16,6,0xE5484D,5); [c.drawLine(*a,*b,K(OL,17)) for a,b in(((0,-10),(-30,-110)),((-30,-110),(40,-190)))]; [c.drawLine(*a,*b,K(0xC9CED8,8)) for a,b in(((0,-10),(-30,-110)),((-30,-110),(40,-190)))]; glow(c,84,-150,130,0xFFE98A,.8); shp(c,path(('M',30,-214),('L',62,-176),('L',130,-150),('Q',120,-250,30,-214),close=True),0xE5484D,6); c.restore()
def teaman(c,C,t,talk,emo): [c.drawCircle(-50+i*24,-20+((t*60+i*37)%90),6,F(0xA9662F)) for i in range(6)]; ell(c,30,-122,30,24,0x7CC34A,5); c.drawPath(path(('M',-66,-40),('Q',-60,-10,-50,-36),('Q',-20,0,0,-40),('Q',30,-4,50,-38),('Q',62,-14,70,-40)),K(0xB5733A,12))
def s03(c,S,t):
    T=S.T; co,su,pe,ro,te,sp,sg,my=map(T,('cold','summer','pea','roll','tea','splash','sugar','mayor'))
    if t<co: AT_(c,S,t,S.tr(t,[(0,(960,560,1.1)),(0,(960,620,1.4),5)])); trioA(c,S,t,mina=dict(pose=[(0,'pointup'),('L0+2.6','hug')],emo=[(0,'happy'),('E0','shy')],look=(.6,.1)),toby=dict(pose=[(0,'pointup'),('L0+2.6','think')],emo=[(0,'happy'),('E0','shy')],look=(.6,.1)),pf=dict(emo='happy',look=(-.5,.5))); c.restore()
    elif T('L2')-.1<=t<su-.1: AT_(c,S,t,(860,640,1.7)); trioA(c,S,t,mina=dict(pose='reach',emo='happy',look=(.7,.1)),toby=dict(pose='reach',emo='happy',look=(.6,.1),hold=lambda c,h:deskl(c,h[0]+10,h[1]+30,.6)),pf=dict(emo='happy')); c.restore()
    elif t<pe:
        q=t-su; k=ease((q-.5)/1.8); w=t>=su-.1; far=(lambda c:giant(c,lambda c:lampg(c,960,lerp(-250,215,ease(q/1.)),.86),.97)) if w else None; v=S.tr(t,[(co,(1950,600,1.5)),('summer-.1',WV,0),('summer+2.2',(1960,560,1.2),.7)]); TS(c,S,t,v,far=far)
        if w and k>0: c.drawImage(IM('tday'),0,0,LIN,skia.Paint(Alphaf=k)); [duck(c,1560+i*80,1040,1.1,t,1) for i in range(4)]
        A(c,S,t,'rosa',1960,985,1.16,face=-1 if t<su else 1,pose=[(0,'hug'),('summer+.8','open'),('L3','up')],emo=[(0,'sad'),('summer+.4','surprised'),('summer+1.6','laugh')],look=[(0,(.4,-.3)),('summer',(.2,-.9)),('L3',(.3,0))],bob=0); A(c,S,t,'lee',2230,985,1.14,face=-1,pose=[(0,'hug'),('summer+1.4','up')],emo=[(0,'scared'),('summer+1','laugh')],look=(.4,-.3)); A(c,S,t,'bob',1420,985,1.14,face=1,pose=[(0,'hug'),('summer+1.4','up')],emo=[(0,'sad'),('summer+1','laugh')],look=(.4,-.3)); TE(c); snowf(c,t,int(70*(1-k)) if w else 70)
        if w: c.drawRect(skia.Rect.MakeWH(W,H),F(0xFFE27A,round(.12*k,2)))
    elif t<te:
        q=t-ro; D=rng(S,'roll','L6'); X=1000+q*430 if q>0 else 1000; bx=X+470
        if t<ro: 
            if t<T('L5')-.1: TS(c,S,t,(1470,600,1.6)); A(c,S,t,'bob',1470,985,1.15,face=1,pose='open',emo='happy',look=(.3,-.5)); TE(c); snowf(c,t,40)
            else: AT_(c,S,t,(1000,600,1.8)); trioA(c,S,t,mina=dict(pose='idle',emo='happy',look=(.6,.1)),toby=dict(pose='reach',emo='laugh',look=(.6,.1),hold=lambda c,h:circ(c,h[0]+6,h[1]-16,11,0x7CC34A,4)),pf=dict(emo='happy'),cork=.9); c.restore()
        else:
            u=clamp(q/.6); y=lerp(-600,840,u*u) if u<1 else 840-50*abs(sin((q-.6)*5))*math.exp(-(q-.6)); fin=t>T('L6')-.1; mv=not fin; bx=1470+max(0,q-.7)*430; X=1050+max(0,q-.8)*430; v=(bx-80,560,1.05) if q>.7 else (1400,460,.95); v=S.tr(t,[(ro,v),('L6-.1',(1570,640,1.6),0)]); TS(c,S,t,v,sh=9*(.55<q<.95))
            if fin: A(c,S,t,'bob',1560,985,1.15,face=1,pose='face',emo='laugh',look=(.2,-.4),lean=0); pea(c,1870,900,140,30); XH['mayor']=None; XH.pop('mayor'); A(c,S,t,'mayor',1290,985,1.15,face=1,emo='angry',pose='hips',look=(.6,0))
            else: 
                A(c,S,t,'mayor',bx+250,985,1.15,face=1,walk=t*13 if q>.8 else None,run=1 if q>.8 else 0,pose='reach',emo='scared'); A(c,S,t,'bob',bx,985,1.15,face=1,walk=t*14 if q>.8 else None,run=1 if q>.8 else 0,pose='up',emo='scared' if q>.5 else 'happy',look=(-.3,-.4)); [duck(c,bx+420+i*80,1040,1.1,t,1,walk=t*18+i if q>.7 else 0) for i in range(4)]; pea(c,X,y+0,150,(X-1050)/150*57)
            TE(c); snowf(c,t,40)
    elif t<my:
        q=t-sp; r=t-sg; v=S.tr(t,[(te,(1420,640,1.7)),('L8-.1',(1000,620,1.9),0),('splash',(1420,330,.8),0),('splash+1.2',(1420,560,1.2),.4),('L9-.1',(1420,680,1.9),.4),('sugar',(1480,400,.9),.3),('L10-.1',(1430,680,1.8),.4)])
        if T('L8')-.1<=t<sp-.05: AT_(c,S,t,(1000,600,2.)); trioA(c,S,t,mina=dict(pose='reach',emo='happy',look=(.6,.1),hold=lambda c,h:cup(c,(h[0],h[1]-20))),toby=dict(emo='happy',look=(.6,.1)),pf=dict(emo='happy'),cork=.9); drop_(c,960,600+min(60,(t-T('L8'))*50),.5) if t>T('L8')+.6 else None; c.restore(); iris(c,t,S.dur); return
        TS(c,S,t,v,sh=12*((.5<q<1.) or (.5<r<.9))); wet=q>.55; 
        if wet: k=ease((q-.55)/.4); [c.drawOval(skia.Rect.MakeLTRB(1420-w*k,1000-h*k,1420+w*k,1000+h*k),F(cc)) for w,h,cc in((560,60,0xA9662F),(520,48,0xB5733A))]
        if r>.5: cube(c,1760,1010,1.35)
        A(c,S,t,'gus',1420,985,1.15,face=1,pose=[(0,'open'),('splash','hold'),('L10','hold')],emo=[(0,'happy'),('splash','surprised'),('splash+.55','closed'),('L9','happy'),('sugar','surprised'),('L10','laugh')],look=[(0,(.3,-.6)),('splash',(.2,-.9)),('L9',(.4,.3)),('sugar',(.3,-.9)),('sugar+.8',(.6,.1)),('L10',(.4,.2))],hold=(lambda c,h:cup(c,(h[0]+10,h[1]),1 if wet else 0)) if q>-.2 else None)
        if wet: [c.drawCircle(1380+i*18,700+((t*160+i*53)%250),6,F(0xB5733A)) for i in range(7)]
        if q>0 and q<.55: drop_(c,1420,lerp(-700,760,(q/.55)**2),7.)
        if .5<q<1.5: u=q-.5; [c.drawCircle(1420+cos(a)*(160+900*u*h01(i,2)),900-sin(a)*(500*u)+900*u*u,(26-16*u)*(.6+h01(i)),F(0xB5733A)) for i in range(26) for a in(.2+i*.108,)]
        if -.0<r<.5: cube(c,1760,lerp(-700,1010,(r/.5)**2),1.35)
        poof(c,1760,1000,(r-.5)*.8,230) if .5<r<1.2 else None; TE(c); snowf(c,t,40); ltitle(c,SP,W*.5,H*.24,130,0xFFFFFF,back((q-.55)/.2),30,-5) if .55<q<1.6 else None; ltitle(c,TH_,W*.68,H*.24,120,0xFFD23F,back((r-.5)/.2),30,6) if .5<r<1.6 else None
    else:
        AT_(c,S,t,S.tr(t,[(my,(1200,560,1.1)),('L11-.1',(1560,600,1.5),.4),('L13-.1',(1400,600,1.4),.4),('L13+3.4',(1200,600,1.3),.8),('L14-.1',(900,600,1.6),0),('L15-.1',(1180,600,1.6),0)])); XH['mayor']=teaman; tk=t>T('L13')+3.2; mx=S.tr(t,[(my,2200),(my,1600,1.4),('L13+2',1600),('L13+3.2',1160,1.1)])
        trioA(c,S,t,mx=640,tx=850 if 1 else 0,gl=not tk,mina=dict(pose=[(0,'face'),('L13+3','reach'),('L14','reach')],emo=[(0,'shy'),('L13','sad'),('L14','scared')],look=(.7,-.2)),toby=dict(pose=[(0,'face')],emo=[(0,'shy'),('L13+2','sad')],look=(-.7,-.3)),pf=dict(emo=[(0,'shy'),('L13','sad')],look=(-.2,.3))) if 1 else None
        A(c,S,t,'mayor',mx,985,1.18,face=-1 if t<T('L15') else 1,pose=[(0,'hips'),('L11','point'),('L12','up'),('E12','hips'),('L13+3','reach'),('L15','reach')],emo=[(0,'angry'),('L15','happy')],look=(.6,.3),hold=(lambda c,h:globe(c,h[0]+30,h[1]-40,82,t,lambda q:innert(q,t))) if tk else None); XH.pop('mayor'); c.restore()
    iris(c,t,S.dur)
def drop_(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',0,-34),('C',20,-2,24,24,0,24),('C',-24,24,-20,-2,0,-34),close=True),0xB5733A,max(1.2,6/s)); c.drawArc(skia.Rect.MakeLTRB(-14,-6,14,18),110,60,False,K(0xF2C08A,max(1.2,4/s*1.6))); c.restore()
EY=(('mayor',1700,700),('bob',1420,730),('rosa',2010,740),('lee',2230,745),('mina',1180,800),('toby',1050,805))
def dyes(c,S,t,pick=None):
    """only eyes in the dark"""
    for i,(n,x,y) in enumerate(EY): eyes(c,x,y,28,18,22,S.st(t,[(0,'surprised'),('dark+1','scared')]) if n!=pick else 'surprised',t,i,(.5*sin(t*1.7+i),-.2),bw=0); (mouth(c,x,y+44,20,S.talk(n,t),'surprised',teeth=True) if S.speaking(n,t) else None)
def weave(c,a=.16): [c.drawLine(-200+i*46,-20,-600+i*46,H+20,K(0xC9A8F0,7,a)) for i in range(60)]; [c.drawLine(-600+i*46,-20,-200+i*46,H+20,K(0x3A1A5A,7,a)) for i in range(60)]
def s04(c,S,t):
    T=S.T; da,tf,ou,wa,wo,st,fk,fl_=map(T,('dark','toffee','out','walk','wobble','stand','flake','flip'))
    if t<da:
        w=W/2; c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x9A6A46,0xC48F62))); k=ease((t-.3)/1.); z=S.tr(t,[(0,1.),('L1-.2',1.12,1.)]); c.save(); c.translate(w,H/2); c.scale(z,z); c.translate(-w,-H/2); char(c,'mayor',w-60,H+420,3.9,1,t,pose='hips',emo='happy',shadow=False,noarms=True); X,Y=w+60,H*.77
        L=rng(S,'L1','E1'); a=lambda f:back((t-T('L1')-L*f)/.4) if t>T('L1')+L*f else 0
        if a(.22)>0: c.save(); c.translate(X-190,Y-60-110*a(.22)); c.rotate(-14); shp(c,poly([(-80,80),(-60,-70),(0,-30),(60,-80),(80,80)]),0xFFFFFF,8); [c.drawCircle(-40+i*28,20+(i%2)*24,9,F(0xF2668B)) for i in range(4)]; c.restore()
        if a(.36)>0: toffee(c,X+230,Y-40-110*a(.36),.8,64)
        if a(.52)>0: c.save(); c.translate(X+110,Y-50-110*a(.52)); c.rotate(9); rr(c,-62,-90,124,230,4,0xFFFDF0,7); [c.drawLine(-40,-52+i*30,40 if i==0 else -6,-52+i*30,K(0x5A6A98,7)) for i in range(2)]; c.restore()
        globe(c,X-20,lerp(-300,Y-60,k),150,t,lambda q:innert(q,t),snow=.8); shp(c,path(('M',X-300,Y),('L',X+300,Y),('L',X+280,Y+300),('Q',X,Y+390,X-280,Y+300),close=True),0x8A4AB4,10); c.drawPath(path(('M',X-280,Y+34),('L',X+280,Y+34)),K(0xD9B8F2,6)); c.restore()
    elif t<ou+.2:
        q=t-da; TS(c,S,t,S.tr(t,[(da,(1650,560,1.)),('L3-.1',(1900,560,1.3),.5),('toffee',(1650,420,.95),.4),('L4-.1',(1640,640,1.7),.4),('L5-.1',(1420,640,1.4),.4)]),'tsnowd','storm'); TE(c); d=ease(q/.7); c.drawRect(skia.Rect.MakeWH(W,H),F(0x140C2A,round(.80*d,2))); weave(c,.10)
        if T('L3')-.2<t<T('L4'): u=(t-T('L3')+.2)/(T('L4')-T('L3')+.2); glow(c,lerp(W+300,W*.3,u),H*.26,420,0xF2A0C8,.45); toffee(c,lerp(W+300,W*.3,u),H*.26+sin(t*2)*20,2.,12*sin(t*1.4))
        wld(c); dyes(c,S,t); [ (circ(c,1500+i*74,1010,9,0xFFFFFF,0),c.drawCircle(1503+i*74,1010,4,F(0x101010))) for i in range(4) if (t*1.3+i)%3>.2]; c.restore(); flash(c,clamp((t-ou+.1)/.3),0xFFF6D8)
    elif t<wa:
        TS(c,S,t,(1560,620,1.5)); A(c,S,t,'mayor',1700,985,1.17,face=-1,pose='reach',emo=[(ou,'surprised'),('L6','shy')],look=(.6,.1),hold=lambda c,h:globe(c,h[0]+48,h[1]-34,68,t,lambda q:innert(q,t))); A(c,S,t,'mina',1300,985,1.15,face=1,pose='hips',emo='angry',look=(.6,-.2)); A(c,S,t,'toby',1140,985,1.15,face=1,pose='hips',emo='angry',look=(.6,-.2)); A(c,S,t,'rosa',2060,985,1.14,face=-1,emo='surprised'); TE(c); flash(c,1-clamp((t-ou-.2)/.5),0xFFF6D8); snowf(c,t,40)
    elif t<st+.3 or t<fk:
        am=S.tr(t,[(wa,0.),('walk+.6',1.,.8),('stand+.2',0.,.8)]); ph=(t-wa)*3.2; ro=5.5*sin(ph)*am; X=S.tr(t,[(wa,1150),(wa,1950,st-wa+.2)],lin=True); v=S.tr(t,[(wa,(X+150,560,1.12)),('L8-.1',(1140+(X-1150)*.6,620,1.4),.4),('L9-.1',(X+60,600,1.5),.3),('L10-.1',(X-330,600,1.4),.3),('stand',(X,620,1.4),.6)]); TS(c,S,t,v,rot=ro,sh=0); sl=lambda i:sin(ph+.5+i*.2)*46*am
        [A(c,S,t,n,x+sl(i),985,1.14,face=f,pose='up' if am>.3 else 'face',emo='scared' if am>.3 else 'surprised',lean=-13*sin(ph+i*.3)*am,look=(.4,0)) for i,(n,x,f) in enumerate((('bob',2330,-1),('rosa',2510,-1),('lee',2690,-1)))]
        kx=X-430; [A(c,S,t,n,kx-i*150+sl(i),985,1.15,face=1,pose=S.st(t,[(wa,'up'),('L8' if n=='toby' else 'L10','open'),('stand','face')]),emo=S.st(t,[(wa,'scared'),('L10','angry' if n=='mina' else 'scared'),('stand','surprised')]),lean=-13*sin(ph+i*.3)*am,look=(.6,0)) for i,n in enumerate(('mina','toby'))]; [duck(c,1900+i*90+sl(i)*2.4,1050,1.1,t,1 if sin(ph)>0 else -1,walk=t*12) for i in range(3)] if am>.05 else None
        A(c,S,t,'mayor',X,985,1.17,face=1,pose=[(wa,'reach')],emo=[(wa,'happy'),('L8','surprised'),('L9','scared'),('L10+1.4','surprised'),('stand','closed'),('E11','surprised')],lean=-8*sin(ph)*am,look=(.5,.1),walk=t*7 if t<st+.2 else None,hold=lambda c,h:globe(c,h[0]+48,h[1]-34,68,t,lambda q:innert(q,t),rot=ro*1.6)); puffat(c,S,t,X-520,420,.8,'scared' if am>.3 else 'surprised'); TE(c,ro); snowf(c,t,40)
    else:
        q=t-fk; NX,NY=1700+21,700; land=T('L12')+.4; sn=T('E15')-.35
        v=S.tr(t,[(fk,(1720,640,2.4)),('L14-.1',(1290,680,2.),0),('L15-.1',(1720,640,2.1),0),('flip',(1840,330,.85),.35)]); TS(c,S,t,v,sh=14*(0<t-sn<.6)); fz=t>sn
        A(c,S,t,'mina',1390,985,1.15,face=1,pose='face',emo='scared',look=(.6,-.3)); A(c,S,t,'toby',1220,985,1.15,face=1,pose=[(0,'face'),('L14','up')],emo='scared',look=(.6,-.2)); 
        e=S.st(t,[(fk,'surprised'),('L13','sleepy'),('L13+.7','closed'),('L15','closed'),('flip','surprised')]); A(c,S,t,'mayor',1700,985,1.17,face=1,pose='reach' if not fz else 'up',emo=e,look=(.35,.9) if t<T('L13') else (.2,-.8),lean=-8*ease((t-T('L13'))/2.)*(t<sn)+14*(0<t-sn<.5),hold=(lambda c,h:globe(c,h[0]+48,h[1]-34,68,t,lambda q:innert(q,t))) if not fz else None)
        fx_,fy=(lerp(2050,NX,ease((t-fk)/(land-fk)))+sin(t*3)*30*(t<land),lerp(330,NY-14,clamp((t-fk)/(land-fk)))); 
        if not fz: c.save(); c.translate(fx_,fy); c.rotate(t*40 if t<land else 20); [(c.drawLine(0,0,cos(a)*17,sin(a)*17,K(0x5A8AC8,7)),c.drawLine(0,0,cos(a)*17,sin(a)*17,K(0xFFFFFF,4))) for a in[i*pi/3 for i in range(6)]]; c.restore()
        if fz: u=t-sn; gx=1840+u*130; gy=700-1050*u+260*u*u; globe(c,gx,gy,82,t,lambda q:innert(q,t),snow=2.4,rot=u*330); [c.drawCircle(1760+u*700*h01(i,1),690+(h01(i,2)-.5)*u*700,16*(1-u)+2,F(0xDDEEFF,.9)) for i in range(16)] if u<1 else None
        TE(c); snowf(c,t,30); ltitle(c,AT,W*.5,H*.3,170,0xFFFFFF,back((t-sn)/.15)*(1+.04*sin(t*40)),34,-6) if 0<t-sn<1.3 else None
    iris(c,t,S.dur)
FLT=(('mayor',.50,.52,'scared'),('bob',.24,.42,'laugh'),('rosa',.76,.40,'surprised'),('gus',.13,.72,'surprised'),('lee',.88,.70,'scared'),('mina',.36,.76,'surprised'),('toby',.64,.78,'scared'))
def fly(c,S,t,sp=1.,only=None,s=1.05,emo=None):
    for i,(n,a,b,e) in enumerate(FLT):
        if only and n not in only: continue
        c.save(); c.translate(W*a+sin(t*.8+i*2)*60,H*b+cos(t*.9+i)*50); c.rotate(sin(t*.7+i)*35*sp+(t*70*sp*(1 if i%2 else -1) if sp>1 else 0)); char(c,n,0,150*s,s,1 if i%2 else -1,t,pose='up' if i%3 else 'open',emo=emo or e,talk=S.talk(n,t),shadow=False,look=(.4,-.1),walk=t*3+i); c.restore()
def bits(c,t,n=9,sp=1.):
    for i in range(n): x=(h01(i,81)*W+t*90*sp*(1 if i%2 else -1))%(W+200)-100; y=(h01(i,82)*H+sin(t+i)*70)%H; c.save(); c.translate(x,y); c.rotate(t*80+i*50); [lambda:biscuit(c,0,0,44),lambda:pea(c,0,0,30,0),lambda:toffee(c,0,0,.36),lambda:duck(c,0,30,1.1,t,1,walk=t*9),lambda:cup(c,(0,20)),lambda:bootp(c,0,40,.6,0xE5484D),lambda:cube(c,0,40,.3)][i%7](); c.restore()
def spin(c,S,t,rot,m='tsnow',z=1.):
    """the town turning over and over, seen from inside the globe"""
    sky(c,'day'); c.save(); c.translate(W/2,H/2); c.rotate(rot); q=z*(1 if not VERT else 1.2); c.scale(q,q); fluffy(c,-500,-420,1.2,0xFFFFFF,.9,2); fluffy(c,520,-520,1.,0xFFFFFF,.9,4); c.translate(-1700,-560); c.drawRect(skia.Rect.MakeLTRB(-3000,1060,TW+3000,3000),F(0xEAF1FC)); c.drawImage(IM(m),0,0,LIN); c.restore()
def s05(c,S,t):
    T=S.T; fl_,la,ro,tu,sl,dv,pf=map(T,('float','land','roll','tumble','slow','dive','poof'))
    if t<T('L0')+.8:
        c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x5FB0E8,0xD8F0FA))); [fluffy(c,(h01(i,1)*W*1.2)-100,(h01(i,2)*H+t*500)%(H+300)-100,.8+h01(i,3),0xFFFFFF,.9,i) for i in range(9)]; [c.drawLine(h01(i,5)*W,(h01(i,6)*H+t*1400)%H,h01(i,5)*W,(h01(i,6)*H+t*1400)%H+120,K(0xFFFFFF,6,.5)) for i in range(14)]; globe(c,W/2+sin(t*2)*40,H*.5+sin(t*1.5)*30,250,t,lambda q:innert(q,t),snow=2.6,rot=t*200,glowa=.4)
    elif t<la:
        rot=180*ease((t-T('L0')-.8)/1.6)+14*sin(t*.9); spin(c,S,t,rot,z=.9); bits(c,t,7,.7); z=S.tr(t,[(0,1.),('L1-.1',1.7,.4),('L2-.1',1.6,0),('L4-.1',1.8,0),('E4+.2',1.,.5)]); f=S.st(t,[(0,(.5,.5)),('L1-.1',(.5,.52)),('L2-.1',(.24,.42)),('L3-.1',(.5,.41)),('L4-.1',(.18,.66))]); zz=z if z>1.02 else 1; z3=zz if not (T('L3')-.1<t<T('L4')-.1) else 1.25
        c.save(); c.translate(W/2,H/2); c.scale(z3,z3); c.translate(-W*f[0],-H*f[1]) if zz>1.02 else c.translate(-W/2,-H/2); fly(c,S,t); (cup(c,(W*.13+200+(t-T('L4'))*50,H*.6-sin(t*2)*20)),[c.drawCircle(W*.13+240+(t-T('L4'))*50+i*34,H*.57+sin(t*3+i)*20,17-i*3,F(0xB5733A)) for i in range(4)]) if t>T('L4')-.3 else None; c.restore(); snowf(c,-t*.7+99,90)
    elif t<T('L7')-.1:
        q=t-la; u=max(0,t-ro)*900 if t>ro else max(0,q-.7)*300; slope(c,S,t,u); x=0; gx,gy=GX(-120); b=0 if q>.6 else (1-(q/.6)**2)*900; globe(c,gx+30,gy-150-b,150,t,lambda q:innert(q,t),snow=2.6,rot=u/2.6+q*30,base=True) ; [c.drawCircle(gx-120-i*80,gy-20-i*22+20*sin(t*15+i),(50-i*7),F(0xFFFFFF)) for i in range(6)] if q>.7 else None; poof(c,gx,gy,(q-.6)*.7,200) if .6<q<1.5 else None; [c.drawLine(gx-500-i*60,gy-330+i*70,gx-260-i*60,gy-260+i*70,K(0xFFFFFF,10,.8)) for i in range(4)] if t>ro else None
    elif t<tu:
        # running inside the rolling globe
        u=(t-la)*900; slope(c,S,t,u); r=(t-T('L7'))*150; w,h=W/2,H*.52; globe(c,w,h,430,t,lambda q:innert(q,t,folk=False),snow=2.2,rot=r); c.save(); p=skia.Path(); p.addCircle(w,h,415); c.clipPath(p,True); [char(c,n,w-150+i*170,h+340-abs(sin(t*12+i))*24,1.05,1,t,walk=t*13+i,run=1,pose='reach',emo='scared',look=(.6,0),shadow=False) for i,n in enumerate(('toby','mina'))]; puff(c,w+230,h-60,.8,t,'scared',look=(.4,0)); c.restore()
    elif t<T('L8')-.1:
        q=t-tu; spin(c,S,t,q*105,z=1.05); bits(c,t,14,2.); fly(c,S,t*1.3,2.); snowf(c,t*2.4,110)
        if .3<q<9: c.drawCircle(W/2,H/2,H*.62 if not VERT else H*.4,K(0xFFFFFF,26,.25))
    elif t<pf+.35 :
        q=t-T('L8')+.1; k=clamp((t-dv)/(pf-dv+.1)); 
        if t<sl or t>=T('E9')+.1:
            if t<sl: slope(c,S,t,q*900); gx,gy=GX(-520+q*60); globe(c,gx+20,gy-130,130,t,lambda q:innert(q,t),snow=2.6,rot=q*330); wx,wy=GX(620); c.save(); c.translate(wx,wy); c.rotate(17); rr(c,0,-330,170,360,10,0xB8B4C8,9); [rr(c,10+(i%2)*76+(i//2%2)*0,-316+(i//2)*58,70,48,10,mix(0xC9C5D8,0x9A94B0,h01(41,i)),5) for i in range(12)]; c.drawOval(skia.Rect.MakeLTRB(-20,-370,190,-300),F(0xFFFFFF)); c.restore(); char(c,'toby',gx-430,gy-110,1.2,1,t,run=1,walk=t*14,pose='point',emo='scared',talk=S.talk('toby',t),shadow=False) if 0 else puff(c,wx-330,wy-560,1.1,t,'scared',arms='face',look=(-.6,.2))
            else: HB_(c,S,t,(1250,560,1.05)); gx=lerp(-200,1560,k); globe(c,gx,860-20*abs(sin(k*20)),130,t,lambda q:innert(q,t),snow=2.6,rot=k*900); px=S.tr(t,[(0,1720.),('dive',1720.)]); py=lerp(330,850,ease((t-dv)/1.6)); puff(c,1720,py,lerp(1.1,2.1,ease((t-dv-.8)/1.2)),t,'scared' if t<pf else 'closed',look=(-.7,.2),arms='up'); c.restore()
        else: HB_(c,S,t,(1700,420,1.8)); puff(c,1700,430,1.15,t,S.st(t,[(0,'shy'),('L9+1.6','happy')]),S.talk('puff',t),look=(-.4,0)); c.restore()
    elif t<T('L10')-.1:
        q=t-pf-.35; HB_(c,S,t,S.tr(t,[(0,(1500,560,1.1)),('poof+1',(1690,660,1.35),1.)])); sq=.5*math.exp(-q*2.2)*cos(q*12); puff(c,1730,890,2.3,t,'closed' if q<.9 else 'laugh',sq=sq,look=(-.3,-.8)); globe(c,1725,560-30*sq*4,130,t,lambda q:innert(q,t),snow=2.6,rot=8*sin(q*8)*math.exp(-q)); poof(c,1720,860,q*.8,300) if q<.8 else None; c.restore(); ltitle(c,FL,W*.35,H*.3,150,0xFFFFFF,back(q/.2),34,-6) if q<1.6 else None
    else:
        q=t-T('L10')+.1; TS(c,S,t,S.tr(t,[(0,(1700,560,1.05)),('E10',(1700,540,1.),1.)])); 
        for i,(n,x) in enumerate(FOLK+(('mina',2440),('toby',2600))):
            d=.5+i*.16; u=q-d; y=lerp(-200,905,clamp(u/.35+1)**2) if u<0 else 905-120*abs(sin(u*4.2))*math.exp(-u*1.3); s_=1+.25*math.exp(-max(0,u)*3)*cos(max(0,u)*12)*(u>0); c.save(); c.translate(x,1010); c.scale(s_,2-s_); fluffy(c,0,0,1.15,0xC4D4EE,1,i); fluffy(c,0,-6,1.08,0xFFFFFF,1,i); c.restore(); flat(c,S,t,n,x,y+30,1.02,face=1 if i%2 else -1,emo='closed' if u<0 else 'surprised' if u<1.6 else 'laugh',pose='up',talk=0)
        TE(c); snowf(c,t,120)
    iris(c,t,S.dur)
def warmlook(q): return (.6,.3)
def s06(c,S,t):
    T=S.T; cr,sk,so,pl,st,sp=map(T,('crack','skyc','sorry','plast','stick','skyp')); IN=lambda q:innert(q,t)
    if cr<=t<sk or st-.1<=t<sp:
        P=t>=st-.1; w=W/2; c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0xBFE0F4,0xF2F6FF))); z=S.tr(t,[(cr,1.),('crack+.2',1.35,1.2)]) if not P else S.tr(t,[(st-.1,1.35),('E11',1.15,1.5)]); c.save(); c.translate(w+90,H*.42); c.scale(z,z); c.translate(-90,60); k=ease((t-T('L11'))/1.6) if P else 0; globe(c,0,0,380,t,IN,snow=.7,crack=1 if not P or k<1 else 0,plas=0)
        if P:
            a=(34*3.8,-46*3.8); c.save(); c.translate(lerp(520,a[0],k),lerp(-420,a[1],k)); c.rotate(24+(1-k)*-30); plaster(c,0,0,1.29); c.restore(); pr=max(0,1-abs(t-T('E11')+.1)/.3); finger(c,lerp(640,a[0]+60,k),lerp(-470,a[1]-20,k)+10*pr,.62,CH['mayor']['skin'],38,pr); stars(c,a[0],a[1],clamp((t-T('E11'))/.8),9,240)
        else: rip(c,34*3.8,-46*3.8,(t-cr)*.6,1)
        c.restore(); char(c,'toby',w-700,H+330,2.4,1,t,emo='sad' if not P else 'happy',talk=S.talk('toby',t),look=(.6,-.3),shadow=False); (char(c,'mayor',w+780,H+470,2.3,-1,t,emo='happy' if t>T('E11') else 'closed' if 0 else 'happy',look=(.6,-.2),shadow=False,noarms=True) if P else char(c,'mina',w+700,H+330,2.4,-1,t,emo='sad',look=(.6,-.3),shadow=False))
    elif t<cr:
        HB_(c,S,t,S.tr(t,[(0,(1500,600,1.2)),(0,(1580,640,1.4),2)])); puff(c,1600,900,1.9,t,'happy',look=(-.2,-.8)); globe(c,1600,610,110,t,IN,snow=.8); A(c,S,t,'mina',1270,985,1.15,face=1,pose='face',emo='scared',look=(.6,0)); A(c,S,t,'toby',1950,985,1.15,face=-1,pose='face',emo='scared',look=(.6,0)); c.restore()
    elif t<so:
        q=t-sk; k=ease((q-.3)/.7); TS(c,S,t,(1700,320,.8) if t<T('L2')+99 else 0,k='grey',sh=8*(.3<q<.8),far=lambda c:(crackp(c,960,190,2.1*max(.02,k),1.,12),[c.drawPath(path(('M',960+((t*500+i*230)%900)*(1 if i%2 else -1),200+i*36),('Q',1020+((t*500+i*230)%900)*(1 if i%2 else -1),180+i*36,1090+((t*500+i*230)%900)*(1 if i%2 else -1),200+i*36)),K(0xFFFFFF,9,.8)) for i in range(9)] if q>1 else None))
        folk(c,S,t,emo='surprised' if q<2.6 else 'scared',pose='face' if q<2.4 else 'hug',look=(.2,-.9)); TE(c); snowf(c,t*1.4,60)
    elif t<sp:
        HB_(c,S,t,S.tr(t,[(so,(1560,680,1.7)),('L5-.1',(1420,640,1.5),.5),('L6-.1',(1580,680,1.8),0),('L7-.1',(1300,620,1.5),.4),('L8-.1',(1780,640,1.7),0),('L9-.1',(1230,620,1.7),0),('plast',(1280,620,1.8),.3),('L10-.1',(1400,640,1.6),.4)])); 
        A(c,S,t,'gus',1050,985,1.14,face=1,pose=[(0,'idle'),('L7','open'),('L9','idle'),('L9+1','pointup'),('plast','reach')],emo=[(0,'happy')],look=(.6,.1),hold=(lambda c,h:(c.save(),c.translate(h[0]+30,h[1]-20),plaster(c,0,0,.42,-12),c.restore())) if t>pl else None); A(c,S,t,'mina',1270,985,1.15,face=1 if t<T('L7')-.1 else -1,pose=[(0,'idle'),('L5','open'),('L7','idle'),('L10','point')],emo=[(0,'sad'),('L5','happy'),('L10','laugh')],look=(.6,.1))
        flat(c,S,t,'mayor',1640,1000,1.16,face=-1 if t>=T('L5')-.1 else 1,pose='reach',emo=[(0,'sad'),('L4+2','shy'),('L5','surprised'),('L6','happy'),('L7','sad'),('L9+1','surprised')],look=[(0,(.6,.3)),('L5',(.6,-.1)),('L6',(.4,0))],tears=t<T('L5')); gd=1 if t<T('L5')-.1 else -1; globe(c,1640+gd*150,880,84,t,IN,snow=.7,crack=1); A(c,S,t,'toby',1960,985,1.15,face=-1,pose=[(0,'idle'),('L8','think')],emo=[(0,'sad'),('L8','surprised'),('L10','happy')],look=(.6,0)); puffat(c,S,t,1960,480,.85,[(0,'sad'),('L5','happy')],face=-1,look=(.5,.5)); c.restore()
    else:
        q=t-sp; k=ease((q-.4)/1.8); pr=max(0,1-abs(q-2.7)/.3)+max(0,1-abs(q-3.5)/.3); lf=ease((q-3.9)/.9); L12=t>T('L12')-.1; v=S.tr(t,[(sp,(1700,320,.8)),('L12-.1',(1860,620,1.4),.4),('L13-.1',(1500,620,1.5),0),('E13+.2',(1700,320,.8),.9)]); 
        TS(c,S,t,v,k='grey' if k<1 else 'day',sh=6*(pr>.5),far=lambda c:(crackp(c,960,190,2.1,1.,12) if k<1 else None,giant(c,lambda c:(plaster(c,lerp(1500,960,k),lerp(-300,190,k),2.0+.05*pr,-14+(1-k)*30),finger(c,lerp(1560,1010,k)+lf*300,lerp(-330,170,k)+14*pr-lf*800,1.2,CH['mayor']['skin'],16,pr) if lf<1 else None),.96)))
        folk(c,S,t,emo='surprised' if q<3 else 'happy' if not L12 else 'laugh',pose='idle' if not L12 else 'up',look=(.2,-.9),bob=20*(t>T('E13'))); TE(c); snowf(c,t,40)
    iris(c,t,S.dur)
def knit(c,x0,t,m=1.):
    """the knitted night, pulled across the sky from the right; x0 = its edge"""
    p=path(('M',x0,-20),*[('Q',x0-34,(i+.5)*H/9,x0,(i+1)*H/9) for i in range(9)],('L',W+400,H+20),('L',W+400,-20),close=True); c.save(); c.clipPath(p,True); c.drawRect(skia.Rect.MakeLTRB(x0-60,-20,W+400,H+20),grad(0,H,(0x1E2A66,0x4A5AA8))); st=46
    for j in range(int(H/st)+2): [c.drawPath(path(('M',x,j*st),('L',x+st/2,j*st+20),('L',x+st,j*st)),K(0x5A6AC0,6,.35)) for x in range(int(x0//st*st)-st,W+100,st)]
    for i in range(46):
        x=h01(i,91)*W; y=h01(i,92)*H*.62
        if x>x0+20: r=7+7*h01(i,93); glow(c,x,y,r*6,0xFFF3C4,.5); c.drawCircle(x,y,r*(1+.12*sin(t*3+i)),F(0xFFF6D0)); c.drawCircle(x,y,r+3,K(0x2A3678,4))
    c.restore(); c.drawPath(path(('M',x0,-20),*[('Q',x0-34,(i+.5)*H/9,x0,(i+1)*H/9) for i in range(9)]),K(0xE8607A,26)); c.drawPath(path(('M',x0,-20),*[('Q',x0-34,(i+.5)*H/9,x0,(i+1)*H/9) for i in range(9)]),K(0xFFFFFF,6,.7))
def cap(c,C,t,talk,emo): shp(c,path(('M',-C['hr']-4,-C['hr']*.4),('C',-C['hr'],-C['hr']*1.7,C['hr']*.4,-C['hr']*1.9,C['hr']+36,-C['hr']*.9),('Q',C['hr']+10,-C['hr']*.8,C['hr']+4,-C['hr']*.4),close=True),0x9FC3EE,5); rr(c,-C['hr']-10,-C['hr']*.6,2*C['hr']+20,24,12,0xFFFFFF,5); circ(c,C['hr']+38,-C['hr']*.86,15,0xFFFFFF,4)
def nightTS(c,S,t,v,x0,far=None,dk=1.):
    cam(c,v,ww=TW); sky(c,'gold'); (knit(c,x0,t) if x0<W+100 else None); (far(c) if far else None); wld(c); c.drawRect(skia.Rect.MakeLTRB(-3000,1060,TW+3000,3400),F(0x727FCD)); c.drawImage(IM('tsnown'),0,0,LIN); [glow(c,q,545,120,0xFFD978,.7) for q in(480,1200,2230,2950)]
BLK=lambda c,x,y,w,k,col=0x9A7BE8:(shp(c,path(('M',x-w*.5,y),('Q',x-w*.46,y-w*1.06*k,x,y-w*1.1*k),('Q',x+w*.46,y-w*1.06*k,x+w*.5,y),('Q',x+w*.3,y+16,x,y+4),('Q',x-w*.3,y+16,x-w*.5,y),close=True),col,7),[heart(c,x+(i-1)*w*.24,y-w*.45*k+(i%2)*20,1.1) for i in range(3)])
def s07(c,S,t):
    T=S.T; bl,ni,sy,hu=map(T,('blank','night','story','hush')); IN=lambda q:innert(q,t); gv=view(t,k='gold')
    if t<ni:
        AT_(c,S,t,S.tr(t,[(0,(960,560,1.1)),('L1-.1',(1160,640,1.5),.4),('L2-.1',(800,640,1.6),.4),('blank',(960,640,1.4),.5),('E3-.5',(960,700,2.),.8)]),gv,ev=1); tablet(c); k=ease((t-T('L3')-rng(S,'L3','E3')*.45)/1.1); globe(c,960,690,110,t,IN,plas=1,snow=.3,glowa=.3); (BLK(c,960,842-300*(1-k),290,1.) if t>T('L3')+rng(S,'L3','E3')*.4 else None)
        A(c,S,t,'mina',700,985,1.16,face=1,pose=[(0,'idle'),('L2','open'),('L3','hug'),('E3-1.6','reach')],emo=[(0,'sad'),('L2','happy'),('E3-.6','closed')],look=(.6,.1),hold=(lambda c,h:rr(c,h[0]-60,h[1]-10,90,120,16,0x9A7BE8,6)) if bl<t<T('L3')+rng(S,'L3','E3')*.4 else None); A(c,S,t,'toby',1230,985,1.15,face=-1,pose=[(0,'hug'),('L2+1','idle')],emo=[(0,'scared'),('L2+2','happy')],look=(.6,.1)); puffat(c,S,t,1440,470,.85,[(0,'scared'),('L2+2','happy'),('E3-.6','sleepy')],look=(-.5,.4)); A(c,S,t,'mayor',1640,985,1.12,face=-1,emo=[(0,'sad'),('L2+2','happy')],look=(.6,0)); c.restore()
    elif t<sy:
        q=t-ni; k=ease((q-.2)/3.4); nightTS(c,S,t,S.tr(t,[(ni,(1700,330,.8)),('L5-.1',(1500,380,1.),.8),('L6-.1',(1560,330,.95),.5)]),lerp(W+150,-120,k)); folk(c,S,t,only=('bob','rosa','lee','ann','gus'),emo='surprised' if q<3 else 'happy' if t<T('L6') else 'sleepy',look=(.3,-.8)); puffat(c,S,t,1330,430,.8,'surprised',col=0xE4E8FF,look=(.3,-.8)); A(c,S,t,'mina',1560,985,1.15,face=1,pose='pointup' if t>T('L6') else 'idle',emo='happy',look=(.3,-.9)); A(c,S,t,'toby',1840,985,1.15,face=-1,emo='surprised' if t<T('L6') else 'happy',look=(.3,-.9)); c.restore()
    elif t<hu:
        AT_(c,S,t,S.tr(t,[(sy,(1080,640,1.3)),('L7',(1150,640,1.6),1.),('L8+1',(1000,640,1.3),2.5)]),view(t,k='night'),ev=1.5); tablet(c); globe(c,960,690,110,t,IN,plas=1,snow=.3); BLK(c,960,842,290,.62); A(c,S,t,'mayor',1260,985,1.17,face=-1,pose=[(0,'shy'),('L8','open'),('E8-1.5','hug')],emo=[(0,'shy'),('L8','happy'),('E8-1','closed')],look=(.6,.1)); flat(c,S,t,'mina',700,1000,1.1,face=1,emo=[(0,'happy'),('L8+2.4','sleepy'),('E8','closed')],look=(.6,-.2)); flat(c,S,t,'toby',500,1000,1.1,face=1,emo=[(0,'happy'),('L8+2.8','closed')],look=(.6,-.2)); puffat(c,S,t,1470,480,.85,[(0,'happy'),('L8+2','closed')]); zzz(c,540,660,t) if t>T('L8')+3 else None; c.restore()
    else:
        L=t>=T('L11')-.1; far=lambda c:(giant(c,lambda c:(head(c,'mina',W*.36,H*.44,2.1,t,'happy' if t<T('L10') else 'shy',(.4,.6),S.talk('bigm',t)),head(c,'mayor',W*.66,H*.47,2.0,t,'closed',(0,.6),0,-1)),.62)) if t<T('L11')+2 else None
        nightTS(c,S,t,S.tr(t,[(hu,(1700,300,.8)),('L11-.1',(1420,640,1.7),.0),('E11+.2',(1700,380,.8),1.8)]),-120,far=far); N=[n for n,_ in FOLK]; [XH.__setitem__(n,cap) for n in('bob','lee')]; folk(c,S,t,emo='happy' if t<T('L11')+1.2 else 'closed',look=(.2,-.8),only=('bob','rosa','lee','ann','gus')); [XH.pop(n,None) for n in('bob','lee')]; A(c,S,t,'mayor',1700,985,1.17,emo='shy',look=(.2,-.8)) if 0 else None; [duck(c,1640+i*80,1040,1.05,t,1) for i in range(3)]; [zzz(c,x,650,t+i*.4) for i,x in enumerate((1220,2030,2260,980))] if t>T('E11')+.4 else None; c.restore(); dark(c,ease((t-T('E11')-.6)/2.)*.35)
    iris(c,t,S.dur)
def hallb(c):
    c.drawRect(skia.Rect.MakeLTRB(-300,-400,2300,850),F(0xF4E6D0)); [c.drawRect(skia.Rect.MakeXYWH(i*150-300,-400,75,1250),F(0xFFFFFF,.35)) for i in range(18)]; [ (rr(c,q-34,60,68,790,8,0xFFFFFF,7),rr(c,q-54,30,108,40,8,0xF2C230,6),rr(c,q-54,820,108,40,8,0xF2C230,6)) for q in(180,560,1360,1740)]; c.drawRect(skia.Rect.MakeLTRB(-300,850,2300,2600),F(0xB8574E)); c.drawLine(-300,850,2300,850,K(OL,7)); [c.drawLine(-300,880+j*j*15,2300,880+j*j*15,K(0x9A443E,5)) for j in range(8)]
def pedest(c,x=960,y=985): rr(c,x-120,y-230,240,230,8,0x7A3FA0,7); rr(c,x-140,y-250,280,32,8,0xF2C230,6); c.drawPath(path(('M',x-120,y-200),('Q',x-60,y-150,x,y-200),('Q',x+60,y-150,x+120,y-200)),K(0xF2C230,9)); shp(c,path(('M',x-130,y-256),('Q',x-150,y-300,x-110,y-306),('Q',x,y-290,x+110,y-306),('Q',x+150,y-300,x+130,y-256),('Q',x,y-242,x-130,y-256),close=True),0xE8607A,6); [circ(c,x+d*132,y-300,10,0xF2C230,4) for d in(-1,1)]
def signb(c,x,y,k=1.): c.save(); c.translate(x,y); c.scale(k,k); c.drawLine(0,60,0,150,K(OL,20)); c.drawLine(0,60,0,150,K(0xB07A4E,10)); rr(c,-210,-70,420,136,10,0xFFF6DC,7); lt(c,SG[0],0,-14,40); lt(c,SG[1],0,42,40,0xC8404A); c.restore()
def bigflower(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); c.rotate(sin(t*1.2)*3); c.drawLine(0,0,30,900,K(OL,46)); c.drawLine(0,0,30,900,K(0x5FAF5A,32)); [(c.save(),c.rotate(i*45),ell(c,0,-120,54,92,0xF2A0C0,8),c.restore()) for i in range(8)]; circ(c,0,0,66,0xFFC928,8); c.restore()
def s08(c,S,t):
    T=S.T; sh_,sg,tn,mo,tu,we,ak,sk,so,af=map(T,('shelf','sign','turns','mon','tue','wed','asks','shake','song','after')); IN=lambda q:innert(q,t)
    HL=lambda v:(cam(c,v,ww=1920),wld(c),hallb(c))
    if t<mo or tu<=t<T('L5')+rng(S,'L5','E5')*.52 or ak<=t<sk+1.3:
        a=t<mo; b=tu<=t<we
        if a: v=S.tr(t,[(0,(960,560,1.05)),('shelf',(960,680,1.7),.8),('sign',(1440,720,1.9),.6),('E2+.6',(1000,620,1.3),.8)])
        elif b: v=(1000,640,1.5)
        else: v=S.tr(t,[(ak,(760,640,1.6)),('L8-.1',(1300,640,1.6),.4),('shake-.2',(980,680,1.7),.4)])
        HL(v); pedest(c); r=6*sin((t-sk)*7)*clamp((t-sk)/.3) if t>sk else 0; globe(c,960,565,120,t,IN,plas=1,snow=.4 if t<sk else 2.,rot=r,glowa=.4)
        if a or not b: signb(c,1330,840,back((t-T('L1')-.8)/.4) if a and t>T('L1')+.8 else 1. if not a else .01) if a and t>T('L1')+.8 else None
        if a: A(c,S,t,'mayor',1660,985,1.17,face=-1,pose=[(0,'hips'),('sign','point'),('E2','hips')],emo='happy',look=(.6,.1)); A(c,S,t,'mina',640,985,1.15,face=1,emo='happy',look=(.6,-.1)); A(c,S,t,'toby',470,985,1.15,face=1,emo='happy',look=(.6,-.1)); puffat(c,S,t,720,440,.8,'happy',look=(.5,.3)); [A(c,S,t,n,x,1000,1.1,face=1,emo='happy',look=(.6,-.1)) for n,x in(('rosa',300),('bob',150))] if t>tn-.6 else None
        elif b: A(c,S,t,'bob',690,985,1.17,face=1,pose='open',emo='laugh',look=(.6,-.2),lean=4*sin(t*5)) if 0 else char(c,'bob',690,985,1.17,1,t,pose='open',emo='happy',talk=.6+.4*sin(t*9),look=(.4,-.4),lean=4*sin(t*5)); notes(c,860,560,t,9); A(c,S,t,'lee',1420,985,1.14,face=-1,pose='face',emo='closed')
        else: A(c,S,t,'toby',700,985,1.15,face=1,pose=[(0,'open'),('L8','idle')],emo=[(0,'happy'),('shake','laugh')],look=[(0,(.6,-.2)),('L8',(.6,-.1))]); A(c,S,t,'mina',540,985,1.15,face=1,emo='happy',look=(.6,-.1)); A(c,S,t,'mayor',1420 if t<sk-.4 else 1230,985,1.17,face=-1,pose=[(0,'think'),('L8','up'),('E8','reach')],emo=[(0,'happy'),('L8','laugh'),('shake','closed')],look=(.6,-.1)); puffat(c,S,t,560,420,.8,'laugh',look=(.6,.3))
        c.restore()
    elif t<tu:
        q=t-T('L4'); X=W*.5+sin(q*3.4)*W*.3; TS(c,S,t,(1700,320,.8),far=lambda c:(giant(c,lambda c:(c.save(),c.translate(X,170+cos(q*3.4)*30),c.rotate(sin(q*3.4)*10),finger(c,60,-40,.9,CH['rosa']['skin'],20),shp(c,path(('M',-240,-60),('Q',0,-130,240,-60),('Q',280,40,230,130),('Q',120,90,60,150),('Q',-40,90,-120,150),('Q',-190,90,-240,120),('Q',-270,20,-240,-60),close=True),0xFFD84A,10),[c.drawCircle(-160+i*80,0+(i%2)*50,20,F(0xFFFFFF)) for i in range(5)],c.restore()),.97),[c.drawPath(poly([(W*h01(i,3)+cos(j*pi/4)*(26 if j%2==0 else 7)*k_,H*.32*h01(i,4)+30+sin(j*pi/4)*(26 if j%2==0 else 7)*k_) for j in range(8)]),F(0xFFFFFF)) for i in range(16) for k_ in[abs(sin(t*3+i))]])); folk(c,S,t,emo='happy' if t<T('E4') else 'laugh',look=(.2,-.9),only=('bob','lee','ann','gus','mayor')); TE(c); snowf(c,t,30)
    elif t<we:
        TS(c,S,t,S.tr(t,[(tu,(1700,560,1.05)),('E5',(1700,600,1.25),1.5)])); folk(c,S,t,emo='closed' if t<T('E5')+.4 else 'sad',pose='face',only=('rosa','ann','gus','mayor','lee')); [ (c.save(),c.translate(((t*300+i*330)%2600)-300+800,320+90*sin(t*3+i)),c.rotate(15*sin(t*4+i)),ell(c,-16,0,40,28,(0x6A5AB0,0xE8607A,0x3F86B0)[i%3],6),c.drawLine(20,-6,20,-150,K(OL,18)),c.drawLine(20,-150,74,-116,K(OL,22)),c.restore()) for i in range(7)]; [duck(c,1000+i*90-(t-T('L5'))*120+600,1050,1.1,t,-1,walk=t*16+i) for i in range(4)]; TE(c); snowf(c,t,30)
    elif t<ak:
        q=t-T('L6')-1.2; k=ease(q/1.8); TS(c,S,t,S.tr(t,[(we,(1700,330,.8)),('E6+1',(1700,360,.86),2.)]),far=lambda c:giant(c,lambda c:bigflower(c,W*.5,lerp(-600,215,k),.95,t),.97)); folk(c,S,t,emo='surprised' if q<1.6 else 'happy',look=(.2,-.9),only=('bob','lee','ann','rosa','mayor')); TE(c); [ (c.save(),c.translate((h01(i,3)*W+sin(t+i)*60)%W,((t*110+h01(i,4)*H)%(H+80))-40),c.rotate(t*60+i*40),ell(c,0,0,22,12,0xF2A0C0,4),c.restore()) for i in range(int(20*clamp(q/2)))]
    elif t<so or t>=af:
        TS(c,S,t,(1700,560,1.),rot=0); folk(c,S,t,'surprised' if t<so else 'laugh',look=(.2,-.9),pose='up'); TE(c); snowf(c,t,170)
    else:
        n=6; D=(af-so)/n; ph=min(n-1,int((t-so)/D)); u=t-so-ph*D; b=lambda i:26*abs(sin(t*6.6+i)); L_='laugh'; w=W/2
        if ph in(0,5):
            v=(1700+40*sin(t),560,1.); TS(c,S,t,v); [char(c,n_,x,985+(i%2)*16,1.13,1 if x<1700 else -1,t,pose='dance',emo=L_,bob=b(i),talk=.4) for i,(n_,x) in enumerate((('mayor',1700),('bob',1040),('rosa',2210),('lee',2390),('ann',870),('gus',2560),('mina',1440),('toby',1960)))]; [duck(c,1220+i*76,1050-b(i)*.6,1.1,t,1) for i in range(3)]; puffat(c,S,t,1700,360,.9,L_,arms='up'); notes(c,1700,560,t,10); TE(c)
        elif ph==1: # skating ducks and mayor
            x=700+u*430; TS(c,S,t,(x+60,600,1.15)); ell(c,x+60,1010,900,70,0xBFE4F8,7,0x8FC0E0); [duck(c,x-330-i*100,1030+sin(t*4+i)*8,1.2,t,1) for i in range(4)]; c.save(); c.translate(x+80,1005); c.rotate(10*sin(t*3)); char(c,'mayor',0,0,1.2,1,t,pose='up',emo=L_,walk=.6,lean=6); c.restore(); A(c,S,t,'rosa',x+440,1000,1.15,pose='open',emo=L_,walk=.4+.3*sin(t*4),face=1,lean=8); notes(c,x+100,560,t,8); TE(c)
        elif ph==2: # snow angel kids from above
            c.drawRect(skia.Rect.MakeWH(W,H),F(0xEAF1FC)); [c.drawOval(skia.Rect.MakeLTRB(h01(i,1)*W-90,h01(i,2)*H-14,h01(i,1)*W+90,h01(i,2)*H+14),F(0xD3E0F4)) for i in range(20)]
            for i,(n_,x) in enumerate((('mina',-560),('bob',0),('toby',560))): a=30+34*abs(sin(t*3.3+i)); X=w+x*(1 if not VERT else .55); Y=H*.52; [c.drawArc(skia.Rect.MakeLTRB(X-210,Y-250,X+210,Y+170),180-20 if d<0 else -40,60,True,F(0xC9D8F0)) for d in(-1,1)]; [c.drawArc(skia.Rect.MakeLTRB(X-150,Y+40,X+150,Y+340),50,80,True,F(0xC9D8F0))]; char(c,n_,X,Y+260,1.25,1,t,pose='up' if sin(t*3.3+i)>0 else 'open',emo=L_,shadow=False,talk=.3)
        elif ph==3: # little globes, everywhere
            c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x5A6AC8,0xC79AD8))); cols,rows=(4,2) if not VERT else (2,4); [globe(c,W*(i%cols+.5)/cols,H*(i//cols+.44)/rows-20*abs(sin(t*6.6+i)),175,t+i*.3,lambda q,i=i:(q.drawRect(skia.Rect.MakeLTRB(900,-100,2600,1500),F(PC[(i+int(u*2.2))%6])),q.drawRect(skia.Rect.MakeLTRB(900,960,2600,1500),F(0xF2F6FF)),char(q,('mina','toby','mayor','rosa','bob','lee','ann','gus')[i%8],MID,1010,2.1,1 if i%2 else -1,t+i,pose='dance',emo='laugh',talk=.3)),snow=1.2,rot=6*sin(t*6.6+i)) for i in range(cols*rows)]
        else: # snowball that grows
            x=800+u*400; r=70+u*46; TS(c,S,t,(x+60,560,1.1)); X=x+330; c.save(); c.translate(X,1000-r); circ(c,0,0,r,0xFFFFFF,8,0x9AB4DC); c.rotate(t*150); [c.drawArc(skia.Rect.MakeLTRB(-r*q_,-r*q_,r*q_,r*q_),a,60,False,K(0xC9D8F0,8)) for q_,a in((.75,0),(.5,140),(.7,220))]; c.restore(); [A(c,S,t,n_,x-i*150,985,1.15,face=1,walk=t*9+i,pose='reach',emo=L_,lean=8) for i,n_ in enumerate(('toby','mina','gus'))]; puffat(c,S,t,x-60,440,.8,L_,arms='up'); notes(c,x,560,t,8); TE(c)
        snowf(c,t,130); [flash(c,max(0,1-abs(t-so-i*D)/.12)*.6,0xF4F8FF) for i in range(1,n)]
    iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; kn,tn,wv=map(T,('knock','turn','wave')); hits=(.2,.6); q=t-kn; p=max([max(0,1-abs(q-h)/.13) for h in hits]); vw=t>=tn+.2
    v=S.tr(t,[(0,(1700,560,1.05)),('knock',(1700,560,1.05)),('L1-.1',(1430,640,1.6),.4),('L2-.1',(2060,640,1.6),0),('L3-.1',(1760,620,1.6),.4),('L4-.1',(1560,560,1.6),0),('turn',(1700,600,1.25),1.),('L5-.1',(1560,620,1.75),.7),('L6-.1',(1900,640,1.75),.6),('L7-.1',(1880,480,1.7),.6),('L8-.1',(1560,620,1.75),.6),('wave',(1700,580,1.15),.9),('L9-.1',(1720,600,1.5),.6)]); far=lambda c:giant(c,lambda c:plaster(c,W*.72,150,1.2,-14),.96)
    TS(c,S,t,v,sh=12*(p>.3),far=far); cen=(0,.05)
    pose=lambda a:[(0,'idle'),('knock+.2','face'),('L1','idle'),*a,('wave','wave'),('L9','idle' if 0 else 'wave')]; em=lambda a:[(0,'happy'),('knock+.2','surprised'),*a,('turn+.6','surprised'),('L5+2','happy'),('wave','laugh')]
    lk=[(0,(.4,0)),('knock+.2',(.3,-.8)),('L1',(.6,0)),('turn+.2',cen)]; look=lk
    A(c,S,t,'bob',1130,985,1.14,face=1,pose=pose([]),emo=em([]),look=look); A(c,S,t,'gus',930,1000,1.13,face=1,pose=pose([]),emo=em([]),look=look); A(c,S,t,'ann',1300,960,1.12,face=1,pose=pose([]),emo=em([]),look=look); A(c,S,t,'rosa',2110,960,1.13,face=-1,pose=pose([]),emo=em([]),look=look); A(c,S,t,'lee',2290,985,1.14,face=-1,pose=pose([]),emo=em([]),look=look)
    A(c,S,t,'mayor',1750,965,1.17,face=1,pose=pose([('L3','shrug'),('turn','idle')])[:-1]+[('L9','hips')],emo=em([('L3','scared')])+[('L9','happy')],look=look); A(c,S,t,'mina',1500,1000,1.16,face=1,pose=pose([('L1','hips'),('L2','idle'),('L8','hug')]),emo=em([('L1','angry'),('L2','surprised')]),look=look); A(c,S,t,'toby',1960,1000,1.15,face=-1,pose=pose([('L2','up'),('L3','idle')]),emo=em([('L2','scared')]),look=look)
    [duck(c,1180+i*80,1060,1.05,t,1) for i in range(2)]; puffat(c,S,t,1930,400,.95,[(0,'happy'),('knock+.2','surprised'),('L7+1','happy'),('wave','laugh')],look=[(0,(.2,.5)),('knock+.2',(.2,-.8)),('turn+.2',(0,.05))],arms='up' if t>wv else 'idle'); (hearts(c,1700,520,t-wv,9) if t>wv else None); TE(c); snowf(c,t,50); [rip(c,W/2,H/2,(q-h)*.9,3) for h in hits]; ltitle(c,KN,W/2,H*.2,110,0xFFFFFF,back((q-.2)/.2)*(1+.05*p),28,-4) if .2<q<2. else None
    if t>tn: a=clamp((t-tn)/.8)*.8; R=max(W,H)*.62; c.drawCircle(W/2,H*.5,R,K(0xFFFFFF,70,round(.35*a,2))); c.drawArc(skia.Rect.MakeLTRB(W*.04,H*.03,W*.9,H*1.4),200,34,False,K(0xFFFFFF,30,round(.5*a,2)))
    iris(c,t,S.dur)
def s10(c,S,t):
    TS(c,S,t,(1700,540,1.)); TE(c); snowf(c,t,60)
    def fr(): w=W/2; globe(c,w,880,150,t,lambda q:innert(q,t),snow=1.4,plas=1,rot=5*sin(t*3),glowa=.5); puff(c,w,600+sin(t*2)*18,.8,t,'laugh',.4,arms='up'); [duck(c,W+100-((t*150+i*130)%(W+400)),1070,1.1,t,-1,walk=t*13+i) for i in range(4)]
    endcard(c,S,t,(('mayor',-850),('rosa',-700),('mina',-540),('toby',-370),('bob',370),('ann',540),('lee',690),('gus',850)),fr)
from scenes import sub
FN={n:globals()[n] for n in SC}
