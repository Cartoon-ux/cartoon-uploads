from kit import *
KW=3400; SX0,FX0=520,2880; INK=0x2E2658
STA={'en':'START','hi':'शुरू','pa':'ਸ਼ੁਰੂ'}[CL]; FIN={'en':'FINISH','hi':'समाप्त','pa':'ਸਮਾਪਤ'}[CL]; WHO={'en':'WHOOOSH!','hi':'फुर्रर्र!','pa':'ਫੁਰਰਰ!'}[CL]; SNP={'en':'FIRST!','hi':'पहला!','pa':'ਪਹਿਲਾ!'}[CL]; FUU={'en':'PHOOOO!','hi':'फूऊऊ!','pa':'ਫੂਊਊ!'}[CL]
def lt(c,s,x,y,z,col=INK): text(c,s,x,y,z,col) if CL=='en' else ltitle(c,s,x,y-z*.32,int(z*1.02),col,1,0)
def rng(S,a,b): return S.T(b)-S.T(a)
# ------------------------------------------------ Zoom the snail
def snail(c,x,y,s=1.,t=0,emo='happy',talk=0.,face=1,look=(.3,0),mv=0.,st=0.,num=True,band=0xE5484D,shell=0xF08A3C,skin=0xF6D58A,sail=0.,fat=0.,rot=0,shadow=True,bow=0,tears=False,tuck=0.):
    """mv: how much it ripples along. st: neck stretched forward 0..1"""
    c.save(); c.translate(x,y); 
    if shadow: c.drawOval(skia.Rect.MakeLTRB(-120*s,-8*s,(130+st*90)*s,12*s),F(0x1A1030,.22))
    c.scale(s*face,s); c.rotate(rot); r=sin(t*7)*7*mv; hx=96+st*96+r*.8; hy=-112-abs(r)*.4+st*26+tuck*50; dk=mix(skin,0xB07A3A,.5)
    B=path(('M',-128+r,-4),('Q',-150+r,-6,-140+r,-14),('Q',-90,-34,-40,-36),('L',44,-40),('C',70+st*50,-46,62+st*70,-90,hx-30,hy+6),('L',hx+22,hy+26),('C',hx+16,-60,hx+2,-20,96+st*40+r,-4),('Q',60,4,-128+r,-4),close=True); shp(c,B,skin,6); [c.drawLine(-100+i*36+r*.5,-6,-92+i*36+r*.5,-15,K(dk,4)) for i in range(5)]
    # shell
    c.save(); c.translate(-24,-74); c.rotate(sin(t*3.5)*2*mv); q=1+fat*.12; c.scale(q,q); circ(c,0,-10,70,shell,7); c.drawPath(path(('M',52,24),('C',30,56,-40,54,-52,2),('C',-58,-40,-12,-66,22,-46),('C',50,-28,42,14,8,20),('C',-18,22,-30,-4,-12,-20),('C',0,-28,16,-18,10,-6)),K(mix(shell,0x7A2A1A,.45),8)); c.drawArc(skia.Rect.MakeLTRB(-56,-68,50,40),195,60,False,K(0xFFFFFF,8,.55))
    if num: circ(c,-2,-14,25,0xFFFFFF,5); c.save(); c.translate(-2,1); c.scale(face,1); text(c,'9',0,0,42,INK); c.restore()
    c.restore()
    if sail>0: c.save(); c.translate(-24,-150); c.rotate(-6+sin(t*5)*4); c.drawLine(0,20,0,-150*sail,K(OL,12)); c.drawLine(0,20,0,-150*sail,K(0xB07A4E,6)); shp(c,path(('M',4,-146*sail),('Q',96,-120,60,-10),('Q',30,-24,4,-20),close=True),0x7CC36A,5); c.drawLine(8,-130*sail,48,-24,K(0x4E9A56,4)); c.restore()
    # head
    c.save(); c.translate(hx,hy); c.rotate((8 if emo=='sad' else 0)+sin(t*2)*2-st*4)
    for d in(-1,1): a=d*15+4; b=d*24+10+sin(t*3+d)*4; c.drawPath(path(('M',a,-26),('Q',a+d*2,-60,b,-74)),K(OL,15)); c.drawPath(path(('M',a,-26),('Q',a+d*2,-60,b,-74)),K(skin,7))
    ell(c,4,0,44,38,skin,6); c.drawOval(skia.Rect.MakeLTRB(-16,10,4,24),F(0xFF7A6A,.45)); c.drawOval(skia.Rect.MakeLTRB(24,10,44,24),F(0xFF7A6A,.45))
    if band: c.drawPath(path(('M',-36,-14),('Q',4,-30,45,-14)),K(OL,17)); c.drawPath(path(('M',-36,-14),('Q',4,-30,45,-14)),K(band,9)); shp(c,poly([(-36,-14),(-62-r,-26+sin(t*8)*5),(-58-r,-4+sin(t*8)*5)]),band,4)
    if bow: shp(c,poly([(4,-32),(-18,-48),(-18,-18)]),0xF2668B,4); shp(c,poly([(4,-32),(26,-48),(26,-18)]),0xF2668B,4); circ(c,4,-33,7,0xFFC928,3)
    c.save(); c.translate(4,-80); e=emo
    if e in('laugh','closed'): [(circ(c,6+d*23,0,18,skin,5),c.drawPath(path(('M',6+d*23-10,4 if e=='laugh' else 0),('Q',6+d*23,-12 if e=='laugh' else 9,6+d*23+10,4 if e=='laugh' else 0)),K(OL,5))) for d in(-1,1)]
    else: eyes(c,6,0,23,16,20,e,t,3,look,bw=6 if e in('sad','angry','scared','shy') else 0,brow=0x7A4A2A)
    c.restore()
    mouth(c,12,14,13,talk,emo,teeth=False)
    if tears: [c.drawCircle(10+d*20,-50+((t*.8+d*.25)%1)*50,6,F(0x5DB9F0)) for d in(-1,1)]
    c.restore(); c.restore()
def Z(c,S,t,x,y=1000,s=.42,emo='happy',look=(.3,0),mv=None,**k):
    X=S.tr(t,x) if isinstance(x,list) else x; X2=S.tr(t+.05,x) if isinstance(x,list) else x; g=lambda q:S.st(t,q) if isinstance(q,list) else q
    m=mv if mv is not None else (1. if abs(X2-X)>.01 else 0.)
    f=k.pop('face',1); snail(c,X,y,s,t,g(emo),S.talk('zoom',t),g(f),g(look),g(m),**k); return X
def ant(c,x,y,s,t,emo='happy',face=1):
    c.save(); c.translate(x,y); c.scale(s*face,s); C=0x8A3F2A
    for i,q in enumerate((-20,0,20)): a=sin(t*14+i*2)*8; [c.drawPath(path(('M',q,-16),('L',q+a+d*4,-6),('L',q+a+d*9,0)),K(OL,6)) for d in(-1,1)]
    ell(c,-34,-24,28,20,C,5); ell(c,0,-22,16,13,C,5); circ(c,34,-36,25,C,5); [c.drawPath(path(('M',36+d*8,-58),('Q',40+d*18,-78,48+d*20+sin(t*6)*3,-84)),K(OL,5)) for d in(-1,1)]; eyes(c,38,-38,10,8,10,emo,t,2,(.2,0),bw=0); c.drawPath(path(('M',30,-24),('Q',38,-16,46,-24)),K(OL,4)); c.restore()
# ------------------------------------------------ things
def cupg(c,x,y,s=1.,t=0,water=False): 
    c.save(); c.translate(x,y); c.scale(s,s); [c.drawArc(skia.Rect.MakeLTRB(d*70-34,-150,d*70+34,-78),0,360,False,K(OL,20)) or c.drawArc(skia.Rect.MakeLTRB(d*70-34,-150,d*70+34,-78),0,360,False,K(0xF2B82A,10)) for d in(-1,1)]
    rr(c,-52,-24,104,24,8,0xB07A4E,5); rr(c,-13,-60,26,40,6,0xF2B82A,5); shp(c,path(('M',-76,-168),('L',76,-168),('C',76,-90,40,-54,0,-54),('C',-40,-54,-76,-90,-76,-168),close=True),0xFFD23F,6); ell(c,0,-168,78,14,0x5FB8E8 if water else 0xE0A020,5); c.drawPath(path(('M',-52,-144),('Q',-50,-104,-30,-84)),K(0xFFFFFF,9,.7)); c.drawPath(poly([(cos(j*pi/5-pi/2)*z,-112+sin(j*pi/5-pi/2)*z) for j in range(10) for z in((22 if j%2==0 else 9),)]),F(0xFFFFFF)); c.restore()
def flagh(col=0xE5484D,t=0): return lambda c,h:(c.drawLine(h[0],h[1]+10,h[0]+8,h[1]-110,K(OL,11)),c.drawLine(h[0],h[1]+10,h[0]+8,h[1]-110,K(0xB07A4E,5)),shp(c,path(('M',h[0]+8,h[1]-110),('Q',h[0]+44,h[1]-124+sin(t*7)*6,h[0]+84,h[1]-104),('L',h[0]+80,h[1]-54),('Q',h[0]+42,h[1]-70+sin(t*7)*6,h[0]+5,h[1]-56),close=True),col,5))
def carrot(c,h): c.save(); c.translate(h[0]+4,h[1]-8); c.rotate(-18); [c.drawPath(path(('M',0,14),('Q',q*2,34,q*3,46)),K(0x4E9A56,7)) for q in(-5,0,5)]; shp(c,path(('M',-13,16),('Q',0,22,13,16),('L',7,-34),('Q',0,-52,-7,-34),close=True),0xF08A3C,4); [c.drawLine(-9+i*3,4-i*12,2+i*2,3-i*12,K(0xC86A22,3)) for i in range(3)]; c.restore()
def arch(c,x,txt,col,back_=True):
    if back_:
        c.save(); c.translate(x,0); [c.drawRect(skia.Rect.MakeXYWH(-26+(i%2)*26-(j*8),906+j*32,26,32),F(0xFFFFFF if (i+j)%2 else 0x3A3448)) for j in range(5) for i in range(2)]; c.restore()
        c.drawLine(x+20,900,x+20,400,K(OL,24)); c.drawLine(x+20,900,x+20,400,K(0xF4EEE2,13))
    else:
        c.drawLine(x-60,1050,x-60,440,K(OL,28)); c.drawLine(x-60,1050,x-60,440,K(0xF4EEE2,16)); [c.drawLine(x-68,480+i*60,x-52,460+i*60,K(col,9)) for i in range(10)]; shp(c,poly([(x-190,370),(x+150,330),(x+150,430),(x-190,474)]),col,7); c.save(); c.translate(x-20,428); c.rotate(-7); lt(c,txt,0,0,64 if CL=='en' else 60,0xFFFFFF); c.restore()
def pot(c,x,y,s,col,k=0): c.save(); c.translate(x,y); c.scale(s,s); [c.drawPath(path(('M',0,-60),('Q',a*.3,-110,a,-132-(i%2)*14)),K(0x4E9A56,7)) for i,a in enumerate((-34,0,34))]; [flower(c,a,-138-(i%2)*14,13,(col,0xFFFFFF,col)[i]) for i,a in enumerate((-34,0,34))]; shp(c,poly([(-44,-62),(44,-62),(32,0),(-32,0)]),0xC8653D,6); rr(c,-52,-78,104,22,6,0xD97A4E,6); c.restore()
def scarf(c,pts,w=26):
    """a striped scarf through these points"""
    p=path(('M',*pts[0]),*[('Q',(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2+16,*pts[i+1]) for i in range(len(pts)-1)]); c.drawPath(p,K(OL,w+11)); c.drawPath(p,K(0xF2668B,w)); m=skia.PathMeasure(p,False); L=m.getLength(); d=20
    while d<L: q,v=m.getPosTan(d); c.drawLine(q.x()-v.y()*w*.42,q.y()+v.x()*w*.42,q.x()+v.y()*w*.42,q.y()-v.x()*w*.42,K((0xFFFFFF,0xFFC928)[int(d/40)%2],11)); d+=40
def needles(t): return lambda c,h:[(c.drawLine(h[0]+d*8,h[1]+12,h[0]+d*34,h[1]-46+d*8*sin(t*10),K(OL,9)),c.drawLine(h[0]+d*8,h[1]+12,h[0]+d*34,h[1]-46+d*8*sin(t*10),K(0xF2C230,4))) for d in(-1,1)]
def sock(c,x,y,s,face=1): ell(c,x+face*27*s,y-3*s,25*s,11*s,0xF7E9D8,5); ell(c,x+face*44*s,y-3*s,9*s,9*s,0xE5484D,4)
def shoe(c,x,y,s,col=0x7A5236): c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',-150,0),('L',-156,-190),('Q',-100,-214,-40,-190),('Q',-20,-110,70,-96),('Q',176,-82,170,0),close=True),col,8); rr(c,-164,-14,346,30,10,0x3E2A20,7); ell(c,-98,-192,56,17,0x3E2A20,7); [c.drawLine(-44+i*26,-168+i*26,-4+i*26,-188+i*28,K(0xF7E9D8,10)) for i in range(3)]; c.restore()
def nest(c,C,t,egg=1,chick=0):
    c.save(); c.translate(2,-132); ell(c,0,0,54,20,0x9A6B3E,5); [c.drawLine(-46+i*13,-8+(i%3)*7,-22+i*13,4-(i%2)*10,K(0x6E4826,4)) for i in range(7)]
    if chick: ell(c,-14,-24,17,17,0xFFD84A,4); c.drawCircle(-10,-28,3,F(OL)); shp(c,poly([(2,-26),(14,-22),(2,-18)]),0xF08A3C,3); shp(c,path(('M',-34,-8),('L',-28,-18),('L',-20,-10),('L',-12,-19),('L',-4,-10),('L',4,-18),('L',8,-6),close=True),0xFFFFFF,3)
    q=sin(t*3)*3; ell(c,30,-34+q,24,20,0x5FB0D8,5); circ(c,50,-54+q,14,0x5FB0D8,5); shp(c,poly([(62,-58+q),(78,-52+q),(62,-48+q)]),0xFFC928,3); c.drawCircle(54,-57+q,3.5,F(OL)); shp(c,path(('M',8,-40+q),('L',-18,-54+q),('L',6,-26+q),close=True),0x3F86B0,4); c.restore()
def crown(c,C,t): c.save(); c.translate(0,-60); shp(c,poly([(-46,0),(-54,-60),(-24,-32),(0,-70),(24,-32),(54,-60),(46,0)]),0xFFD23F,5); c.restore()
def lettuce(c,x,y,s,k=1.): c.save(); c.translate(x,y); c.scale(s*k,s*k); [circ(c,a,b,r,q,5) for a,b,r,q in((-26,4,30,0x6DB573),(26,4,30,0x6DB573),(0,-18,32,0x7CC36A),(0,12,30,0x9AD68A))]; [c.drawPath(path(('M',0,34),('Q',a*.4,6,a,-14)),K(0xD8F2C8,5)) for a in(-24,0,24)]; c.restore()
def teddy(c,x,y,s,t=0): c.save(); c.translate(x,y); c.scale(s,s); [circ(c,d*24,-92,13,0xB07A4E,5) for d in(-1,1)]; ell(c,0,-30,32,34,0xB07A4E,5); [ell(c,d*32,-34,12,18,0xB07A4E,5) for d in(-1,1)]; circ(c,0,-72,30,0xC9905C,5); [c.drawCircle(d*10,-76,4,F(OL)) for d in(-1,1)]; ell(c,0,-62,12,9,0xF2D0A0,3); c.drawCircle(0,-65,4,F(OL)); c.restore()
def truck(c,x,y,t,s=1.): 
    c.save(); c.translate(x,y-abs(sin(t*12))*4); c.scale(s,s); rr(c,-280,-110,360,70,8,0x8FA6B8,7); shp(c,path(('M',-160,-110),('L',-190,-170),('L',-70,-170),('L',-100,-110),close=True),0xC8653D,6); rr(c,-146,-330,32,170,6,0x8A5A3A,6); [circ(c,a,b,r,0x5FB36A,7) for a,b,r in((-190,-350,70),(-70,-350,70),(-130,-420,86))]; [c.drawCircle(a,b,r,F(0x5FB36A)) for a,b,r in((-190,-350,64),(-70,-350,64),(-130,-420,80),(-130,-350,70))]; [circ(c,a,b,9,0xE5484D,3) for a,b in((-180,-370),(-90,-420),(-140,-340),(-60,-350))]
    shp(c,path(('M',90,-40),('L',90,-210),('L',190,-210),('Q',230,-200,246,-130),('L',270,-120),('L',270,-40),close=True),0xE5484D,7); rr(c,130,-192,74,66,8,0xCDEFFA,5); [ (circ(c,q,-34,40,0x3A3A48,6),circ(c,q,-34,16,0xC9CED8,4)) for q in(-200,-60,190)]; c.restore()
def ruler(c,x,y,w): rr(c,x,y,w,34,4,0xFFD84A,4); [c.drawLine(x+8+i*13,y,x+8+i*13,y+(18 if i%5==0 else 10),K(OL,3)) for i in range(int((w-10)/13))]
def ribbon(c,x0,y0,x1,y1,t,sag=20,w=13): p=path(('M',x0,y0),('C',lerp(x0,x1,.33),lerp(y0,y1,.33)+sag+sin(t*5)*6,lerp(x0,x1,.66),lerp(y0,y1,.66)+sag-sin(t*5)*6,x1,y1)); c.drawPath(p,K(OL,w+8)); c.drawPath(p,K(0xE5484D,w))
def bunch(c,x,y,h,seed,col=0x5FB36A): 
    for i in range(7): a=(h01(seed,i)-.5)*70; q=h*(.6+.4*h01(seed,i,1)); shp(c,path(('M',x+a-14,y),('Q',x+a*1.1-6,y-q*.6,x+a*1.9,y-q),('Q',x+a*1.1+16,y-q*.55,x+a+14,y),close=True),mix(col,0x2E7A4A,.5*h01(seed,i,2)),4)
# ------------------------------------------------ places
def track(c):
    c.drawRect(skia.Rect.MakeLTRB(-20,770,KW+20,2600),F(0x8CCB78)); c.drawLine(-20,770,KW+20,770,K(OL,5))
    fence(c,60,KW-40,806)
    c.drawRect(skia.Rect.MakeLTRB(-20,890,KW+20,1070),F(0xE8C894)); c.drawLine(-20,890,KW+20,890,K(OL,5)); c.drawLine(-20,1070,KW+20,1070,K(OL,5)); c.drawRect(skia.Rect.MakeLTRB(-20,1072,KW+20,2600),F(0x7DBE6A))
    for i in range(110): a,b=h01(3,i,1)*KW,910+h01(3,i,2)*145; c.drawPath(path(('M',a,b),('L',a+20,b+7),('L',a+38,b-3)),K(0xC9A066,3))
    for i in range(130): a=h01(5,i)*KW; b=822+h01(6,i)*58 if i%3 else 1092+h01(6,i)*400; [c.drawLine(a,b,a+d,b-18,K(0x5FA653,4)) for d in(-7,0,8)]; (flower(c,a,b-22,6,(0xFFFFFF,0xFFD84A,0xF2A0C0,0x9A7BE8)[i%4]) if i%4==0 else None)
    # the old tree
    rr(c,120,440,130,440,30,0x9A6B46,7); [c.drawPath(path(('M',150+i*34,520),('Q',140+i*34,640,154+i*34,860)),K(0x7A5236,6)) for i in range(3)]; ell(c,185,694,24,32,0x5E3E28,5); L=((20,400,130),(180,300,170),(350,400,130),(90,250,120),(290,250,120)); [circ(c,a,b,r,0x5FAF5A,8) for a,b,r in L]; [c.drawCircle(a,b,r-5,F(0x5FAF5A)) for a,b,r in L]; [c.drawArc(skia.Rect.MakeXYWH(-40+h01(8,i)*400,190+h01(9,i)*250,60,40),20,140,False,K(0x46964A,6)) for i in range(18)]
    for i,x in enumerate((980,1360,1740,2120,2500)): pot(c,x,880,.8,PC[i])
    [building(c,x,w,h,sd,770) for x,w,h,sd in((3060,170,250,3),(3240,200,310,1))]
def macro(c):
    """the world as small as a snail"""
    W_=2800; c.drawRect(skia.Rect.MakeLTRB(-20,760,W_+20,2600),F(0xC9A06A)); [bunch(c,60+i*92+40*h01(21,i),800,330+260*h01(22,i),i,(0x3F8A5E,0x4E9A66,0x5FAF6A)[i%3]) for i in range(30)]
    c.drawRect(skia.Rect.MakeLTRB(-20,800,W_+20,2600),F(0xD9B27C)); c.drawLine(-20,800,W_+20,800,K(OL,6))
    for i in range(46): a,b=h01(23,i)*W_,840+h01(24,i)*230; r=9+20*h01(25,i); ell(c,a,b,r*1.4,r*.8,mix(0xB9A08A,0x9A8AA0,h01(26,i)),4)
    for i in range(5): x=240+i*560; c.drawPath(path(('M',x,800),('Q',x-20,560,x+30,380)),K(OL,22)); c.drawPath(path(('M',x,800),('Q',x-20,560,x+30,380)),K(0x5FAF6A,12)); c.save(); c.translate(x+30,360); [(c.save(),c.rotate(q*45),ell(c,0,-58,22,42,(0xFFFFFF,0xF2A0C0,0xFFFFFF,0xBFA8F2,0xFFFFFF)[i],5),c.restore()) for q in range(8)]; circ(c,0,0,30,0xFFC928,5); c.restore()
TN={'day':0xFFFFFF,'summer':0xFFF6D8,'autumn':0xF2C48A,'winter':0xD4E4F8,'sunset':0xF6C0B0,'night':0x7680C4,'dawn':0xF8D2C8,'rain':0xB4C4D8}
_d={'trk_'+k:(lambda v=v:tint(track,KW,v)) for k,v in TN.items()}; _d.update({'mac_'+k:(lambda v=v:tint(macro,2800,v)) for k,v in TN.items() if k in('night','dawn')}); _d['bedm']=lambda:surf(1920,max(H,1080),bedm,True); IM=images(_d)
SK={'day':'day','summer':'day','autumn':'gold','winter':'grey','sunset':'sunset','night':'night','dawn':'dawn','rain':'rainy'}
def bedm(c):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,860),F(0x4C5AA0)); [c.drawRect(skia.Rect.MakeXYWH(i*120-300,-300,60,1160),F(0xFFFFFF,.05)) for i in range(22)]; c.drawRect(skia.Rect.MakeLTRB(-300,860,2300,2600),F(0x5E4452)); c.drawLine(-300,860,2300,860,K(OL,7)); rr(c,1360,200,240,300,14,0x20285C,9); c.drawCircle(1530,280,34,F(0xFFF3C4)); [c.drawCircle(1380+h01(9,i)*200,215+h01(9,i,1)*260,3,F(0xFFFFFF)) for i in range(9)]; c.drawLine(1480,204,1480,496,K(OL,7))
    rr(c,560,560,44,430,14,0xB07A4E,7); rr(c,1290,720,40,270,14,0xB07A4E,7); rr(c,590,850,710,110,12,0xFFFFFF,7); rr(c,600,770,190,90,30,0xFFFFFF,6)
def TR(c,S,t,m='day',v=None,sh=0,m2=None,k=0.,sunp=None):
    """the race road. m2,k: melt into another time of day"""
    cam(c,v,sh,t,ww=KW)
    for a,q in((m,1.),(m2,k)):
        if a is None or q<=0: continue
        sky(c,SK[a],q); wld(c,.12)
        if a in('day','summer','autumn') : sun(c,*(sunp or (1380,150)))
        elif a=='night': glow(c,1450,200,240,0xFFF3C4,.45*q); c.drawCircle(1450,200,70,F(0xFFF3C4,q))
        elif a in('sunset','dawn'): glow(c,*(sunp or (1500,560)),420,0xFFE9B0,.7*q); c.drawCircle(*(sunp or (1500,560)),84,F(0xFFE27A,q))
        c.restore(); lay(c,'cw' if a!='night' else 'cn',.25,-40 if a!='night' else -200,dx=-t*12,a=(.9 if a=='day' else .55)*q); lay(c,'hwet' if a!='night' else 'hnight',.45,40,a=q); wld(c); c.drawImage(IM('trk_'+a),0,0,LIN,skia.Paint(Alphaf=q)); c.restore()
    wld(c); [arch(c,x,w,q,b) for x,w,q in((SX0,STA,0x4E9A66),(FX0,FIN,0xE5484D)) for b in(True,False)]
def TF(c): pass   # the arches stand behind everybody, so that nobody is hidden
def MC(c,S,t,v,m='night',ww=2800): cam(c,v,ww=ww); sky(c,SK[m]); wld(c,.1); mx,my=(1480,220); glow(c,mx,my,300,0xFFF3C4,.5); c.drawCircle(mx,my,92 if m=='night' else 0.1,F(0xFFF3C4)); c.restore(); lay(c,'hnight' if m=='night' else 'hwet',.3,-40); wld(c); c.drawImage(IM('mac_'+m),0,0,LIN)
def flies(c,t,n,x0,x1,y0,y1): [glow(c,x0+h01(61,i)*(x1-x0)+sin(t*.7+i)*60,y0+h01(62,i)*(y1-y0)+cos(t*.9+i*2)*40,34,0xFFF3A0,round(.35+.45*abs(sin(t*1.7+i)),1)) for i in range(n)]
def leaves(c,t,n=26): [ (c.save(),c.translate((h01(i,3)*(W+300)-t*60*(1+h01(i,5)))%(W+300)-100+sin(t*2+i)*40,((t*(110+60*h01(i,6))+h01(i,4)*H)%(H+80))-40),c.rotate(t*90+i*50),shp(c,path(('M',-20,0),('Q',0,-16,20,0),('Q',0,16,-20,0),close=True),(0xE8703A,0xF2A93A,0xC8553D)[i%3],3),c.restore()) for i in range(n)]
def snow(c,t,n=90): [c.drawCircle((h01(i,3)*W+sin(t+i)*40)%W,(t*(90+80*h01(i,6))+h01(i,4)*H)%H,4+6*h01(i,7),F(0xFFFFFF,.9)) for i in range(n)]
LINE=(('bob',400),('lee',290),('ann',185),('rosa',90))
def ducks4(c,x,y,t,s=1.1,walk=False,face=1): [duck(c,x-i*82,y+(i%2)*16,s,t+i,face,walk=t*16+i if walk else 0) for i in range(4)]
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; go,on,su,au,wi,ye,ti=map(T,('go','one','summer','autumn','winter','year','title'))
    if t<T('L2')-.15:
        q=t-go; TR(c,S,t,'day',S.tr(t,[(0,(1900,540,1.)),(0,(560,560,1.05),6.5),('L1-.1',(560,620,1.3),.5),('go+1.1',(640,820,2.2),1.)]) if t<go+3 else (640,820,2.2),9*(0<q<1.),t)
        A(c,S,t,'mayor',760,860,1.02,face=-1,pose=[(0,'hips'),('L1','pointup'),('go','up'),('go+1.4','idle')],emo=[(0,'happy'),('go','laugh')],hold=flagh(t=t))
        dx=0 if q<0 else 2400*q*q*1.1+300*q
        for i,(n,x) in enumerate((('bob',455),('lee',350),('ann',250),('rosa',150))): A(c,S,t,n,x+dx*(1-.1*i),950+(i%2)*26,1.05,face=1,pose='idle' if q<0 else 'reach',emo='happy' if q<0 else 'laugh',look=(.6,0),walk=t*15+i if q>0 else None,run=1 if q>0 else 0,lean=5 if T('L1')<t<go else 0) if x+dx<KW+300 else None
        ducks4(c,430+dx*.9,1040,t,1.,q>0) if dx<3200 else None
        Z(c,S,t,470 if q<0 else 470+q*3,1052,.34,'happy' if q<.3 else 'surprised' if q<1.4 else 'happy',mv=1 if q>0 else 0); 
        if 0<q<1.6: [c.drawCircle(500+i*90+q*120,980+(i%3)*24,46*(1-q/1.6)+.1,F(0xF2DDB8,.8)) for i in range(12)]; ltitle(c,WHO,700,420,120,0xFFFFFF,back(q/.2),28,-6) if q<1.1 else None
        TF(c); c.restore()
    elif t<on:
        q=t-T('L2')+.15; TR(c,S,t,'day',S.tr(t,[(T('L2')-.15,(2800,560,1.05)),('L3-.1',(2960,620,1.3),.8)])); L3=T('L3')-.1; lv=T('E3')-.2
        for i,(n,x,d) in enumerate((('bob',3130,0),('lee',3010,.8),('ann',2900,3.4),('rosa',2790,3.8))): A(c,S,t,n,[(0,2100-i*60),(T('L2')-.15+d,x,1.1),(lv+i*.1,3700+i*100,1.7)],985+(i%2)*14,1.1,face=1 if i%2==0 else -1,pose=[(0,'reach'),(T('L2')+d+1.,'up'),(L3,'hold')],emo='laugh',look=(.4,0),hold=(lambda c,h:treat(c,h[0]+8,h[1]-6,.36)) if L3<t<lv else None)
        dq=ease((t-T('L2')-2.2)/1.2); ducks4(c,lerp(2100,2960,dq)+ (900*max(0,t-lv)),1052,t,1.,dq<1 or t>lv); (confetti(c,t,0)); TF(c); c.restore(); confetti(c,t,30) if t<lv else None
    elif t<ye:
        m=('day','summer','autumn','winter')[(t>=su)+(t>=au)+(t>=wi)]; X=lerp(700,2600,(t-on)/(ye-on)); v=S.tr(t,[(on,(1000,560,1.)),('L4-.2',(800,900,2.4),1.2)]) if t<su else (X+60,880,2.2); q=min(t-x for x in(su,au,wi) if t>=x) if t>=su else 9
        x=730+(t-on)*5 if t<su else X; TR(c,S,t,m,v); Z(c,S,t,x,1010,.4,'happy' if m!='winter' else 'closed' if q<.0 else 'happy',mv=1,look=(.5,.1))
        if m=='winter': c.drawPath(path(('M',x-40,948),('Q',x-10,930,x+18,948)),K(0xFFFFFF,13)); [ell(c,x-200-i*46,1016,15,5,0xBFD0E8,0) for i in range(6)]; scarf(c,[(x+22,962),(x+42,970),(x+54,962)],8)
        if m=='summer': shp(c,path(('M',x+22,922),('Q',x+44,896,x+70,922),close=True),0xE9C46A,4); ell(c,x+46,923,38,6,0xE9C46A,3)
        c.restore(); leaves(c,t) if m=='autumn' else snow(c,t) if m=='winter' else None; flash(c,max(0,1-q/.25)*.7,0xFFF3C4)
    elif t<ti:
        TR(c,S,t,'day',S.tr(t,[(ye,(2760,560,1.05)),('L8+1',(2800,700,1.35),2),('L9-.6',(2830,870,2.4),.7),('L10-.1',(2970,740,1.4),.4),('E10+.3',(2900,640,1.15),.5)])); x=S.tr(t,[(ye,2750),(ye,2835,T('L9')-ye+.2),('E9',2860,2)],lin=True)
        for q in(0,86): c.drawLine(3020+q,985,3036+q,470,K(OL,20)); c.drawLine(3020+q,985,3036+q,470,K(0xE9C46A,11))
        [c.drawLine(3020+i*2,930-i*78,3110+i*2,930-i*78,K(OL,14)) or c.drawLine(3020+i*2,930-i*78,3110+i*2,930-i*78,K(0xE9C46A,7)) for i in range(6)]
        TF(c); A(c,S,t,'mayor',3080,790,1.08,face=-1,pose=[(0,'pointup'),('L10-.3','hips')],emo=[(0,'happy'),('L10-.3','surprised')],look=[(0,(.4,-.6)),('L9+.6',(.5,.9))],shadow=False)
        Z(c,S,t,x,1010,.42,[(0,'happy'),('L9','laugh'),('E9','happy'),('L10','surprised')],look=[(0,(.5,0)),('E9',(.6,-.7))],st=.8*ease((t-T('L9')+.5)/.6)*(t<T('E9'))); c.restore()
    else:
        q=t-ti; cam(c,(1700,540,1.),ww=KW); sky(c,'day'); lay(c,'cw',.25,-40,dx=-t*40); lay(c,'hwet',.45,40,dx=-t*20); wld(c); c.translate(-((t*26)%380),0); c.drawImage(IM('trk_day'),0,0,LIN); c.restore(); k=max(0,1-q/.7)*600; w=W/2
        snail(c,w-60,1040+k,1.75 if not VERT else 1.5,t,'laugh' if q>4 else 'happy',.4*abs(sin(t*6)),mv=1,look=(.5,0)); [c.drawLine(w-640-((t*30+i*90)%160),800+i*60,w-420-((t*30+i*90)%160),800+i*60,K(0xFFFFFF,10,.7)) for i in range(4)]
        duck(c,lerp(-200,W+300,clamp((q-2.2)/1.3)),1050,2.1,t,1,walk=t*18) if 2.2<q<3.6 else None
        title(c,q-.5,TITLE[0],190,150,0xFFFFFF,.05,32); title(c,q-1.,TITLE[1],370,165,0xFFD23F,.06,36)
    iris(c,t,S.dur)
def trio(c,S,t,zx,m=None,tb=None,mn=None,pf=None,P=(2640,1010)):
    """Toby and Mina sitting by the road with Puff"""
    flat(c,S,t,'mina',P[0]-140,1000,1.05,face=1,**(mn or {})); flat(c,S,t,'toby',P[0]+470,1000,1.05,face=-1,**(tb or {})); puffat(c,S,t,P[0]+150,600,.72,**(pf or {}))
def s02(c,S,t):
    T=S.T; t1,t2,bl,t3,sp,sa,id_=map(T,('t1','t2','blow','t3','sprint','sad','idea'))
    if t<t1:
        TR(c,S,t,'day',S.tr(t,[(0,(2800,800,2.)),('L0-.1',(2790,880,2.9),2),('L2-.1',(3060,790,1.9),.4),('L3-.1',(2500,790,1.9),0),('L4-.1',(3060,790,1.9),0),('L5-.1',(2790,880,2.6),0),('L6-.1',(2790,680,1.9),.4),('L7-.1',(2790,880,2.7),.4),('E7+.2',(2800,600,1.1),1.),('L8-.1',(2790,880,2.7),.5)]))
        Z(c,S,t,2760,1010,.62,[(0,'happy'),('L2','surprised'),('L3','laugh'),('L5','laugh'),('L6','surprised'),('L7','sad'),('L8','happy')],look=[(0,(.4,-.4)),('L3',(.3,-.2)),('L7',(.2,.3)),('L8',(.4,-.4))],st=.5 if t>T('L8') else 0)
        flat(c,S,t,'mina',2470,1000,1.08,face=1,emo=[(0,'happy'),('L3','surprised'),('L4','shy'),('L7','sad'),('L8','happy')],pose=[(0,'idle'),('L3','open'),('L4','shy'),('L7','idle')],look=(.6,.5)); flat(c,S,t,'toby',3080,1000,1.08,face=-1,emo=[(0,'happy'),('L1','shy'),('L2','shy'),('L2+1.8','laugh'),('L4','scared'),('L5','laugh'),('L6','shy'),('L7','sad'),('L8','happy')],pose=[(0,'idle'),('L1','face'),('L2','shrug'),('L2+1.8','up'),('L4','think'),('L5','idle')],look=(.6,.5)); puffat(c,S,t,2790,640,.7,[(0,'happy'),('L6','shy'),('L7','sad'),('L8','happy')],look=(0,.6)); TF(c); c.restore()
    elif t<t2:
        TR(c,S,t,'day',S.tr(t,[(t1,(1500,680,1.3)),('L10-.1',(1530,760,1.7),.5),('L11-.1',(1470,880,2.6),.4)])); e=ease((t-T('E10')-.2)/1.1); 
        A(c,S,t,'toby',1800,985,1.12,face=1,pose='idle' if t<T('L10') else 'reach',emo=[(0,'happy'),('L10','laugh'),('L11','surprised')],look=(-.6,.4)); A(c,S,t,'mina',1200,960,1.1,face=1,emo='happy' if t<T('L11') else 'laugh',look=(.6,.4))
        hx,hy=1600,lerp(870,985,ease((t-T('L10'))/.8)); c.drawPath(path(('M',1760,860),('Q',1680,740,1600,760)),K(OL,14)); c.drawPath(path(('M',1760,860),('Q',1680,740,1600,760)),K(0xB07A4E,7)); c.drawLine(1600,760,1600,hy-30,K(OL,3)); lettuce(c,hx,hy,.75,max(.01,1-e)) if e<1 else None; Z(c,S,t,1470,1010,.56,[(0,'happy'),('L10','surprised'),('E10','laugh'),('L11','happy')],st=.75*(1-abs(2*e-1)) if 0<e<1 else 0,fat=1.6*e,look=(.6,0)); poof(c,1600,960,(t-T('E10')-.6),40,0xB8E0A0); c.restore()
    elif t<t3:
        q=t-bl; TR(c,S,t,'day',S.tr(t,[(t2,(1500,720,1.4)),('L13-.1',(1330,640,1.5),.4),('blow',(1480,740,1.45),.3),('L14-.1',(1500,890,2.7),.4)]),8*(0<q<2.4)); w=0<q<2.5
        Z(c,S,t,1500,1010,.58,[(0,'happy'),('blow','closed'),('blow+2.6','happy'),('L14','shy')],sail=1. if q<1.1 else 0,look=(.5,0),rot=-6*w*abs(sin(t*20)),mv=0)
        if 1.1<q<2.8: u=(q-1.1)/1.7; c.save(); c.translate(1486+1500*u,860-300*u-80*sin(u*9)); c.rotate(t*400); shp(c,path(('M',-40,0),('Q',0,-34,44,0),('Q',0,30,-40,0),close=True),0x7CC36A,5); c.restore()
        puffat(c,S,t,1130,700,1.05,[(0,'happy'),('blow','surprised'),('blow+2.6','happy')],sq=.12*w*sin(t*20)+(.1 if bl-.4<t<bl else 0),look=(.6,.3)); 
        if w: [c.drawPath(path(('M',1240+((t*900+i*130)%900),780+i*44),('q' if 0 else 'Q',1300+((t*900+i*130)%900),764+i*44,1370+((t*900+i*130)%900),780+i*44)),K(0xFFFFFF,9,.8)) for i in range(6)]; ltitle(c,FUU,1160,480,90,0xFFFFFF,back(q/.2)*(1+.04*sin(t*30)),24,-6) if q<1.8 else None
        A(c,S,t,'toby',1820,985,1.12,face=-1,pose=[(0,'idle'),('blow','face')],emo=[(0,'happy'),('blow','scared'),('L14','laugh')],look=(.6,.4),lean=-10*w); A(c,S,t,'mina',1960,960,1.1,face=-1,pose=[(0,'idle'),('blow','face')],emo=[(0,'happy'),('blow','scared'),('L14','laugh')],look=(.6,.4),lean=-10*w); c.restore()
    elif t<sa:
        u=clamp((t-sp)/3.6); v=S.tr(t,[(t3,(1500,740,1.5)),('sprint',(1500,800,1.8),.5),('L16-.1',(1520,890,2.6),.4),('L17-.1',(1340,790,1.9),.4)]); TR(c,S,t,'day',v,m2='sunset',k=ease((u-.35)/.6),sunp=(lerp(500,1500,u),lerp(150,540,u*u)) if 1 else None)
        x=1440+34*u; c.drawRect(skia.Rect.MakeXYWH(1478,960,12,60),F(0xFFFFFF)); Z(c,S,t,x,1010,.56,[(0,'happy'),('sprint','angry'),('L16','laugh'),('L17','shy')],mv=1.6 if sp<t<sp+3.6 else 0,look=(.6,0)); [c.drawCircle(x+40+i*18,900+((t*80+i*20)%50),5,F(0x8FD4F5)) for i in range(4)] if 0<u<1 else None
        A(c,S,t,'toby',1800,985,1.12,face=-1,pose=[(0,'up'),('sprint','up'),('sprint+2','hold'),('L16','shy')],emo=[(0,'laugh'),('sprint+2','sleepy'),('L16','shy')],look=(.6,.4)); flat(c,S,t,'mina',1200,1000,1.05,face=1,emo=[(0,'happy'),('sprint+2.2','sleepy'),('L17','happy')],pose=[(0,'up'),('sprint+1.5','idle'),('L17','shrug')],look=(.6,.3)); puffat(c,S,t,1560,560,.7,[(0,'laugh'),('sprint+2.4','closed'),('L16','shy')]); c.restore()
    else:
        tk=T('L18')+rng(S,'L18','E18')*.68<t<T('L19')-.1 or T('L20')-.1<t<T('E20')+.7
        if tk:
            a=T('L18')+rng(S,'L18','E18')*.68 if t<T('L19') else T('L20')-.1; q=t-a; TR(c,S,t,'day',(1500,760,1.4)); truck(c,lerp(700,2500,q/3.6),940,t,1.); Z(c,S,t,1500,1040,.5,'surprised',mv=1,look=(lerp(-.7,.9,q/3),-.8)); c.restore(); mem(c)
        else:
            TR(c,S,t,'sunset',S.tr(t,[(sa,(1480,880,2.5)),('L19-.1',(1560,740,1.9),0),('E20+.5',(1480,840,2.),0),('idea',(1760,760,1.9),.5)])); Z(c,S,t,1474,1010,.56,[(0,'sad'),('L20','sad'),('idea','surprised'),('L21','happy')],tears=sa+1<t<T('L19'),look=[(0,(.1,.5)),('idea',(.6,-.4))]); flat(c,S,t,'mina',1200,1000,1.05,face=1,emo=[(0,'sad'),('idea','happy')],look=(.6,.3)); A(c,S,t,'toby',1800,985,1.12,face=-1,pose=[(0,'think'),('L21','pointup')],emo=[(0,'sad'),('idea','surprised'),('L21','laugh')],look=(.6,.3)); puffat(c,S,t,1560,600,.7,[(0,'sad'),('L19','surprised'),('idea','happy')],look=(0,.5))
            if t>id_: k=back((t-id_)/.3); glow(c,1800,560,170*k+1,0xFFF3A0,.8); c.save(); c.translate(1800,570); c.scale(max(.01,k),max(.01,k)); circ(c,0,-20,40,0xFFE27A,6); rr(c,-18,18,36,26,6,0xC9CED8,5); c.restore()
            c.restore()
    iris(c,t,S.dur)
def mem(c): p=skia.Path(); p.addRect(skia.Rect.MakeWH(W,H)); q=skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(60,50 if not VERT else 300,W-60,H-50 if not VERT else H-400),120,120); p.addPath(q); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p,F(0xFFF6E0,.94))
def sq(c,S,t): sky(c,'day'); wld(c,.12); sun(c,1380,150); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('tday'),0,0,LIN)
def podium(c,x,y=900): rr(c,x-150,y-60,300,90,8,0xB07A4E,6); rr(c,x-170,y-74,340,26,8,0xC9905C,5); c.drawPath(path(('M',x-150,y-46),('Q',x-75,y-8,x,y-46),('Q',x+75,y-8,x+150,y-46)),K(0x7A3FA0,11))
def s03(c,S,t):
    T=S.T; cu,lo,pr,pl=map(T,('cup','look','prac','plan'))
    if t<pr:
        cam(c,S.tr(t,[(0,(1700,540,1.)),(0,(1700,560,1.2),5),('L1-.1',(1430,650,1.7),.4),('cup',(1760,560,1.5),.5),('L3-.1',(2060,650,1.7),0),('L4-.1',(2230,650,1.7),.3),('L5-.1',(2060,650,1.9),.3),('L6-.1',(2250,650,1.6),.3),('look',(1760,560,1.5),.4),('L7-.1',(1760,520,2.1),.5)]),ww=TW); sq(c,S,t); podium(c,1700)
        A(c,S,t,'mayor',1690,832,1.18,face=1,pose=[(0,'up'),('E0','hips'),('cup','open'),('look','hug'),('L7','hug')],emo=[(0,'laugh'),('E0','happy'),('L7','shy')],look=[(0,(.2,.1)),('look',(.7,.1))]); rr(c,1830,800,90,130,6,0x7A3FA0,6)
        if t>cu-.1: k=back((t-cu+.1)/.4); cupg(c,1875,800,.72*max(.01,k)); [c.drawLine(1875+cos(a)*90,740+sin(a)*90,1875+cos(a)*120,740+sin(a)*120,K(0xFFF3A0,8,.8)) for a in[i*pi/5+t*.6 for i in range(10)]]
        A(c,S,t,'toby',1400,985,1.12,face=1,pose=[(0,'idle'),('L1','up'),('E1','idle')],emo=[(0,'happy'),('L1','laugh')],look=(.4,-.4)); A(c,S,t,'mina',1260,990,1.12,face=1,emo='happy',look=(.6,-.4)); Z(c,S,t,1530,1020,.4,'happy',look=(.6,-.6)); puffat(c,S,t,1130,480,.8,'happy',look=(.6,.2))
        A(c,S,t,'bob',2060,985,1.14,face=-1,pose=[(0,'idle'),('cup','up'),('L3','hips'),('L5','shrug'),('E5','idle')],emo=[(0,'happy'),('cup','laugh'),('L3','happy'),('L5','sad'),('E5','happy')],look=(.4,-.1)); sock(c,2060,985,1.14,-1)
        XB.pop('rosa',None); A(c,S,t,'rosa',2230,1000,1.14,face=-1,pose=[(0,'idle'),('cup','up'),('L3','hold')],emo=[(0,'happy'),('cup','surprised'),('L3','happy')],look=(.5,.1),hold=needles(t) if t>T('L3') else None)
        A(c,S,t,'lee',2390,975,1.12,face=-1,pose=[(0,'idle'),('cup','up'),('L3','think')],emo='happy',look=(.5,-.1)); A(c,S,t,'ann',2530,990,1.12,face=-1,pose=[(0,'idle'),('cup','up'),('L3','idle')],emo='happy',look=(.5,-.1))
        if t>T('L6')-.3: scarf(c,[(2170,880),(2200,1010),(2300,1040),(2420,1030)]+[(2420+i*90,1036+(i%2)*14) for i in range(1,8)])
        c.restore()
    elif t<pl:
        cam(c,S.tr(t,[(pr,(960,560,1.05)),('L9-.1',(900,660,1.5),1.2)])); wld(c); c.drawImage(IM('bedm'),0,0,LIN); slow=t*.45; glow(c,470,560,300,0xFFE3A0,.5); XH['mayor']=lambda c,C,t,tk,e:None
        k=ease((t-pr)/3); char(c,'mayor',760,862,1.16,1,slow,sit=True,shadow=False,pose='wave' if t>T('L9') else 'hips',emo=S.st(t,[(0,'happy'),('L9','sleepy'),('E9','closed')]),talk=S.talk('mayor',t)*.7,cap=True,look=(.6,.3)); XH.pop('mayor'); teddy(c,1000,868,1.2)
        p=path(('M',690,800),('Q',900,750,1290,800),('L',1296,960),('L',690,960),close=True); c.drawPath(p,F(0x9A7BE8)); [c.drawCircle(740+i*70,840+(i%2)*60,14,F(0xFFD84A)) for i in range(8)]; c.drawPath(p,K(OL,6)); zzz(c,820,560,t) if t>T('E9') else None; c.restore()
    else:
        cam(c,S.tr(t,[(pl,(1290,640,1.5)),('L10-.1',(1400,660,1.8),.4),('L11-.1',(1470,780,1.8),.6),('L12-.1',(1530,900,3.0),.4)]),ww=TW); sq(c,S,t); A(c,S,t,'toby',1380,985,1.13,face=1,pose=[(0,'up'),('E10','hips'),('L11','think'),('L12','face')],emo=[(0,'laugh'),('L11','surprised'),('L12','surprised')],look=[(0,(.4,0)),('L11',(.6,.6))]); A(c,S,t,'mina',1210,985,1.13,face=1,emo=[(0,'happy'),('L11','surprised')],look=(.6,.3)); puffat(c,S,t,1060,560,.8,'happy',look=(.6,.3)); Z(c,S,t,1540,1015,.52,[(0,'happy'),('L12','laugh')],look=(.5,-.3),st=.3*(t>T('L12')),mv=1 if t>T('L12') else 0); [c.drawLine(1440-i*22,1008-i*20,1470-i*22,1008-i*20,K(0xFFFFFF,6,.8)) for i in range(3)] if t>T('L12') else None; c.restore()
    iris(c,t,S.dur)
RL=(('mayor',440,960,1.15),('bob',330,985,1.1),('lee',225,962,1.08),('ann',130,990,1.08),('rosa',35,975,1.1))
def runners(c,S,t,emo='happy',look=(.7,0),tt=None,frz=True,sc=0.,sleep=False,nst=0,only=None,lift=0.,**k):
    """everybody at the start line, not moving at all"""
    q=tt if tt is not None else (T0(t) if frz else t)
    for n,x,y,s in reversed(RL):
        if only and n not in only: continue
        po={'mayor':'reach','bob':'hips','lee':'reach','ann':'hips','rosa':'hold'}[n]; e=emo.get(n,'happy') if isinstance(emo,dict) else emo
        if n=='mayor' and nst: XH['mayor']=lambda c,C,t_,tk,em:nest(c,C,t,1,nst>1)
        char(c,n,x,y,s,1,q if n!='rosa' else t,pose=po if not sleep else 'idle' if n!='rosa' else 'hold',emo='closed' if sleep else e,talk=S.talk(n,t),look=look,hold=needles(t if not sleep else 0) if n=='rosa' else None,lean=(5*sin(t*.9+x) if sleep else 6 if n in('mayor','lee') else 0),walk=lerp(-pi/2,-.15,lift) if n=='bob' and lift>0 else None); XH.pop('mayor',None)
        if n=='bob': a=lerp(-pi/2,-.15,lift); sock(c,x+((6.7+sin(a)*34)*s-8*s if lift>0 else 0),y-(max(0,cos(a))*24*s if lift>0 else 0),s)
        if sleep: zzz(c,x+30,y-330*s,t+x*.01)
    if sc>0: 
        P=[(80,878),(110,960),(200,930),(260,960),(330,900),(400,950),(470,900),(520,960),(600,1030)]+[(680+i*90,1030+(i%2)*16) for i in range(16)]; m=2+sc*(len(P)-2); j=int(m); pp=P[:j]+([(lerp(P[j-1][0],P[j][0],m-j),lerp(P[j-1][1],P[j][1],m-j))] if j<len(P) else []); scarf(c,pp) if len(pp)>1 else None
def T0(t): return .6+.0*t
def s04(c,S,t):
    T=S.T; sl,bk_,ft,du,zo=map(T,('slow','blink','foot','ducks','zoom')); x=470+max(0,t-sl)*1.7; zz=x
    v=S.tr(t,[(0,(760,560,1.05)),(0,(1000,620,1.45),2.5),('L1',(420,690,1.45),.6),('L1+.5',(330,690,1.6),2.2),(T('E1')-2.2,(60,700,1.6),1.5),(T('E1')-.9,(480,900,2.2),.5),('L2-.1',(700,560,1.4),.4),('slow',(420,560,1.1),.15),('L3-.1',(1010,640,1.7),0),('L4-.1',(420,660,1.35),0),('blink',(470,600,2.6),0),('L5+.4',(1010,640,1.7),0),('foot',(350,880,2.4),0),('L7-.1',(1010,640,1.7),0),('zoom',(520,850,2.2),.5),('L9-.1',(700,760,1.8),.3),('L10-.1',(530,900,3.0),.3),('L11-.1',(540,900,2.8),0),('L11+2.2',(700,700,1.5),.8),('L12-.1',(480,560,1.05),0)])
    dk=du<=t<T('L7')-.1
    if dk: q=t-du; v=(lerp(700,3050,clamp(q/1.8)),720,1.4)
    TR(c,S,t,'day',v); 
    em={'mayor':'closed' if bk_+.3<t<bk_+.75 else 'surprised' if t>zo else 'happy','bob':'surprised' if ft<t<du or t>zo else 'happy','lee':'happy' if t<zo else 'surprised','ann':'happy' if t<zo else 'surprised'}
    fr=t>=sl; runners(c,S,t,em,(.6,.7) if t>zo+.4 else (.7,0),tt=None if fr else t,frz=fr,lift=max(0,sin(clamp((t-ft-.3)/(T('E6')-ft-.4))*pi)) if ft<=t<du else 0)
    A(c,S,t,'gus',720,850,.98,face=-1,pose=[(0,'hips'),('L2','pointup'),('slow','up'),('L3','hips')],emo='happy',hold=flagh(0x4E9A66,t),look=(.5,.2))
    if t<du: ducks4(c,560 if 0 else 470,1050,t,1.,False)
    elif t<T('L7')+20: 
        q=t-du; dx=470+q*1500; ducks4(c,min(dx,3150),1050,t,1.,dx<3150) if t<zo else None
    Z(c,S,t,x+60 if t>=du else x+60,1040,.42,[(0,'happy'),('L2','surprised'),('slow','happy'),('zoom','happy'),('L10','laugh')],mv=1.3 if t>sl else 0,look=(.6,-.1))
    puffat(c,S,t,1200,560,.75,[(0,'happy'),('slow','surprised'),('L7','laugh'),('zoom','surprised'),('L11','laugh')],face=-1,look=(.5,.2)); A(c,S,t,'mina',1010,985,1.12,face=[(0,1),('L1',-1),('L7',1),('zoom',-1)],pose=[(0,'hold'),('L3','hold')],emo=[(0,'happy'),('L3','laugh'),('L4','surprised'),('L5','surprised'),('L7','shy'),('zoom','surprised'),('L11','laugh')],hold=carrot,look=(.6,.1)); 
    if T('L8')<t: A(c,S,t,'toby',[('L8',1400),('L8+.5',780,1.2)],990,1.1,face=-1,pose=[(0,'idle'),('L9','up'),('L10','face'),('L11','shrug'),('L12','face')],emo=[(0,'scared'),('L11','shy')],look=(.6,.5))
    if T('L11')-.1<t<T('L11')+2.2: ruler(c,520,1052,150)
    TF(c); 
    if t>T('L12')-.1: k=back((t-T('L12')+.1)/.4); c.save(); c.translate(1080,420) if 0 else c.translate(200+280,250); c.scale(max(.01,k),max(.01,k)); circ(c,0,0,96,0xFFFFFF,9); [c.drawLine(cos(i*pi/6)*74,sin(i*pi/6)*74,cos(i*pi/6)*84,sin(i*pi/6)*84,K(OL,6)) for i in range(12)]; a=-pi/2+(t-T('L12'))*2; c.drawLine(0,0,cos(a)*66,sin(a)*66,K(OL,8)); a=-pi/2+(t-T('L12'))*.17-.6; c.drawLine(0,0,cos(a)*44,sin(a)*44,K(0xE5484D,10)); c.restore()
    c.restore(); iris(c,t,S.dur)
def s05(c,S,t):
    T=S.T; sc,su,fa,se=map(T,('scarf','sunset','far','see'))
    if t<fa:
        k=ease((t-su)/4.5); u=t/su; g=clamp((t-sc)/(su-sc)); slp=t>T('L4')+rng(S,'L4','E4')*.55
        TR(c,S,t,'day',S.tr(t,[(0,(600,540,1.)),(0,(460,540,1.25),3),('L0+2.6',(480,560,2.2),.8),('L1-.1',(470,570,2.6),.3),('scarf',(300,800,1.6),.6),('L2+1.2',(1000,700,1.05),2.4),('L3-.1',(350,680,2.1),0),('sunset',(500,560,1.05),.6)]),m2='sunset' if t<su+4.4 else 'night',k=k if t<su+4.4 else 1.,sunp=(lerp(300,1650,clamp(u)),lerp(420,130,sin(clamp(u)*pi*.8))) if t<su else (1500,lerp(420,700,k)))
        if t>su+2: q=ease((t-su-2)/2.4); c.restore(); TR(c,S,t,'night',(500,560,1.05)) if q>=1 else None; (wld(c) if q<1 else None)
        nk=1 if t>T('L0')+2.4 else 0
        runners(c,S,t,{'mayor':'surprised' if T('L1')<t<sc else 'happy','bob':'shy' if t>T('L3') else 'happy'},(.7,0) if t<T('L1') or t>sc else (.2,-.9),sc=.18+.82*g if t>sc else .1,sleep=slp,nst=nk)
        if not nk and t>T('L0')+1: q=(t-T('L0')-1)/1.4; bx,by=lerp(1000,440,q),lerp(250,470,q); ell(c,bx,by,26,18,0x5FB0D8,5); shp(c,poly([(bx-26,by),(bx-46,by-6),(bx-26,by+8)]),0xFFC928,3); shp(c,path(('M',bx,by),('L',bx+10,by-40*sin(t*20)),('L',bx+26,by),close=True),0x3F86B0,4); [c.drawLine(bx-50+i*8,by+8,bx-30+i*8,by+20,K(0x9A6B3E,5)) for i in range(4)]
        flies(c,t,10,100,1300,650,1000) if t>su+4.4 else None; TF(c); c.restore()
    elif T('L9')-1.2<=t<T('L10')-.1:
        # the open road, seen from behind him
        q=t-T('L9')+1.2; z=1+.05*q/8; sky(c,'night'); c.save(); c.translate(W/2,H*.5); c.scale(z,z); c.translate(-W/2,-H*.5); hz=H*.5
        glow(c,W/2,hz-250,420,0xFFF3C4,.6); c.drawCircle(W/2,hz-250,120,F(0xFFF3C4)); [c.drawCircle(W/2+a,hz-250+b,r,F(0xEAD9A0)) for a,b,r in((-40,-30,24),(44,20,18),(-10,50,14))]
        [c.drawPath(path(('M',-300,H),('L',-300,hz+dy),('Q',W*.25,hz-60+dy,W*.5,hz+dy),('Q',W*.78,hz-70+dy,W+300,hz-10+dy),('L',W+300,H),close=True),F(col)) for dy,col in((-6,0x35427E),(26,0x2F5A6A))]
        shp(c,path(('M',W/2-26,hz+20),('C',W/2-60,hz+120,W/2-260,hz+260,W/2-620,H+20),('L',W/2+620,H+20),('C',W/2+260,hz+260,W/2+60,hz+120,W/2+26,hz+20),close=True),0xA89AC0,6); c.drawPath(path(('M',W/2-6,hz+20),('L',W/2-90,H+20),('L',W/2+90,H+20),('L',W/2+6,hz+20),close=True),F(0xFFF3C4,.25))
        for i in range(16): r=(i/16+.04)**2; sd=1 if i%2 else -1; y=hz+30+r*(H*.5); x=W/2+sd*(60+r*900); flower(c,x,y-20*r-6,3+22*r,(0xBFC8FF,0xE8C8FF,0xFFF3C0)[i%3])
        flies(c,t,22,0,W,hz-80,H-60); X,Y=W/2,H-70-(0 if not VERT else 300); c.drawOval(skia.Rect.MakeLTRB(X-130,Y-12,X+130,Y+18),F(0x1A1030,.3)); shp(c,path(('M',X-96,Y+4),('Q',X-90,Y-70,X,Y-80),('Q',X+90,Y-70,X+96,Y+4),close=True),0xD8C08A,7)
        for d in(-1,1): c.drawPath(path(('M',X+d*20,Y-220),('Q',X+d*26,Y-262,X+d*38+sin(t*2+d)*4,Y-290)),K(OL,20)); c.drawPath(path(('M',X+d*20,Y-220),('Q',X+d*26,Y-262,X+d*38+sin(t*2+d)*4,Y-290)),K(0xD8C08A,10)); circ(c,X+d*38+sin(t*2+d)*4,Y-298,23,0xF2F2FF,6)
        circ(c,X,Y-206,46,0xD8C08A,7); c.drawLine(X-44,Y-214,X+44,Y-214,K(OL,19)); c.drawLine(X-44,Y-214,X+44,Y-214,K(0xC8404A,10)); circ(c,X,Y-112,92,0xD0763A,8); [c.drawCircle(X,Y-112,r,K(0x9A4A2A,8)) for r in(62,34)]; circ(c,X,Y-112,16,0x9A4A2A,0); c.restore()
    else:
        TR(c,S,t,'night',S.tr(t,[(fa,(700,560,1.)),('L5',(1300,840,1.9),2.6),('L6-.1',(1380,900,2.7),.3),('L7-.1',(1500,800,1.9),.4),('L8-.1',(1380,900,2.9),0),('L10-.1',(1580,790,1.8),0),('L11-.1',(1430,820,1.7),0),('E11',(1380,900,3.),.5),('L12-.1',(1560,780,1.7),0),('E12+.4',(1420,700,1.2),1.6)]) if t>=fa else (700,560,1.)); flies(c,t,16,900,2000,600,1000)
        Z(c,S,t,[(0,1340),('L6',1340),('E6',1364),('L12',1370),('E12+2',1384)],1012,.5,[(0,'happy'),('L6','laugh'),('L7','happy'),('L8','surprised'),('L10','happy'),('E11','happy'),('L12','laugh')],mv=1.4 if t<T('L7') or t>T('E12') else 0,look=[(0,(.6,0)),('L8',(.6,-.5)),('L10',(.6,-.05))],st=.35*(T('L6')<t<T('E6')))
        A(c,S,t,'toby',[('L6+.6',2500),('E6',1620,1.4)],985,1.12,face=-1,pose=[(0,'reach'),('L7','up'),('L8','shrug'),('L10','reach'),('L11','idle'),('E11+.8','shy'),('L12','wave')],emo=[(0,'scared'),('L10','scared'),('L11','surprised'),('E11+.6','happy')],look=(.6,.5)) if t>T('L6')+.6 else None
        flat(c,S,t,'mina',1130,1000,1.06,face=1,emo='happy',pose=[(0,'idle'),('L11','point'),('E11','idle')],look=(.6,.1)) if t>T('L6')+.6 else None; puffat(c,S,t,1380,620,.7,[(0,'happy'),('L7','surprised'),('L10','happy')],col=0xE4E8FF,look=(0,.6)); c.restore()
    iris(c,t,S.dur)
def s06(c,S,t):
    T=S.T; se,sh,an,re_,sl=map(T,('sea','shoe','ants','rest','slowly'))
    if t<se:
        MC(c,S,t,S.tr(t,[(0,(700,560,1.)),(0,(900,640,1.2),se)])); snail(c,lerp(560,900,t/se),980,.95,t,'happy',0,mv=1.3,look=(.6,-.1)); flies(c,t,18,0,2000,250,900); c.restore()
    elif t<sh:
        q=(t-se)/(sh-se); cam(c,(1000,560,1.05)); sky(c,'night'); wld(c); glow(c,1420,240,330,0xFFF3C4,.5); c.drawCircle(1420,240,96,F(0xFFF3C4)); [bunch(c,60+i*150,640,260+160*h01(33,i),i,0x3A5F8A) for i in range(14)]
        c.drawRect(skia.Rect.MakeLTRB(-200,630,2300,2600),F(0x3A5AA8)); c.drawLine(-200,630,2300,630,K(OL,6)); [c.drawOval(skia.Rect.MakeLTRB(1420-w,660+i*62,1420+w,672+i*62),F(0xFFF3C4,.5)) for i,w in enumerate((90,130,70,150,60,110))]; x=lerp(420,1500,q); y=800+sin(t*1.7)*12
        [c.drawOval(skia.Rect.MakeLTRB(x-300-i*70,y+30-i*6,x+60+i*20,y+70+i*8),K(0x8FB0F0,5,.6)) for i in range(3)]; c.save(); c.translate(x,y); c.rotate(sin(t*1.7)*5); shp(c,path(('M',-250,-20),('Q',0,130,270,-30),('Q',330,-60,300,-90),('Q',240,-40,120,-20),('Q',0,0,-250,-20),close=True),0x5FAF6A,8); c.drawPath(path(('M',-230,-14),('Q',0,40,270,-40)),K(0x3F8A4E,7)); snail(c,0,-8,.8,t,'happy',0,look=(.7,-.2),shadow=False,mv=.2); c.restore()
        [c.drawPath(path(('M',-200,Y_),*[('Q',-200+j*170+85+sin(t*1.5+i)*30,Y_-30,-200+(j+1)*170+sin(t*1.5+i)*30,Y_) for j in range(15)],('L',2400,1700),('L',-200,1700),close=True),F(cc,.9)) for i,(Y_,cc) in enumerate(((880,0x4A6CBE),(980,0x5A7ED0)))]; flies(c,t,12,0,1920,300,620); c.restore()
    elif t<an:
        w=T('L4')-.1; v=S.tr(t,[(sh,(1100,560,1.)),('L3-.1',(1060,440,1.9),.4),(w,(1100,560,.92),.5)]); MC(c,S,t,v); shoe(c,1080,1000,2.6); q=clamp((t-sh)/(T('L3')-sh)); X=lerp(560,1010,q); Y=lerp(980,520,ease(q)) if q<1 else 520; snail(c,X if q<1 else 1010,Y if q<1 else 512,.72,t,S.st(t,[(0,'happy'),('L3','shy'),('L4','surprised')]),S.talk('zoom',t),mv=1 if q<1 else 0,rot=-46*sin(q*pi) if q<1 else 0,look=(.5,.2),shadow=False); [c.drawPath(path(('M',760+i*50,470-((t*60+i*50)%160)),('Q',790+i*50,440-((t*60+i*50)%160),760+i*50,410-((t*60+i*50)%160))),K(0xA8D88A,10,.7)) for i in range(4)] if t>T('L3')-.3 else None; flies(c,t,10,0,2000,200,500); c.restore()
    elif t<re_:
        q=t-an; MC(c,S,t,S.tr(t,[(an,(1100,600,1.1)),('L6-.1',(1300,640,1.2),.5)])); snail(c,1000+q*3,985,.95,t,S.st(t,[(0,'surprised'),('L5','scared'),('L6','surprised'),('E6','happy')]),S.talk('zoom',t),mv=1.4,look=(lerp(-.6,.8,clamp(q/4)),.4)); ax=200+q*230; [ant(c,ax-i*130,1050+(i%2)*14,.95,t+i*.3,'happy') for i in range(9)]; ribbon(c,ax-1040,970,ax,970,t,14); [ (c.drawLine(ax-i*130,980,ax-i*130,1010,K(OL,6))) for i in range(9)]; flies(c,t,12,0,2400,200,800); c.restore()
        if t>T('L6')-.1: pass
    elif t<sl:
        TR(c,S,t,'night',S.tr(t,[(re_,(1960,800,1.7)),('L7-.1',(2100,780,1.9),.4),('L8-.1',(1940,900,2.8),0),('L9-.1',(2100,780,2.),0),('L10-.1',(1940,900,2.8),0)])); flies(c,t,16,1500,2500,600,1000); Z(c,S,t,1920,1012,.52,[(0,'sleepy'),('L8','happy'),('L10','surprised')],look=(.5,-.5)); flat(c,S,t,'toby',2150,1000,1.08,face=-1,emo=[(0,'happy'),('L9','shy')],pose=[(0,'idle'),('L9','shrug'),('E9','think')],look=(.6,.5)); flat(c,S,t,'mina',1690,1000,1.06,face=1,emo='happy',look=(.6,.3)); puffat(c,S,t,1930,600,.7,'happy',col=0xE4E8FF,look=(0,.6)); c.restore()
    elif T('L12')-.1<=t<T('L13')-.15:
        q=t-T('L12'); c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x1C3A4E,0x2F6A5A))); [bunch(c,W*(i/9),H+60,H*(.5+.4*h01(71,i)),i+40,0x2F7A5E) for i in range(11)]; z=1+.05*q; X,Y=W*.5,H*.5; c.save(); c.translate(X,Y); c.scale(z,z); shp(c,path(('M',-900,520),('Q',-300,120,900,-60),('Q',-100,330,-900,640),close=True),0x4FA66A,8); c.drawPath(path(('M',-860,560),('Q',-250,220,820,-40)),K(0x3A8A54,8)); r=250; glow(c,0,-40,430,0xCFE4FF,.4); c.save(); p=skia.Path(); p.addCircle(0,-40,r); c.clipPath(p,True); c.drawRect(skia.Rect.MakeLTRB(-r,-40-r,r,-40+r),grad(-290,210,(0x18204E,0x4A5AA8))); [c.drawCircle(-r+h01(72,i)*2*r,-40-r+h01(73,i)*2*r*.6,3,F(0xFFFFFF)) for i in range(26)]; glow(c,30,-90,170,0xFFF3C4,.6); c.drawCircle(30,-90,78,F(0xFFF3C4)); [c.drawCircle(30+a,-90+b,q_,F(0xEAD9A0)) for a,b,q_ in((-24,-20,14),(26,14,11),(-6,30,9))]; [bunch(c,-200+i*80,230,130,i+60,0x2A4A6E) for i in range(6)]; c.restore(); c.drawCircle(0,-40,r,K(0xEAF6FF,8)); c.drawArc(skia.Rect.MakeLTRB(-r+30,-40-r+30,r-30,-40+r-30),200,50,False,K(0xFFFFFF,18,.8)); c.restore()
    elif T('L13')-.15<=t<T('L14')-.1:
        q=t-T('L13'); k=ease((q-.6)/2.8); c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x1A2150,0x3A5A8A))); [c.drawCircle(h01(74,i)*W,h01(75,i)*H*.5,3,F(0xFFFFFF)) for i in range(40)]; [bunch(c,W*(i/9),H+60,H*(.4+.3*h01(76,i)),i+80,0x2F6A6E) for i in range(11)]; X,Y=W*.5,H*.42; p=path(('M',X,H+20),('Q',X-50,H*.75,X,Y)); c.drawPath(p,K(OL,38)); c.drawPath(p,K(0x5FAF6A,24)); c.save(); c.translate(X,Y); c.rotate(sin(t*1.2)*3+10*k); z=1.15 if not VERT else 1.
        for i in range(9): a=(i-4)*lerp(38,9,k); c.save(); c.rotate(a); c.scale(z,z); ell(c,0,-170,lerp(56,40,k),130,mix(0xF2A0C0,0xFFFFFF,.18*(i%2)),7); c.restore()
        circ(c,0,-10,74,0xFFC928,8); eyes(c,0,-22,26,13,16,'happy' if k<.45 else 'sleepy' if k<.85 else 'closed',t,2,(0,.2),bw=0); c.drawPath(path(('M',-16,14),('Q',0,28,16,14)),K(OL,6)); c.restore(); zzz(c,X+130,Y-190,t) if k>.9 else None
    else:
        TR(c,S,t,'night',S.tr(t,[(sl,(2050,840,1.8)),('L14-.1',(2130,900,2.6),.0),('L15-.1',(1990,900,2.9),.4),('E15+.4',(2060,760,1.5),1.4)])); flies(c,t,18,1500,2600,600,1000); q=t-sl; dx=q*4 if t<T('L12') else 14*2+(t-T('L14'))*4
        Z(c,S,t,1960+dx,1022,.52,[(0,'happy'),('L15','laugh')],mv=1,look=(.6,-.2) if t>T('L14') else (.6,0))
        c.save(); c.translate(2210+dx,1010); c.scale(-1,1); c.save(); c.translate(0,0); c.rotate(-0); 
        c.restore(); c.restore(); X=2180+dx; c.save(); c.translate(X+245,1024); c.rotate(-74); char(c,'toby',0,0,1.05,-1,t,pose='hug',emo=S.st(t,[(0,'happy'),('L14','surprised'),('L15','laugh')]),talk=S.talk('toby',t),shadow=False,look=(.4,.2)); c.restore(); flat(c,S,t,'mina',1700,985,1.06,face=1,emo='happy',look=(.6,.3)); puffat(c,S,t,1980,640,.7,'happy',col=0xE4E8FF,look=(.2,.6)); c.restore()
    iris(c,t,S.dur)
def ends(c,t,x,snapq=-1,s=.5):
    """the ants and the ribbon across the line"""
    if snapq<0: ribbon(c,x-26,962,x+16,1030,t,4,7)
    else: k=clamp(snapq/1.2); ribbon(c,x-26,962,x-50-40*k,1000+30*k,t,6,7); ribbon(c,x+16,1030,x+60+30*k,1040+20*k,t,6,7)
    ant(c,x-34,972,s,t*.3 if snapq<0 else t,'happy' if snapq<0 else 'laugh'); ant(c,x+4,1050,s,t*.3 if snapq<0 else t,'happy' if snapq<0 else 'laugh')
def s07(c,S,t):
    T=S.T; ha,ne,sn,so,wk,ru=map(T,('half','near','snap','song','wake','rush')); hit=sn+1.; X=S.tr(t,[(0,2700),(hit,2826,.01)],lin=True) if 0 else (lerp(2700,2822,clamp(t/hit)) if t<so else 2850)
    st=lerp(0,.95,ease((t-ne-.8)/(hit-ne-.8))) if t<hit else .95*(1-ease((t-hit-.6)/.6))
    if t<so:
        TR(c,S,t,'dawn',S.tr(t,[(0,(2500,560,1.05)),(0,(2700,740,1.4),4),('half',(2560,800,1.9),0),('L1+1',(2760,880,2.4),1.),('near',(2800,930,3.1),.8),('snap',(2830,940,3.9),.9),(hit+.1,(2830,860,2.4),.25),('L3-.1',(2640,740,1.7),.4),('L4-.1',(2840,890,3.),.3)]),7*(hit<t<hit+.5)); 
        flat(c,S,t,'toby',3060,990,1.08,face=-1,emo=[(0,'happy'),('near','surprised'),(hit,'laugh')],pose=[(0,'idle'),('near','face'),(hit,'up')],look=(.6,.4)); A(c,S,t,'mina',2560,950,1.1,face=1,pose=[(0,'hold'),(hit,'hold')],emo=[(0,'happy'),('L1+1','shy'),('near','surprised'),(hit,'laugh')],hold=carrot,look=(.6,.4),bob=26*abs(sin(t*9))*(hit<t)); puffat(c,S,t,2840,620,.7,[(0,'happy'),('near','surprised'),(hit,'laugh')],look=(0,.7),arms='up' if t>hit else 'idle')
        ends(c,t,2905,t-hit if t>hit else -1,.34); Z(c,S,t,X,1012,.5,[(0,'happy'),('near','angry'),(hit,'surprised'),('L3','surprised'),('L4','laugh')],mv=1.3 if t<hit else 0,st=st,look=(.7,0)); [c.drawCircle(X+60+i*14,930+((t*70+i*20)%44),4,F(0x8FD4F5)) for i in range(4)] if ne<t<hit else None
        TF(c); 
        c.restore(); (ltitle(c,SNP,W/2,H*.24,190 if not VERT else 150,0xFFD23F,back((t-hit)/.2)*(1+.03*sin(t*9)),36,-6),confetti(c,t,50,.35)) if hit<t<T('L4')-.1 else None; flash(c,max(0,1-abs(t-hit)/.15)*.8)
    elif t<wk:
        n=5; A5=(wk-so)/n; ph=min(n-1,int((t-so)/A5)); u=t-so-ph*A5; b=lambda i:24*abs(sin(t*7+i))
        if ph in(0,4):
            TR(c,S,t,'dawn',(2860+40*sin(t),700,1.5)); [duck(c,3200+i*70,1020+(i%2)*20-b(i),1.1,t,-1) for i in range(3)]; A(c,S,t,'mina',2640,985,1.12,face=1,pose='dance',emo='laugh',bob=b(1)); A(c,S,t,'toby',3060,985,1.12,face=-1,pose='dance',emo='laugh',bob=b(2)); snail(c,2850,1000-b(0)*.7,.72,t,'laugh',0,mv=2,look=(.3,-.2),rot=8*sin(t*7)); [ant(c,2560+i*90,1050-b(i)*.5,.6,t,'laugh',1) for i in range(8)]; puffat(c,S,t,2850,540,.85,'laugh',arms='up'); notes(c,2850,640,t,8); TF(c) if 0 else None; c.restore()
        elif ph==1: # carried by ants
            TR(c,S,t,'dawn',(1500+u*160,760,1.6)); x=1500+u*160; [ant(c,x-140+i*46,1030,.7,t+i*.2,'laugh') for i in range(7)]; snail(c,x,1000-abs(sin(t*9))*10,.8,t,'laugh',0,look=(.5,-.2),shadow=False); [duck(c,x-420-i*110,1040,1.15,t,1,walk=t*13+i) for i in range(4)]; A(c,S,t,'toby',x+380,985,1.1,walk=t*9,emo='laugh',pose='idle',face=1); notes(c,x,700,t,8); c.restore()
        elif ph==2: # flying on Puff
            sky(c,'gold'); [c.drawPath(poly([(W/2,H*.6),(W/2+cos(a)*2400,H*.6+sin(a)*2400),(W/2+cos(a+.2)*2400,H*.6+sin(a+.2)*2400)]),F(0xFFF6D8,.25)) for a in[i*pi/8+t*.4 for i in range(16)]]; X,Y=W/2+sin(t*2)*160*(.5 if VERT else 1),H*.62+cos(t*2.6)*60; puff(c,X,Y,2.3 if not VERT else 1.9,t,'laugh',.4,arms='up'); snail(c,X,Y-(150 if not VERT else 126),1.05,t,'laugh',.4*abs(sin(t*6)),look=(.4,0),mv=.6,shadow=False); [c.drawCircle((i*260-t*300)%(W+400)-200,H*.2+(i%3)*H*.3,46,F(0xFFFFFF,.6)) for i in range(8)]
        else: # number one, everywhere
            c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0xF08A3C,0xF2668B))); cols,rows=(4,2) if not VERT else (2,4)
            for i in range(cols*rows): X=W*(i%cols+.5)/cols; Y=H*(i//cols+.82)/rows; c.save(); c.translate(X,Y-30*abs(sin(t*7+i))); c.rotate(10*sin(t*7+i*pi)); snail(c,0,0,1.15,t+i*.1,'laugh',.5*abs(sin(t*6+i)),1 if (i+i//cols)%2 else -1,shell=PC[(i+int(u*2.2))%6],mv=1.5,num=False); c.restore()
        confetti(c,t,46); [flash(c,max(0,1-abs(t-so-i*A5)/.12)*.6,0xFFF3C4) for i in range(1,n)]
    elif t<ru+.0:
        TR(c,S,t,'day',S.tr(t,[(wk,(450,560,1.2)),('L5-.1',(350,680,2.),.5),('L6-.1',(80,680,1.9),.4)])); runners(c,S,t,{'bob':'surprised','rosa':'laugh' if t>T('L6') else 'surprised','lee':'surprised','ann':'surprised','mayor':'closed'},(.7,.1),frz=False,sc=1.,nst=1); TF(c); c.restore()
    else:
        q=t-ru; cr=T('L7')+rng(S,'L7','E7')*.55
        TR(c,S,t,'day',S.tr(t,[(ru,(900,600,1.1)),(ru,(2500,640,1.15),2.6),('L7-.1',(2860,640,1.3),.5),('L8-.1',(2960,680,1.7),0),('L9-.1',(3080,680,1.7),.4),('E9+.3',(2700,640,1.1),.6)])); Z(c,S,t,2850,1040,.5,[(0,'surprised'),('L7','laugh'),('L8','surprised')],look=(-.5,-.3)); A(c,S,t,'mina',2690,960,1.1,face=[(0,-1),('L7+1',1)],emo=[(0,'surprised'),('L7','laugh'),('L8','surprised')],look=(.5,0)); A(c,S,t,'toby',3340,960,1.1,face=-1,emo=[(0,'surprised'),('L7','laugh'),('L9','surprised')],pose='idle' if t<T('L7') else 'up' if t<T('L8') else 'face',look=(.5,0))
        for i,(n,x) in enumerate((('rosa',3010),('bob',3140),('lee',3235),('ann',2935))): A(c,S,t,n,[('rush',330-i*90),('rush+.2',x,3.+i*.12)],985+(i%2)*20,1.1,face=[(0,1),('L8',-1)] if n!='rosa' else [(0,1),('L9',-1)],pose=[(0,'reach'),('L7','up'),('L8','face' if n=='rosa' else 'idle'),('L9','shrug' if n=='bob' else 'think')],emo=[(0,'laugh'),('L8','surprised')],look=[(0,(.5,.2)),('L8',(.3,.8)),('L9',(.5,0))])
        puffat(c,S,t,2560,560,.75,'laugh' if t<T('L8') else 'surprised'); TF(c); c.restore()
    iris(c,t,S.dur)
def s08(c,S,t):
    T=S.T; d2,d3,ho,wa,th,gi=map(T,('day2','day3','home','walk','there','give'))
    if t<wa:
        i=(t>=d2)+(t>=d3)+(t>=ho); m=('day','rain','sunset','night')[i]; v=S.tr(t,[(0,(700,560,1.05)),(0,(460,640,1.6),1.2),('day2',(480,600,1.5),0),('day3',(470,570,1.9),0),('home',(1500,560,1.),0),(T('L3')+1.2,(700,560,1.),2.5),('L4-.1',(460,650,1.8),.5),('E4+.4',(600,560,1.05),1.),('L5-.1',(460,650,2.),.4)]); TR(c,S,t,m,v)
        XH['mayor']=lambda c,C,t_,tk,e:nest(c,C,t,1,i>1); A(c,S,t,'mayor',440,975,1.18,face=1,pose=[(0,'reach'),('L0','up'),('day2','hips'),('day3','reach'),('home','idle'),('L4','shrug'),('E4','shy')],emo=[(0,'happy'),('L0','laugh'),('day2','sad'),('day3','surprised'),('home','sad'),('L4','surprised'),('E4','sad')],look=[(0,(.6,0)),('day3',(.3,-.9)),('home',(.6,0)),('L5',(.3,.4))],tears=t>T('E5')+.2); XH.pop('mayor')
        if i==0: [duck(c,900+j*80,1040,1.1,t,-1) for j in range(2)]
        if i==3 and t<T('L3')+3: pass
        TF(c); c.restore()
        if i==1: rain(c,t,200,x0=-100,x1=W+100,y1=H)
        q=min(t-x for x in(d2,d3,ho) if t>=x) if t>=d2 else 9; flash(c,max(0,1-q/.25)*.6,0x2A2A5E)
    else:
        mx=S.tr(t,[(wa,520),(wa,2150,T('E6')-wa+.6),('there',2560,1.6),('E7',2790,1.5)]); ov=t>T('E7')+1.5
        v=S.tr(t,[(wa,(700,560,1.1)),(wa+.4,(2100,600,1.15),T('E6')-wa),('there',(2960,840,2.0),.6),('L8-.1',(2850,680,1.7),.5),('L9-.1',(3000,860,2.3),0),('L10-.1',(3010,900,2.7),.6),('E10+.5',(2900,700,1.6),1.),('give',(2890,700,1.6),.3),('L12-.1',(3010,890,2.6),0),('L13-.1',(2890,680,1.5),.5)])
        if wa<=t<th: v=(mx+120,600,1.25)
        TR(c,S,t,'night',v); flies(c,t,16,1200,3300,600,1000) if t>th else None; X=S.tr(t,[(wa,520)]) 
        c.drawLine(3090,1010,3090,900,K(OL,9)) if 0 else None; glow(c,3010,960,260,0xFFD978,.55); rr(c,3126,960,34,48,6,0xFFF0A8,4); c.drawArc(skia.Rect.MakeLTRB(3126,936,3160,976),180,180,False,K(OL,5))
        sit=t>T('L9')-.1; em=[(0,'sad'),('there','surprised'),('L8','surprised'),('L9','shy'),('L10','sad'),('E10+.6','happy'),('L12','happy'),('L13','laugh')]
        XH['mayor']=lambda c,C,t_,tk,e:nest(c,C,t,1,1)
        if not sit: A(c,S,t,'mayor',[(wa,520),(wa,2150,T('E6')-wa+.6),('there',2560,1.6),('E7',2800,1.5)],985,1.16,face=1,pose=[(0,'idle'),('L8','face')],emo=em,look=(.6,.5))
        else: flat(c,S,t,'mayor',2800,1000,1.12,face=1,pose=[(0,'shy'),('L10','idle'),('give','hold' if 0 else 'reach'),('L13','hug')],emo=em,look=(.6,.5),tears=T('L10')+2<t<gi)
        XH.pop('mayor'); cx=S.tr(t,[(0,3230),('give',3230),('give+.5',3090,.9)]) if t>gi else 3230
        treat(c,3100 if t<gi else 3190,1016,.42); Z(c,S,t,3000,1015,.52,[(0,'happy'),('L7','laugh'),('L8','happy'),('L10','sad'),('E10+.5','happy'),('give','surprised'),('L13','laugh')],face=-1,look=(.5,-.6),st=.3*(T('L7')<t<T('E7')),band=0xE5484D); cupg(c,3240 if t<gi else cx,1000 if t<gi else 1020,.5 if t<gi else .55); hearts(c,2940,760,t-T('L13'),9) if t>T('L13') else None; TF(c); c.restore()
    iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; ru,nx,he,ch,be=map(T,('rule','next','here','cheer','behind'))
    if t<ru:
        cam(c,S.tr(t,[(0,(1100,600,1.2)),(0,(1300,740,1.7),4)]),ww=2400); sky(c,'day'); wld(c,.12); sun(c,1500,160); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('glush'),0,0,LIN); X=1300; q=t%5; dv=T('L0')+rng(S,'L0','E0')*.62; s_=.62
        if t<dv: cupg(c,X,1010,1.35,t,True); Z(c,S,t,1010,1010,.6,'happy',look=(.6,-.4),mv=1)
        else: cupg(c,X,1010,1.35,t,True); u=t-dv; c.save(); c.clipRect(skia.Rect.MakeLTRB(X-400,300,X+400,787)); snail(c,X-6,830+sin(t*3)*8-150*max(0,sin(clamp(u/.8)*pi))*(u<.8),.62,t,'laugh',0,look=(.3,-.2),shadow=False,mv=.8); c.restore(); c.drawPath(path(('M',X-102,784),('Q',X,802,X+102,784)),K(0x9ADCF5,9)); [c.drawCircle(X+(j-5)*20*(1+u),760-160*sin(clamp(u/.9)*pi)*h01(j,9),8,F(0x5FB8E8)) for j in range(11)] if u<.9 else None
        c.restore()
    elif t<nx:
        cam(c,S.tr(t,[(ru,(1700,560,1.2)),('L2-.1',(1700,560,1.6),.5)]),ww=TW); sq(c,S,t); podium(c,1700); A(c,S,t,'mayor',1700,832,1.2,pose=[(0,'hips'),('L2','pointup'),('L2+2.4','up')],emo=[(0,'happy'),('L2','happy'),('E2-.5','laugh')],look=(.2,0)); [A(c,S,t,n,x,985+(i%2)*12,1.12,face=1 if x<1700 else -1,pose='idle' if t<T('E2')-.6 else 'up',emo='happy' if t<T('E2')-.6 else 'laugh',look=(.4,-.4)) for i,(n,x) in enumerate((('mina',1240),('toby',1380),('bob',2010),('rosa',2150),('lee',1100),('ann',2300)))]; c.restore()
    else:
        u6=T('L6')-.1; m='day' if t<T('L4')-.1 else 'sunset' if t<u6 else 'night' if t<he-.1 else 'dawn'; X=S.tr(t,[(he-.1,2560),('cheer+2.6',2836,ch+2.6-he)]) if t>he-.1 else 2400
        if t<he-.1: v=S.tr(t,[(nx,(2980,600,1.2)),('L4-.1',(3000,600,1.5),.5),('L5-.1',(2860,640,1.7),0),('L6-.1',(2980,600,1.15),0)])
        else: v=S.tr(t,[(he-.1,(2760,760,1.6)),('cheer',(2860,620,1.15),.5),('L8-.1',(2850,890,2.7),.4),('behind',(2800,880,2.2),.5),('L9+1.6',(2620,890,2.6),1.4),('L10-.1',(2650,890,2.6),.3),('L11-.1',(2790,890,2.5),.4),('E11+.3',(2850,640,1.2),1.4)])
        TR(c,S,t,m,v); Q=t>ch
        # the waiting crowd with blankets
        FO=(('toby',2960,995),('mina',3060,1000),('rosa',3170,985),('bob',3270,1005),('mayor',3370,985)); el=ease((t-he)/.4) if t>he else 0
        rr(c,3060,860,0.1,.1,0,0xFFFFFF,0); [treat(c,3010+i*110,870,.6) for i in range(4)]; rr(c,2960,872,440,18,5,0xC9905C,5); [c.drawLine(q,890,q,930,K(OL,12)) for q in(2976,3384)]
        for i,(n,x,y) in enumerate(FO):
            f=-1; slp=u6<t<he-.1 and n!='mina'; sx=(lambda n_=n: None)
            if t<he+.1: flat(c,S,t,n,x+30,y+14,1.05,face=-1,emo='closed' if slp else 'happy',pose=S.st(t,[(0,'idle'),('L5','point' if n=='mina' else 'idle'),('E5','idle')]),look=(.6,-.1)); p=path(('M',x-40,y+18),('Q',x-34,y-86,x+34,y-92),('Q',x+100,y-80,x+104,y+18),close=True); shp(c,p,PC[i],5); [c.drawLine(x-20+j*36,y-60,x-26+j*38,y+12,K(mix(PC[i],0xFFFFFF,.5),6)) for j in range(4)]; zzz(c,x+20,y-300,t+i*.4) if slp else None
            else: A(c,S,t,n,x+30,y,1.1,face=-1,pose='up' if t<T('L8')+3 or t>T('E11') else 'idle',emo='laugh' if t<be or t>T('L11') else 'surprised' if t<T('L10') else 'laugh',look=(.6,.3),bob=24*abs(sin(t*8+i))*(ch<t<T('L8')))
        puffat(c,S,t,2930,560,.75,[(0,'happy'),('L6','closed'),(he,'laugh'),('behind','surprised'),('L10','laugh')],look=(-.5,.2),arms='up' if he<t<T('L8') else 'idle',col=0xFFFFFF if m!='night' else 0xE4E8FF)
        if t>he-.1:
            Z(c,S,t,X,1015,.5,[(0,'happy'),('L8','laugh'),('behind','surprised'),('L11','happy')],face=1 if t<be+.6 else -1,look=(.5,-.1),mv=1 if t<ch+2.6 else 0,band=0xE5484D); treat(c,2930,1030,.36) if t>T('L11')-.1 else None
            if t>be: bx=S.tr(t,[('behind',2330),('behind+.2',2640,T('L10')-be),('L10',2660,1.5)]); snail(c,bx,1020,.3,t,S.st(t,[(0,'happy'),('L10','laugh')]),S.talk('dot',t),1,(.6,-.3),mv=1.3 if t<T('L10')+1.5 else 0,num=False,shell=0xF2668B,skin=0xFBE3B0,band=0,bow=1); hearts(c,2730,860,t-T('E11'),8) if t>T('E11') else None
        TF(c); c.restore(); confetti(c,t,46,.3) if ch<t<T('L8')+1 or t>T('E11')+.4 else None
        ts=[T('L4')-.1,u6,he-.1]; [flash(c,max(0,1-abs(t-q)/.2)*.5,0x2A2A5E) for q in ts]
    iris(c,t,S.dur)
def s10(c,S,t):
    TR(c,S,t,'day',(1500,540,1.)); c.restore()
    def fr(): w=W/2; snail(c,w-40,1050-16*abs(sin(t*5)),1.15,t,'laugh',.4*abs(sin(t*6)),mv=1.4,look=(.3,-.1)); snail(c,w-250,1052-14*abs(sin(t*5+1)),.6,t,'laugh',.4*abs(sin(t*6+1)),mv=1.4,num=False,shell=0xF2668B,skin=0xFBE3B0,band=0,bow=1); cupg(c,w+230,1050,.95); puff(c,w-10,700+sin(t*2)*20,.7,t,'laugh',.4,arms='up'); [duck(c,W+100-((t*150+i*130)%(W+400)),1070,1.1,t,-1,walk=t*13+i) for i in range(4)]
    endcard(c,S,t,(('mayor',-850),('rosa',-700),('mina',-540),('toby',-390),('bob',400),('ann',540),('lee',690),('gus',850)),fr)
from scenes import sub
FN={n:globals()[n] for n in SC}
