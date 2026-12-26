from eng import *
def surf(w,h,fn,a=False):
    s=skia.Surface(w,h); c=s.getCanvas(); c.clear(0 if a else 0xff000000); fn(c); return s.makeImageSnapshot()
LIN=skia.SamplingOptions(skia.FilterMode.kLinear)
def mul(c,w,h,col): c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Color=0xff000000|col,BlendMode=skia.BlendMode.kMultiply))
def mulA(c,w,h,col): c.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Color=0xff000000|col,BlendMode=skia.BlendMode.kModulate))
def fluffy(c,x,y,s,col,a=1.,seed=0):
    n=6
    for i in range(n):
        r=(34+30*h01(seed,i))*s*(1-.45*abs(i-2.5)/2.5); c.drawCircle(x+(i-2.5)*42*s,y-r*.5,r,F(col,a))
    c.drawRoundRect(skia.Rect.MakeLTRB(x-130*s,y-26*s,x+130*s,y+10*s),18*s,18*s,F(col,a))
def cloudrow(w,h,col,a,seed,n,y0,y1,s0,s1):
    def f(c):
        for i in range(n):
            x=h01(seed,i,1)*w; y=lerp(y0,y1,h01(seed,i,2)); s=lerp(s0,s1,h01(seed,i,3))
            for q in(-w,0,w): fluffy(c,x+q,y,s,col,1,seed+i)
    return surf(w,h,f,True)
def skyimg(cols,stars=0,seed=1):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,cols))
        for i in range(stars):
            r=1+2.2*h01(seed,i,4)**3; c.drawCircle(h01(seed,i,1)*W,h01(seed,i,2)*H*.85,r,F(0xFFFFFF,.35+.6*h01(seed,i,3)))
    return surf(W,H,f)
def hills(w,cols,seed,base=640,trees=True,h=1080):
    def f(c):
        for k,col in enumerate(cols):
            p=skia.Path(); p.moveTo(0,h)
            for x in range(0,w+20,20):
                u=x/w*2*pi; p.lineTo(x,base+k*70+34*sin(u*(2+k)+seed+k*2)+18*sin(u*(5+k)+seed*3))
            p.lineTo(w,h); p.close(); c.drawPath(p,F(col))
            if trees:
                for i in range(26):
                    x=h01(seed,k,i)*w; u=x/w*2*pi; y=base+k*70+34*sin(u*(2+k)+seed+k*2)+18*sin(u*(5+k)+seed*3); s=.6+.5*h01(seed,k,i,5)
                    c.drawRect(skia.Rect.MakeXYWH(x-4*s,y-30*s,8*s,40*s),F(mix(col,0x503020,.6))); 
                    for a,b,r in((0,-58,26),(-16,-42,20),(16,-42,20)): c.drawCircle(x+a*s,y+b*s,r*s,F(mix(col,0x205030,.35)))
    return surf(w,h,f,True)
ROOF=[0xC8553D,0x4E7FA8,0x8A5AA8,0xD98A3A,0x4E9A86,0xB8475F]
WALL=[0xF7DDB4,0xF3B8A0,0xBFE0D8,0xF5E3A3,0xD9C8EE,0xF2C7CF]
def building(c,x,w,h,seed,base=800,lit=False,wins=None):
    wc=WALL[seed%6]; rc=ROOF[(seed*5+2)%6]; y=base-h
    rr(c,x,y,w,h,4,wc,6); c.drawRect(skia.Rect.MakeXYWH(x+3,y+3,w*.16,h-6),F(0x201030,.07))
    if seed%3==0: p=poly([(x-22,y+6),(x+w/2,y-w*.42),(x+w+22,y+6)])
    elif seed%3==1: p=poly([(x-20,y+6),(x+30,y-84),(x+w-30,y-84),(x+w+20,y+6)])
    else: p=path(('M',x-16,y+6),('C',x+4,y-130,x+w-4,y-130,x+w+16,y+6),close=True)
    shp(c,p,rc,6); c.save(); c.clipPath(p,True)
    for j in range(5):
        for i in range(-1,int(w/34)+2): c.drawArc(skia.Rect.MakeXYWH(x+i*34+(j%2)*17-10,y-108+j*24,34,26),0,180,False,K(mix(rc,0x201030,.3),3))
    c.restore()
    cols=max(1,int(w/110)); 
    for fl in range(int((h-150)/125)):
        for i in range(cols):
            wx=x+w*(i+.5)/cols-28; wy=y+34+fl*120; on=lit and h01(seed,fl,i)>.45
            rr(c,wx,wy,56,70,8,0xFFE08A if on else (0x5A6C9A if lit else 0xBEE6F5),5); c.drawLine(wx+28,wy,wx+28,wy+70,K(OL,4)); c.drawLine(wx,wy+34,wx+56,wy+34,K(OL,4))
            if on and wins is not None: wins.append((wx+28,wy+35))
            rr(c,wx-6,wy+70,68,12,4,0xB07A4E,4)
    dx=x+w*.5-32; rr(c,dx,base-104,64,104,10,ROOF[(seed+3)%6],5); circ(c,dx+50,base-50,4,0xF2C230,2)
    aw=min(w-20,190); ax=x+w/2-aw/2
    n=7
    for i in range(n):
        q=aw/n; p=path(('M',ax+i*q,base-150),('L',ax+(i+1)*q,base-150),('L',ax+(i+1)*q,base-122),('Q',ax+(i+.5)*q,base-104,ax+i*q,base-122),close=True); shp(c,p,0xFFFFFF if i%2 else rc,4)
def fountain(c,x,y,water=0.,t=0,front=True,back=True):
    st,sd=0xC9C3D4,0xA59DB8
    if back:
        ell(c,x,y-60,230,44,sd,6)
        ell(c,x,y-56,208,33,0x5FB8E8 if water else 0x8E7F86,4)
        if not water:
            for i in range(6): c.drawPath(path(('M',x-130+i*50,y-66+(i%2)*14),('L',x-112+i*50,y-54),('L',x-122+i*50,y-42)),K(0x6A5C64,3))
        rr(c,x-24,y-230,48,180,12,st,6); ell(c,x,y-226,104,24,sd,6); ell(c,x,y-229,86,15,0x5FB8E8 if water else 0x8E7F86,3); rr(c,x-14,y-292,28,66,10,st,5); circ(c,x,y-304,20,st,5)
        if water:
            for sg in(-1,1):
                for k in range(3):
                    w=60+k*34; c.drawPath(path(('M',x,y-316),('Q',x+sg*w*.7,y-400+k*24,x+sg*w*(1+.05*sin(t*9+k)),y-70)),K(0xBFE9FF,7,.8))
    if front:
        p=path(('M',x-230,y-60),('Q',x,y+14,x+230,y-60),('L',x+214,y-4),('Q',x,y+58,x-214,y-4),close=True); shp(c,p,st,6)
        for i in range(-3,4): c.drawLine(x+i*58,y-22+18*(1-(i/3.4)**2),x+i*56,y+2+24*(1-(i/3.4)**2),K(sd,5))
TW=3400
def town(c,wins,lit=False,wet=False):
    x=-40;i=0
    while x<TW-60:
        w=210+int(120*h01(7,i)); h=330+int(190*h01(8,i))
        if 1380<x+w and x<2010:
            if x<1390: w=1390-x
            else:
                x=2010; 
                i+=1; continue
        if w>90: building(c,x,min(w,TW-x),h,i,lit=lit,wins=wins)
        x+=w+(10 if w>90 else 0); i+=1
    # town hall
    rr(c,1400,330,600,470,4,0xF4EBDD,6); shp(c,poly([(1370,336),(1700,190),(2030,336)]),0x7A3FA0,6); circ(c,1700,275,34,0xFFFFFF,6); c.drawLine(1700,275,1700,254,K(OL,5)); c.drawLine(1700,275,1716,282,K(OL,5))
    rr(c,1560,352,280,46,8,0xF2C230,5); text(c,'TOWN HALL',1700,386,34,OL)
    for q in(1430,1540,1810,1920): rr(c,q,410,46,390,6,0xFFFFFF,5)
    rr(c,1620,560,160,240,60,0x6B4A32,6); c.drawLine(1700,562,1700,800,K(OL,5))
    for q in(1484,1862): 
        rr(c,q,440,50,80,24,0xFFE08A if lit else 0xBEE6F5,5); wins.append((q+25,480)) if lit else None
    # ground
    c.drawRect(skia.Rect.MakeLTRB(0,798,TW,2600),F(0x9FB8A8 if wet else 0xE3C08E)); c.drawRect(skia.Rect.MakeLTRB(0,798,TW,836),F(0xB5C7CB if wet else 0xD3CBBE)); c.drawLine(0,838,TW,838,K(OL,5)); c.drawLine(0,799,TW,799,K(OL,5))
    for i in range(int(TW/90)): c.drawLine(i*90+20,802,i*90+10,834,K(0x8E8894,3))
    for i in range(150):
        a,b=h01(3,i,1)*TW,862+h01(3,i,2)*200
        if wet: c.drawOval(skia.Rect.MakeLTRB(a-30-50*h01(3,i,3),b-6,a+60,b+7),F(0xCDEBFA,.35))
        else: c.drawPath(path(('M',a,b),('l' if 0 else 'L',a+22,b+8),('L',a+34,b-4),('L',a+58,b+6)),K(0xBF9560,3))
    # lamps, bunting
    for q in(480,1200,2230,2950):
        c.drawLine(q,800,q,560,K(OL,18)); c.drawLine(q,800,q,560,K(0x4E5A6E,9)); circ(c,q,545,24,0xFFE9A0 if lit else 0xFFFFFF,5); wins.append((q,545)) if lit else None
    for k in range(3):
        a=(480,1200,2230)[k]; b=(1200,2230,2950)[k]
        if k==1: continue
        c.drawPath(path(('M',a,570),('Q',(a+b)/2,680,b,570)),K(OL,4))
        for i in range(1,12):
            u=i/12; X=a+(b-a)*u; Y=570+4*u*(1-u)*55; shp(c,poly([(X-15,Y),(X+15,Y),(X,Y+32)]),ROOF[i%6],3)
def townimg(lit=False,wet=False,tint=None):
    wins=[]
    def f(c):
        town(c,wins,lit,wet)
        if tint:
            mulA(c,TW,H,tint)
            for a,b in wins: glow(c,a,b,120,0xFFD978,.5)
    return surf(TW,max(H,1080),f,True)
GW=2400
def fence(c,x0,x1,y=806,col=0xF4EEE2):
    for q in(-86,-36): rr(c,x0-10,y+q,x1-x0+20,16,4,col,4)
    x=x0
    while x<=x1: shp(c,poly([(x-15,y),(x-15,y-112),(x,y-134),(x+15,y-112),(x+15,y)]),col,4); x+=52
def sunflower(c,x,y,g,t,s=1.):
    """g 0 wilted ->1 healthy; >1 taller"""
    h=(150+90*min(g,1)+max(0,g-1)*560)*s; gg=min(1,g); sway=sin(t*1.5)*8*gg
    tipx=x+lerp(70,6,gg)*s+sway; tipy=y-h*lerp(.62,1,gg)
    stem=mix(0x9A8B4A,0x4FA64B,gg); m=(x+lerp(-6,-14,gg)*s,y-h*1.1 if gg<.6 else y-h*.6)
    p=path(('M',x,y),('Q',*m,tipx,tipy)); c.drawPath(p,K(OL,22*s)); c.drawPath(p,K(stem,12*s))
    n=1+int(gg*2)+int(max(0,g-1)*6)
    for i in range(n):
        u=.3+.5*i/max(1,n-1) if n>1 else .4; sd=1 if i%2 else -1
        px=(1-u)**2*x+2*u*(1-u)*m[0]+u*u*tipx; py=(1-u)**2*y+2*u*(1-u)*m[1]+u*u*tipy
        dr=lerp(30,-22,gg)*s; shp(c,path(('M',px,py),('Q',px+sd*34*s,py+dr-24*s,px+sd*74*s,py+dr),('Q',px+sd*36*s,py+dr+20*s,px,py),close=True),stem,4)
    c.save(); c.translate(tipx,tipy); c.rotate(lerp(115,8,gg)+sway*.4); k=s*lerp(.72,1.15,gg); c.scale(k,k)
    pc=mix(0xB99A4E,0xFFC928,gg)
    for r0,off in((0,0),(1,.5)):
        for i in range(12):
            c.save(); c.rotate((i+off)*30); ell(c,0,-52,13,lerp(22,30,gg),mix(pc,0xE08A1E,.3*(1-r0)),3.5); c.restore()
    circ(c,0,0,38,0x7A4A2A,5)
    if gg>.85:
        for q in(-1,1): c.drawPath(path(('M',q*13-7,-4),('Q',q*13,-14,q*13+7,-4)),K(OL,4))
        c.drawPath(path(('M',-11,9),('Q',0,21,11,9)),K(OL,4))
    c.restore()
def garden(c,lush):
    g=0x7CC36A if lush else 0xDDBF7C; 
    c.drawRect(skia.Rect.MakeLTRB(0,790,GW,2600),F(g)); c.drawLine(0,790,GW,790,K(OL,5))
    fence(c,740,GW)
    # cottage
    rr(c,60,430,560,372,6,0xF7E3C0,6); p=path(('M',10,446),('L',150,226),('Q',340,190,530,226),('L',672,446),close=True); shp(c,p,0xC8553D,6); c.save(); c.clipPath(p,True)
    for j in range(9):
        for i in range(18): c.drawArc(skia.Rect.MakeXYWH(i*40+(j%2)*20-10,196+j*28,40,30),0,180,False,K(0x96392A,3))
    c.restore(); rr(c,470,150,64,110,4,0xA9705A,5)
    rr(c,290,580,120,222,56,0x4E9A86,6); circ(c,388,700,7,0xF2C230,3)
    for q in(120,456): rr(c,q,540,110,110,10,0xBEE6F5,6); c.drawLine(q+55,540,q+55,650,K(OL,5)); c.drawLine(q,595,q+110,595,K(OL,5)); rr(c,q-10,650,130,26,6,0xB07A4E,5)
    if lush:
        for q in(120,456):
            for i in range(6): circ(c,q+i*22,644,13,ROOF[i%6] if i%2 else 0xFFD84A,3)
    for i in range(170):
        a,b=h01(5,i,1)*GW,815+h01(5,i,2)*250
        if lush:
            for d in(-8,0,8): c.drawLine(a,b,a+d,b-20-8*h01(i),K(0x4FA64B,4))
            if i%3==0 and (b<880 or b>1000): cc=[0xF2668B,0xFFD84A,0xFFFFFF,0x9A7BE8][i%4]; [c.drawCircle(a+7*cos(q*1.26),b-26+7*sin(q*1.26),6,F(cc)) for q in range(5)]; c.drawCircle(a,b-26,5,F(0xF08A3C))
        else: c.drawPath(path(('M',a,b),('L',a+20,b+9),('L',a+36,b-3)),K(0xBD9A58,3))
    # rows bed
    ell(c,980,934,150,26,0x8A5F3E if lush else 0xA57F52,5)
    for q in(1360,2060): c.drawLine(q,900,q,470,K(OL,24)); c.drawLine(q,900,q,470,K(0xB07A4E,14)); c.drawLine(q-46,492,q+46,492,K(OL,20)); c.drawLine(q-46,492,q+46,492,K(0xB07A4E,11))
    c.drawPath(path(('M',1360,492),('Q',1710,540,2060,492)),K(OL,5))
def gardenimg(lush=False,tint=None):
    def f(c):
        garden(c,lush)
        if tint: mulA(c,GW,H,tint)
    return surf(GW,H,f,True)
def cloth(c,x,y,w,h,col,t,kind='sheet',sh=0.):
    q=lambda k: sin(t*2+x*.01+k)*(6+sh*22)
    if kind=='sheet':
        p=path(('M',x,y),('L',x+w,y+4),('C',x+w+q(0),y+h*.4,x+w+q(1),y+h*.7,x+w+q(2),y+h),('Q',x+w*.75,y+h+14+q(1),x+w*.5+q(2),y+h),('Q',x+w*.25,y+h-12,x+q(2.4),y+h),('C',x+q(1),y+h*.7,x+q(0),y+h*.4,x,y),close=True); shp(c,p,col)
        c.save(); c.clipPath(p,True); [c.drawLine(x+k*36+q(1)*.5,y,x+k*36+q(2),y+h+20,K(0xFFFFFF,9,.55)) for k in range(int(w/36)+1)]; c.restore()
    else:
        p=path(('M',x,y),('L',x+34,y),('L',x+36+q(0),y+70),('L',x+66+q(1),y+90),('Q',x+62+q(1),y+112,x+34+q(1),y+108),('L',x+2+q(0),y+92),close=True); shp(c,p,col); c.drawLine(x+2,y+14,x+32,y+14,K(0xFFFFFF,7))
    for a in((x+8,x+w-8) if kind=='sheet' else (x+16,)): rr(c,a-5,y-14,10,24,3,0xE9C46A,3)
def hall(c):
    c.drawRect(skia.Rect.MakeWH(2200,1080),grad(0,820,(0x3A3560,0x4C4478)))
    for i in range(19): c.drawRect(skia.Rect.MakeXYWH(i*120,0,60,800),F(0xFFFFFF,.03))
    c.drawRect(skia.Rect.MakeLTRB(0,640,2200,800),F(0x43305A)); c.drawLine(0,640,2200,640,K(0x241A3A,7))
    for i in range(16): rr(c,i*140+14,664,112,112,6,0x4E3A68,4,0x241A3A)
    c.drawRect(skia.Rect.MakeLTRB(0,800,2200,2600),F(0x5E4452)); c.drawLine(0,800,2200,800,K(0x241A3A,6))
    for i in range(1,5): c.drawLine(0,800+i*i*13,2200,800+i*i*13,K(0x47323F,4))
    rr(c,400,300,300,330,20,0x20285C,14,0x2C1F3E); c.save(); c.clipRect(skia.Rect.MakeXYWH(407,307,286,316)); c.drawRect(skia.Rect.MakeXYWH(400,300,300,330),grad(300,630,(0x1C2456,0x4C5AA0))); circ(c,610,390,44,0xFFF3C4,0); glow(c,610,390,150,0xFFF3C4,.5)
    for i in range(16): c.drawCircle(410+h01(9,i)*280,310+h01(9,i,1)*300,2,F(0xFFFFFF)); 
    c.restore()
    for sd in(0,1): p=path(('M',380+sd*340,270),('Q',430+sd*240,470,370+sd*360,660),('L',330+sd*440,660),('L',330+sd*440,270),close=True); shp(c,p,0x8A2F4E,6,0x2C1F3E)
    c.drawLine(310,270,790,270,K(0x2C1F3E,20)); c.drawLine(310,270,790,270,K(0xC9973A,11))
    # portrait
    rr(c,880,250,250,310,8,0xC9973A,7,0x2C1F3E); rr(c,904,274,202,262,4,0x7FA08A,5,0x2C1F3E); c.save(); c.clipRect(skia.Rect.MakeXYWH(906,276,198,258)); char(c,'mayor',1000,690,.92,1,.8,pose='hips',emo='happy',shadow=False); c.restore(); rr(c,930,574,150,34,6,0xC9973A,4,0x2C1F3E); text(c,'ME',1005,601,28,0x2C1F3E)
    mulA(c,2200,1080,0xB4B6E8)
    p=poly([(420,620),(700,620),(1150,1080),(560,1080)]); c.drawPath(p,F(0xBFD0FF,.10))
def jar(c,x,y,s=1.,lid=0.,back=False,big=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    p=path(('M',-104,-300),('C',-104,-268,-150,-262,-150,-214),('L',-150,-34),('Q',-150,0,-112,0),('L',112,0),('Q',150,0,150,-34),('L',150,-214),('C',150,-262,104,-268,104,-300),close=True)
    if back: c.drawPath(p,F(0xBFE6F5,.35))
    else:
        c.drawPath(p,F(0xDDF6FF,.16)); c.drawPath(p,K(0x4F6C8C,7)); c.drawPath(path(('M',-122,-200),('L',-122,-50)),K(0xFFFFFF,13,.75)); c.drawPath(path(('M',-96,-214),('L',-96,-170)),K(0xFFFFFF,9,.6))
        c.save(); c.translate(lid*255,-300-sin(min(1,lid)*pi)*190+lid**3*420); c.rotate(lid*62); rr(c,-120,-40,240,46,10,0xC9973A,6); [circ(c,-60+q*60,-17,5,OL,0) for q in range(3)]; c.restore()
    c.restore()
def tub(c,x,y,s,t,occ,rot=0,prop=1.,rope=False):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    # balloon
    R=path(('M',-330,-690),('C',-330,-1050,330,-1050,330,-690),('C',330,-540,150,-470,70,-385),('L',-70,-385),('C',-150,-470,-330,-540,-330,-690),close=True)
    for a,b in((-60,-235),(60,235),(-30,-120),(30,120)): c.drawLine(a,-392,b,-120,K(OL,6))
    b=R
    c.drawPath(b,F(0xF7DDB4)); c.save(); c.clipPath(b,True); cs=[0xE8607A,0xF7DDB4,0x5FB0D8,0xFFC928,0x7CC36A,0xF7DDB4,0x9A7BE8]
    for i in range(7):
        a0=-330+i*94.3; c.drawPath(path(('M',a0,-960),('Q',a0*1.05,-690,a0*.22,-385),('L',(a0+94.3)*.22,-385),('Q',(a0+94.3)*1.05,-690,a0+94.3,-960),close=True),F(cs[i])); c.drawPath(path(('M',a0,-960),('Q',a0*1.05,-690,a0*.22,-385)),K(OL,4))
    c.drawPath(path(('M',-330,-650),('Q',0,-560,330,-650)),K(OL,4))
    for a,b2,cc in((-190,-800,0x5FB0D8),(120,-850,0xE8607A),(170,-600,0xFFFFFF)): c.save(); c.translate(a,b2); c.rotate(a%30-14); rr(c,-34,-34,68,68,6,cc,4); [c.drawLine(q,-34,q,34,K(OL,2)) for q in(-14,14)]; c.restore()
    c.drawOval(skia.Rect.MakeLTRB(-240,-910,-60,-780),F(0xFFFFFF,.22)); c.drawRect(skia.Rect.MakeLTRB(150,-960,340,-380),F(0x201030,.12)); c.restore(); c.drawPath(b,K(OL,7))
    # propeller
    c.drawLine(-270,-60,-350,-60,K(OL,18)); c.drawLine(-270,-60,-350,-60,K(0xB8C4CE,9)); L=100*abs(cos(t*17*prop)) if prop else 95; ell(c,-352,-60-L/2,13,L/2+6,0xC8553D,4); ell(c,-352,-60+L/2,13,L/2+6,0xC8553D,4); circ(c,-352,-60,11,0xF2C230,4)
    if occ: occ(c)
    p=path(('M',-290,-130),('L',290,-130),('C',290,10,200,40,130,40),('L',-140,40),('C',-220,40,-280,-10,-290,-130),close=True); shp(c,p,0xFDFDFF,7)
    c.save(); c.clipPath(p,True); c.drawOval(skia.Rect.MakeLTRB(-330,-20,330,120),F(0xB9C6E0,.6)); c.restore()
    c.drawLine(-300,-130,300,-130,K(OL,30)); c.drawLine(-300,-130,300,-130,K(0xEAF0FA,18))
    for q in(-150,140): shp(c,path(('M',q-20,36),('Q',q-30,70,q-4,76),('Q',q+34,74,q+22,36),close=True),0xF2C230,5)
    c.drawPath(path(('M',262,-134),('L',262,-190),('Q',262,-214,296,-212),('L',318,-196)),K(OL,22)); c.drawPath(path(('M',262,-134),('L',262,-190),('Q',262,-214,296,-212),('L',318,-196)),K(0xF2C230,12))
    if rope: c.drawPath(path(('M',-220,20),('Q',-240+sin(t*3)*20,120,-225+sin(t*2)*18,230)),K(OL,13)); c.drawPath(path(('M',-220,20),('Q',-240+sin(t*3)*20,120,-225+sin(t*2)*18,230)),K(0xE9C46A,6))
    c.restore()
def bus(c,x,y,t,ducks,mv):
    y-=abs(sin(t*13))*4*mv
    rr(c,x-300,y-250,600,215,34,0xF08A3C,7); c.drawRect(skia.Rect.MakeLTRB(x-297,y-110,x+297,y-92),F(0xFFFFFF))
    for i in range(4):
        rr(c,x-262+i*118,y-222,98,88,12,0xCDEFFA,5)
        if ducks: c.save(); c.clipRect(skia.Rect.MakeXYWH(x-260+i*118,y-220,94,84)); duck(c,x-226+i*118,y-108,.95,t,-1); c.restore()
    rr(c,x-296,y-225,24,110,8,0xCDEFFA,5); rr(c,x+214,y-222,60,180,8,0xCDEFFA,5); rr(c,x-130,y-296,260,46,10,0xFFFFFF,5); text(c,'No. 7  POND',x,y-262,32,OL)
    for q in(-190,180): circ(c,x+q,y-34,42,0x3A3A48,6); circ(c,x+q,y-34,18,0xC9CED8,4); c.drawLine(x+q,y-34,x+q+16*cos(-x*.03),y-34+16*sin(-x*.03),K(OL,4))
def owl(c,x,y,s,t,talk):
    c.save(); c.translate(x,y+sin(t*6)*10); c.scale(s,s)
    fl=sin(t*12)
    for sd in(-1,1): shp(c,path(('M',sd*40,-20),('Q',sd*120,-90*fl-30,sd*190,-60*fl),('Q',sd*110,10,sd*40,30),close=True),0x8A6238)
    ell(c,0,10,62,78,0xA97B4A); ell(c,0,34,40,46,0xE8CFA0,0)
    for sd in(-1,1): shp(c,poly([(sd*20,-60),(sd*52,-96),(sd*56,-44)]),0xA97B4A); circ(c,sd*27,-26,30,0xFFF3D0,4); circ(c,sd*27,-26,20,0xFFC928,4); circ(c,sd*25,-26,10,OL,0)
    shp(c,poly([(-10,-12),(10,-12),(0,8+talk*16)]),0xF08A3C,4); c.restore()
def rain(c,t,n=260,a=.7,x0=-200,x1=2120,y0=-60,y1=1080,L=46,sp=1500,slant=.16,w=4,col=0xD6F0FF,seed=0):
    p=skia.Path(); h=y1-y0
    for i in range(n):
        y=(h01(seed,i,1)*h+t*sp*(.8+.4*h01(seed,i,2)))%h; x=x0+h01(seed,i,3)*(x1-x0)-y*slant; p.moveTo(x,y0+y); p.lineTo(x-L*slant,y0+min(h,y+L))
    c.drawPath(p,K(col,w,a))
def splashes(c,t,n=50,x0=0,x1=1920,y0=850,y1=1070,seed=5):
    for i in range(n):
        k=t*2.6+h01(seed,i); u=k%1; j=int(k); x=x0+h01(seed,i,j)*(x1-x0); y=y0+h01(seed,i,j,1)*(y1-y0)
        c.drawOval(skia.Rect.MakeLTRB(x-22*u,y-7*u,x+22*u,y+7*u),K(0xEAF8FF,3,round((1-u)*.8,1)))
def bolt(c,x,y,h,seed,a=1.,w=14):
    pts=[(x,y)]
    for i in range(7): pts.append((x+(h01(seed,i)-.5)*190,y+h*(i+1)/7))
    p=path(('M',*pts[0]),*[('L',*q) for q in pts[1:]]); c.drawPath(p,K(0xC9B8FF,w*3,.35*a)); c.drawPath(p,K(0xFFFDE0,w,a))
def rainbow(c,x,y,r,a):
    for i,cc in enumerate((0xFF6B6B,0xFFA94D,0xFFE066,0x69DB7C,0x5FB8E8,0x9A7BE8)): c.drawArc(skia.Rect.MakeLTRB(x-r+i*24,y-r+i*24,x+r-i*24,y+r-i*24),180,180,False,K(cc,26,round(a,2)))
