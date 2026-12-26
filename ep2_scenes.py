from scenes import *
import scenes as _s
CW=3000
def canyon(c):
    for k,(col,b,am) in enumerate(((0xE9A06A,330,120),(0xD9804F,470,90))):
        p=skia.Path(); p.moveTo(0,2600); x=0; i=0
        while x<CW:
            h=b+(h01(k,i,71)-.5)*2*am; w=130+170*h01(k,i,72); p.lineTo(x,h); p.lineTo(min(CW,x+w),h+14); x+=w; i+=1
        p.lineTo(CW,2600); p.close(); c.drawPath(p,F(col)); c.drawPath(p,K(OL,5)); c.save(); c.clipPath(p,True)
        for j in range(12): y=b-am+j*62; q=path(('M',0,y),*[('Q',a+75,y+(14 if (a//150+j)%2 else -14),a+150,y) for a in range(0,CW,150)]); c.drawPath(q,K(mix(col,0x7A3420,.32),9 if j%3 else 20))
        c.restore()
    c.drawRect(skia.Rect.MakeLTRB(0,800,CW,2600),F(0xE8B27C)); c.drawLine(0,800,CW,800,K(OL,5))
    for i in range(120): a,b=h01(81,i)*CW,830+h01(82,i)*230; c.drawPath(path(('M',a,b),('L',a+24,b+8),('L',a+44,b-3)),K(0xC48A55,3))
    for x,s in((260,1.),(1040,.8),(1960,1.15),(2700,.9)):
        for q,h,d in((0,150,0),(-46,80,60),(46,96,46)): 
            if q: c.drawPath(path(('M',x,812-d*s),('L',x+q*s,812-d*s),('L',x+q*s,812-(d+h*.5)*s)),K(OL,38*s)); c.drawPath(path(('M',x,812-d*s),('L',x+q*s,812-d*s),('L',x+q*s,812-(d+h*.5)*s)),K(0x5FA35A,27*s))
        c.drawLine(x,816,x,816-150*s,K(OL,48*s)); c.drawLine(x,816,x,816-150*s,K(0x6DB568,36*s)); circ(c,x,816-176*s,12*s,0xF2668B,3)
    for x,y,r in((640,858,60),(1500,850,46),(1580,866,64),(2350,860,58)): shp(c,path(('M',x-r*1.4,y+20),('C',x-r*1.5,y-r,x+r*1.2,y-r*1.5,x+r*1.4,y+20),close=True),0xC97B50,6)
def cave(c):
    c.drawRect(skia.Rect.MakeLTRB(0,-400,CW,2600),F(0x1D1838)); 
    for k,col in enumerate((0x2A2350,0x352C62)):
        p=skia.Path(); p.moveTo(0,-400); 
        for i in range(0,CW+60,60): p.lineTo(i,90+k*-70+190*h01(k,i,5)*(1 if i%120 else .35))
        p.lineTo(CW,-400); p.close(); c.drawPath(p,F(col))
    c.drawRect(skia.Rect.MakeLTRB(0,800,CW,2600),F(0x3A3068)); c.drawLine(0,800,CW,800,K(0x150F2C,6))
    for i in range(100): a,b=h01(91,i)*CW,826+h01(92,i)*230; c.drawLine(a,b,a+36,b+4,K(0x2C2454,4))
CRY=[(int(80+i*150+h01(i,31)*70),int(806 if i%3 else 838),.6+.8*h01(i,32),(0x7FE0F2,0xC79BFF,0xFF9BC8,0x9BFFC4)[i%4]) for i in range(20)]
def crystals(c,g,t):
    for i,(x,y,s,col) in enumerate(CRY):
        gi=clamp(g*1.8-abs(x-1500)/1900); cc=mix(0x4A4180,col,.18+.82*gi)
        if gi>.1: glow(c,x,y-70*s,190*s*(1+.08*sin(t*3+i)),col,.5*gi)
        for q,h,r in((-34,90,-20),(34,110,17),(0,170,0)): 
            c.save(); c.translate(x+q*s,y); c.rotate(r); c.scale(s,s); shp(c,poly([(-24,0),(-24,-h),(0,-h-34),(24,-h),(24,0)]),cc,5,0x150F2C); c.drawPath(poly([(-24,0),(-24,-h),(0,-h-34),(-4,0)]),F(0xFFFFFF,.22)); c.restore()
_im=_s.IM
@lc(None)
def IM2(k):
    if k=='canyon': return surf(CW,max(H,1080),canyon,True)
    if k=='canyonsun':
        def f(c): canyon(c); mulA(c,CW,max(H,1080),0xF2A8A8)
        return surf(CW,max(H,1080),f,True)
    if k=='cave': return surf(CW,max(H,1080),cave,True)
    if k=='geve2': return gardenimg(False,0xE0A0B8)
    if k=='gnight': return gardenimg(True,0x6A74B8)
    return _im(k)
_s.IM=IM2; IM=IM2
CAVEP=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffC9C2F2,skia.BlendMode.kModulate))
def echo(c,x,y,s,t,emo='happy',talk=0.,a=1.,face=1,look=(.3,0),arms='idle',hop=0):
    """Echo: a round little creature with trumpet ears"""
    y-=abs(sin(t*6))*hop; q=1+sin(t*3)*.03+talk*.05
    if a<1: c.saveLayerAlpha(None,int(255*clamp(a)))
    if talk>.12:
        for i in range(3): r=(150+((t*230+i*60)%180))*s; c.drawCircle(x,y-105*s,r,K(0x7FE0F2,7*s,round(max(0,.6*(1-(r/s-150)/180)),1)))
    c.save(); c.translate(x,y); c.drawOval(skia.Rect.MakeLTRB(-74*s,-9,74*s,11),F(0x1A1030,.2)); c.scale(s*face*q,s*(2-q)); ink=0x174A63; B=0x5CC9DE
    for sd in(-1,1):
        c.save(); c.translate(sd*62,-150); c.rotate(sd*(24+6*sin(t*4+sd)+talk*10))
        shp(c,path(('M',-15,10),('L',-46,-104),('Q',0,-134,46,-104),('L',15,10),close=True),B,6,ink); ell(c,0,-108,46,19,0xFFB5CF,6,ink); ell(c,0,-106,22,8,0xE07AA2,0); c.restore()
        ell(c,sd*36,-6,27,14,0x3FA5BC,6,ink)
    for sd in(-1,1):
        am={'idle':(sd*104,-52+sin(t*3)*6),'up':(sd*112,-168+sin(t*12+sd)*10),'shy':(sd*24,-62)}[arms]
        if arms!='shy': limbq(c,(sd*72,-88),(sd*104,-84),am,19,B,11)
    ell(c,0,-96,88,92,B,6,ink); ell(c,4,-74,56,56,0xBDF0F7,0)
    if arms=='shy':
        for sd in(-1,1): limbq(c,(sd*72,-88),(sd*70,-50),(sd*20,-62),19,B,11)
    eyes(c,6,-124,27,17,23,emo,t,5,look,ic=0x153A55,brow=ink,bw=7 if emo in('sad','angry','scared','shy') else 0)
    for sd in(-1,1): c.drawOval(skia.Rect.MakeLTRB(6+sd*56-13,-104,6+sd*56+13,-88),F(0xFF7FA0,.5))
    mouth(c,6,-84,21,talk,emo,teeth=False); c.restore()
    if a<1: c.restore()
def singing(S,who,*iv):
    S.sing=getattr(S,'sing',{}); S.sing[who]=[(S.T(a),S.T(b)) for a,b in iv]
_talk=Scene.talk
def talk(S,who,t):
    for a,b in getattr(S,'sing',{}).get(who,[]):
        if a<=t<b: return .35+.4*abs(sin(t*4.6))
    return _talk(S,who,t)
Scene.talk=talk
def puffat(c,S,t,x,y,s=.8,emo='happy',**k): puff(c,x,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('puff',t),**k)
def cbase(c,S,t,img='canyon',sk='day'):
    sky(c,sk); wld(c,.12); sun(c,1450,170); c.restore(); lay(c,'cw',.25,-60,dx=-t*12,a=.85); wld(c); c.drawImage(IM(img),0,0,LIN)
def s01(c,S,t):
    T=S.T; ti=T('title')
    if t<ti:
        cam(c,S.tr(t,[(0,(700,520,1.)),(0,(1500,560,1.12),T('peek')),('peek',(1580,680,1.7),1.4)]),ww=CW); cbase(c,S,t,'canyonsun','dawn'); duck(c,900+t*34,930,1.1,t,1,walk=t*8)
        q=t-T('peek'); u=back(clamp((q-.6)/.5))-ease((q-2.5)/.4)
        if u>0: c.save(); c.clipRect(skia.Rect.MakeLTRB(1300,0,1800,812)); echo(c,1560,990-190*u,1.,t,'surprised',look=(.6*sin(t*3),0)); c.restore(); shp(c,path(('M',1580-90,886),('C',1580-96,802,1580+77,770,1580+90,886),close=True),mix(0xC97B50,0x7A3420,.2),6)
        c.restore()
    else:
        q=t-ti; cam(c,(1400,540,1.),ww=CW); cbase(c,S,t,'canyonsun','sunset'); 
        echo(c,CAM[0]+430,985,1.45,t,'laugh' if q>4 else 'happy',.6*(q>1.2)*abs(sin(t*5)),arms='up',hop=20); A(c,S,t,'toby',CAM[0]-430,985,1.5,pose='shrug',emo='surprised' if q<4 else 'happy'); c.restore()
        title(c,q-.6,TITLE[0],250,200,0xFFD23F,.09,34); title(c,q-1.1,TITLE[1],410,100,0xFFFFFF,.05,28)
    iris(c,t,S.dur)
def stagebg(c,S,t,night=False):
    cx=1700; rr(c,cx-420,830,840,130,10,0xB07A4E,7); rr(c,cx-440,812,880,30,10,0xC9905C,6)
    for q in(-470,470): c.drawLine(cx+q,960,cx+q,330,K(OL,26)); c.drawLine(cx+q,960,cx+q,330,K(0xF2C230,15))
    c.drawRect(skia.Rect.MakeLTRB(cx-462,360,cx+462,812),F(0x5B1F3E)); 
    for sd in(-1,1):
        for i in range(4):
            x=cx+sd*(300+i*48); shp(c,path(('M',x-28,360),('Q',x-34+4*sin(t+i),600,x-26,812),('L',x+26,812),('Q',x+34+4*sin(t+i),600,x+28,360),close=True),0xD33B52 if i%2 else 0xB82A44,4)
    for i in range(9): x=cx-420+i*105; shp(c,path(('M',x-54,322),('L',x+54,322),('Q',x,452,x-54,322),close=True),0xE5484D,5)
    c.drawLine(cx-480,322,cx+480,322,K(OL,30)); c.drawLine(cx-480,322,cx+480,322,K(0xF2C230,18))
    for i in range(11): x=cx-440+i*88; on=(int(t*4)+i)%2; glow(c,x,322,50,0xFFF0A0,.7) if on else None; circ(c,x,322,13,0xFFF6C8 if on else 0xE0A93A,3)
def notesx(c,x,y,t,n=6): notes(c,x,y,t,n)
def tbase(c,S,t,night=False):
    if night: sky(c,'night'); lay(c,'hnight',.45,30); wld(c); c.drawImage(IM('tnight'),0,0,LIN)
    else: sky(c,'day'); wld(c,.12); sun(c,1380,150); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,30); wld(c); c.drawImage(IM('tday'),0,0,LIN)
def s02(c,S,t):
    T=S.T; sq,fa,gi=T('squeak'),T('faint'),T('giggle'); singing(S,'toby',('squeak','faint'))
    cam(c,S.tr(t,[(0,(1700,540,1.)),(0,(1700,580,1.15),4),('L1+2',(1700,540,1.5),1.5),('L2-.1',(2030,660,1.6),0),('L3-.1',(1300,660,1.7),0),('squeak',(1290,680,2.0),.5),('faint',(1580,700,1.3),0),('L5-.1',(1700,560,1.5),0),('giggle',(1700,600,1.02),0),('L6+3.5',(1300,680,1.7),2),('L8-.1',(1240,660,1.5),.6)]),ww=TW); tbase(c,S,t); fountain(c,1700,860); podium(c,1700,980)
    A(c,S,t,'mayor',1700,912,1.2,pose=[(0,'pointup'),('L1','open'),('L1+5','hips'),('squeak','face'),('L5','think'),('giggle','hips')],emo=[(0,'happy'),('squeak','surprised'),('L5','surprised'),('giggle','laugh'),('L6+3','sad')])
    gg=S.st(t,[(0,'happy'),('squeak+.4','surprised'),('giggle','laugh'),('L6+3','sad')])
    for n,x,f in(('ann',2030,-1),('lee',2200,-1),('bob',900,1)): A(c,S,t,n,x,985,1.12,face=f,emo=gg,pose='open' if S.speaking(n,t) else 'face' if sq+.4<t<fa+1 else 'idle',bob=10*abs(sin(t*9))*(gi<t<T('L6')))
    d=t-fa; k=ease((d-.3)/.35); c.save(); c.translate(1520,990); c.rotate(-86*k); duck(c,0,0,1.2,t,1,talk=.0); c.restore(); stars(c,1470,950,clamp((d-.6)/1.)) if .6<d<1.6 else None
    A(c,S,t,'mina',[(0,1130),('L8+2',400,3.5)],990,1.15,face=1,pose=[(0,'idle'),('L4','up'),('squeak','face'),('giggle','hips'),('L7','shy'),('L8','point')],emo=[(0,'happy'),('squeak+.3','surprised'),('giggle','angry'),('L6+2','sad'),('L8','happy')])
    A(c,S,t,'toby',[(0,1300),('L8+2.2',620,3.5)],985,1.15,face=[(0,1),('L8',-1)],pose=[(0,'idle'),('L3','shrug'),('squeak','open'),('faint','idle'),('giggle','face'),('L6','shy')],emo=[(0,'happy'),('L3','surprised'),('squeak','happy'),('faint','surprised'),('giggle','sad'),('L8+1','sad')],tears=T('L6')+2<t<T('L8'),lean=-6*sin(t*9)*(sq<t<fa))
    if sq<t<fa:
        for i in range(5): u=(t*1.1+i/5)%1; x=1350+u*330; y=640+sin(u*19)*46; c.drawPath(path(('M',x,y),('L',x+18,y-24),('L',x+30,y+12),('L',x+48,y-16)),K(0xE5484D,8,round(1-u,1)))
    c.restore(); iris(c,t,S.dur)
def s03(c,S,t):
    T=S.T; ar,po,ha=T('arrive'),T('pop'),T('happy')
    if t<ar:
        X=300+t*150; cam(c,S.tr(t,[(0,(X+200,560,1.05)),(0,(X+200,620,1.25),ar)]),ww=CW); cbase(c,S,t)
        for n,dx,y in(('mina',330,960),('toby',150,980)): char(c,n,X+dx,y,1.2,1,t,walk=(X+dx)/28,emo='happy' if n=='mina' else 'sad',look=(.4,-.1))
        puff(c,X+480,620+sin(t*3)*20,.8,t,'laugh',.2,arms='up'); notes(c,X+300,560,t); c.restore(); iris(c,t,S.dur); return
    cam(c,S.tr(t,[(0,(1700,600,1.1)),('L3-.1',(1620,640,1.6),.5),('L4-.1',(2150,470,1.3),.3),('L5-.1',(1620,640,1.7),.3),('L6-.1',(2150,470,1.3),.3),('L7-.1',(1620,640,1.8),.3),('L8-.1',(2150,500,1.5),.3),('L9-.1',(1620,640,1.8),0),('pop',(2050,620,1.4),.5),('L12',(1960,660,1.7),.8),('L13',(1760,650,1.6),.8),('L14-.8',(2010,680,2.1),.6),('happy',(1850,620,1.25),.5)]),ww=CW); cbase(c,S,t)
    q=t-po; u=clamp(q/.6); ex=lerp(2350,2050,ease((q-.5)/.8)); ey=lerp(1010,975,u)-sin(u*pi)*260 if q>0 else 0
    for i,m in((4,'L4'),(6,'L6'),(8,'L8')):
        d=t-T(m)
        if 0<d<2.2: ring(c,2350,640,d,0xFFFFFF,3,420,11)
    if q>0: echo(c,ex,ey,1.05,t,S.st(t,[(0,'surprised'),('L10','shy'),('L12','sad'),('L13+.6','surprised'),('L14','happy'),('happy','laugh'),('L15','happy')]),S.talk('echo',t),face=-1,arms='shy' if t<T('L12') else 'up' if ha<t<T('L15') else 'idle',hop=46*(ha<t<T('L15')),look=(.5,-.1))
    if q<.25: shp(c,path(('M',2350-81,880),('C',2350-87,802,2350+70,773,2350+81,880),close=True),0xC97B50,6)
    A(c,S,t,'mina',1480,960,1.15,face=1,pose=[(0,'idle'),('L9','think'),('pop','up'),('L11','point'),('L12','shy')],emo=[(0,'happy'),('L8+.3','surprised'),('L11','happy'),('L12+3','sad'),('L14','happy'),('happy','laugh')])
    A(c,S,t,'toby',1690,975,1.15,face=1,pose=[(0,'shy'),('L3-.2','up'),('E3','idle'),('L5','point'),('E5','think'),('L7','up'),('E7','idle'),('L9','shrug'),('pop','up'),('L11','idle'),('L13','open'),('E13','idle'),('happy','dance'),('L15','hold')],emo=[(0,'sad'),('L3','happy'),('L8+.3','surprised'),('L11','happy'),('L12+3','sad'),('L13','happy'),('happy','laugh')],hold=(lambda c,h:(shp(c,poly([(h[0]-6,h[1]-4),(h[0]+54,h[1]-14),(h[0]+40,h[1]-46)]),0xF7E3B4,4),c.drawLine(h[0]+2,h[1]-8,h[0]+48,h[1]-20,K(0xF2B70F,7)))) if t>T('L15')-.1 else None)
    puffat(c,S,t,1870 if t<po else 1830,560,.72,[(0,'happy'),('L8+.3','surprised'),('L12+3','sad'),('L14','laugh'),('L17','happy')],face=-1 if t<T('L3') else 1,arms='up' if t>T('L17') else 'idle')
    if ha<t<T('L15'): hearts(c,2050,760,t-ha,10)
    c.restore(); iris(c,t,S.dur)
def s04(c,S,t):
    T=S.T; sn,wk=T('snore'),T('wake')
    if t<sn:
        cam(c,S.tr(t,[(0,(1000,560,1.)),(0,(1000,600,1.25),5),('L1-.1',(820,620,1.5),.4),('L2-.1',(1200,640,1.5),.25),('L3-.1',(820,620,1.55),.25),('L4-.1',(1200,640,1.55),.25),('L5-.1',(820,620,1.65),.25),('L6-.1',(1200,640,1.65),.25),('L7-.3',(900,600,1.25),.6)]),ww=GW); sky(c,'sunset'); lay(c,'cw',.25,-40,dx=-t*12,a=.8); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('geve'),0,0,LIN); sunflower(c,980,926,1.,t)
        c.saveLayer(None,DUSK); line(c,S,t,'back'); line(c,S,t,'front'); A(c,S,t,'gus',[(0,770),('E7',330,1.6)],940,1.15,face=1,pose=[(0,'hold'),('L1','wave'),('E1','idle'),('L3','think'),('L5','hips'),('L7','shrug')],emo=[(0,'happy'),('L2','surprised'),('L5','angry'),('L7','sleepy')])
        echo(c,1200,955,1.05,t,'happy' if t>T('L1') else 'laugh',S.talk('echo',t),face=-1,arms='up' if S.speaking('echo',t) else 'idle',hop=12); A(c,S,t,'mina',1420,950,face=-1,emo=[(0,'happy'),('L4','laugh')],pose=[(0,'idle'),('L4','face')]); A(c,S,t,'toby',1580,965,face=-1,emo=[(0,'happy'),('L4','laugh')],pose='idle'); c.restore(); c.restore()
    else:
        d=t-sn; on=t>wk; cam(c,S.tr(t,[(sn,(700,480,1.1)),(sn,(560,560,1.45),6),('L8-.2',(1150,640,1.6),.8),('L9-.1',(1230,680,1.9),.4),('wake',(900,560,1.),.25)]),14*max(0,1-abs(t-wk-.2)*2),t,ww=GW); sky(c,'night'); wld(c,.1); glow(c,1500,190,260,0xFFF3C4,.45); c.drawCircle(1500,190,72,F(0xFFF3C4)); c.restore(); lay(c,'cn',.2,-200,dx=-t*8,a=.7); lay(c,'hnight',.45,20); wld(c); c.drawImage(IM('gnight'),0,0,LIN); wx=sin(d*2.6)
        for x in(120,456): 
            if on or (x==456 and False): rr(c,x,540,110,110,10,0xFFE08A,6); glow(c,x+55,595,170,0xFFD978,.6)
        for i in range(3):
            k=(d*.38+i/3)%1; text(c,'Z',250+k*110+sin(k*9)*20,520-k*210,int(40+k*70),0xFFFFFF,10,0x3A4A8A) if t<T('L8') else None
            k2=(k+.5)%1; text(c,'z',1180+k2*110,720-k2*230,int(34+k2*60),0x9BEAF7,9,0x174A63) if d>2.2 and t<T('L8') else None
        c.saveLayer(None,NIGHT); echo(c,1130,955,1.0,t,'closed' if t<T('L8') else 'surprised' if t<T('L9') else 'happy',S.talk('echo',t) if t>T('L8') else .25+.25*abs(sin(d*2.6))*(d>2.2),arms='idle' if t<T('L9') else 'up'); A(c,S,t,'mina',1390,950,face=-1,pose=[(0,'tum'),('L8','shy'),('L9','face')],emo=[(0,'closed'),('L8','sleepy'),('L9','surprised')]); A(c,S,t,'toby',1560,965,face=-1,pose=[(0,'tum'),('L9','face')],emo=[(0,'closed'),('L9','scared')]); c.restore()
        if on:
            for i in range(4): c.drawArc(skia.Rect.MakeLTRB(1130-(200+i*70),840-(200+i*70),1130+(200+i*70),840+(200+i*70)),200,140,False,K(0x7FE0F2,12,round(max(0,.8-(t-wk)*.4),1)))
        c.restore()
    iris(c,t,S.dur)
def cakes(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-70,-60,140,60,12,0xF7D9A8,5); rr(c,-52,-108,104,50,12,0xF7D9A8,5); c.drawPath(path(('M',-70,-52),('Q',-50,-24,-30,-52),('Q',-8,-20,14,-52),('Q',40,-24,70,-52),('L',70,-62),('L',-70,-62),close=True),F(0xF2668B)); circ(c,0,-120,13,0xE5484D,4); c.restore()
def s05(c,S,t):
    T=S.T; da,ca,mo,sa,fa=map(T,('dance','cake','moo','sad','fade'))
    v=S.tr(t,[(0,(1700,540,1.)),(0,(1500,580,1.15),3),('L1-.1',(1860,600,1.5),0),('L2-.1',(1200,680,1.6),0),('dance',(1700,600,1.),0),('L3-.1',(1860,600,1.6),0),('L4-.1',(1200,680,1.6),0),('cake',(1650,620,1.),0),('moo',(840,760,1.6),0),('moo+2.6',(800,640,1.3),0),('moo+4.6',(1700,340,1.7),0),('L6-.2',(1400,620,1.25),0),('L8-.1',(1800,600,1.5),0),('L9-.1',(1480,660,1.8),0),('sad',(1240,700,2.0),.8),('fade+1',(1500,600,1.1),2.5)]) 
    cam(c,v,ww=TW); tbase(c,S,t); fountain(c,1700,880,water=1.,t=t)
    if mo<=t<T('L6'):
        d=t-mo
        if d>=4.6: 
            c.save(); c.translate(1700,275); c.rotate(sin(t*9)*5); circ(c,0,0,46,0xFFFFFF,6); eyes(c,0,-8,15,8,11,'laugh',t,1,(0,0),bw=0); mouth(c,0,12,13,.4+.4*abs(sin(t*7)),'laugh'); c.restore(); [text(c,'HA',1700+sd*(120+30*sin(t*3)),250-20*i,46,0xFFE066,12,0x3A2A6F) for i,sd in enumerate((-1,1))]
        if 2.6<=d<4.6: bus(c,800,930,t,True,1); mouth(c,800,896,40,.4+.4*abs(sin(t*8)),'happy'); eyes(c,800,850,40,16,20,'happy',t,2,(0,0),bw=0)
    for i in range(3): duck(c,(700+i*140) if mo<=t<mo+2.6 else 1160+i*100,985,1.25,t+i,1 if i%2 else -1,talk=abs(sin(t*6+i))*(mo<t<mo+3))
    if mo<t<mo+2.6: [text(c,'MOO!',700+i*140,800-26*abs(sin(t*4+i)),52,0xFFFFFF,14,0x3A2A6F) for i in range(3)]
    dn=da<t<T('L3'); ck=ca<t<mo
    for i,(n,x,f) in enumerate((('bob',1330,1),('rosa',1480,1),('ann',2080,-1),('lee',2250,-1))):
        X=x+(sin(t*2.2+i)*170 if ck else 0); char(c,n,X,985+(i%2)*20,1.12,(1 if cos(t*2.2+i)>0 else -1) if ck else f,t,walk=X/40 if ck else None,run=1 if ck else 0,pose='dance' if dn else 'up' if ck else S.st(t,[(0,'idle'),('L6','idle'),('sad','shy')]),emo='laugh' if dn or ck else 'happy' if t<sa else 'sad',talk=S.talk(n,t),bob=26*abs(sin(t*7+i)) if dn else 0)
    if dn: notes(c,1700,700,t,10)
    if ck: [cakes(c,1300+i*230,900-abs(sin(t*3+i))*150,.8) for i in range(4)]
    A(c,S,t,'mayor',1880,975,1.18,face=-1 if t>T('L2') else 1,pose=[(0,'hips'),('L1','pointup'),('E1','hips'),('L3','up'),('E3','face'),('L6','hips'),('L8','point'),('E8','hips')],emo=[(0,'angry'),('L1','happy'),('L2','surprised'),('L3','angry'),('sad+1','sad')])
    al=1. if t<fa else 1-ease((t-fa)/2.4)
    if al>0: echo(c,1210,985,1.05*(1-.35*ease((t-sa)/4)),t,S.st(t,[(0,'happy'),('L2','laugh'),('L4','laugh'),('L6','happy'),('L9','surprised'),('sad-.6','sad')]),S.talk('echo',t),a=al,face=1,arms='shy' if t>sa-.6 else 'up' if t<T('L9') else 'idle',hop=26*(t<T('L6')))
    if t>T('L6')-.6: A(c,S,t,'toby',[('L6-.6',900),('L6-.6',1440,.6)],985,1.15,face=[(0,-1),('L8',1),('L9+1',-1)],pose=[(0,'up'),('L8','shy'),('L9','hips'),('L9+1.2','point'),('sad','shy'),('fade','reach')],emo=[(0,'scared'),('L9','angry'),('sad+.8','sad')],tears=t>fa+.5)
    c.restore(); dark(c,.22*ease((t-sa)/3),0x20204A); iris(c,t,S.dur)
def s06(c,S,t):
    T=S.T; go=T('go'); cam(c,S.tr(t,[(0,(1100,480,1.)),(0,(1080,600,1.2),5),('L1-.1',(1330,600,1.5),1),('L2-.1',(1020,660,1.75),1),('L3-.1',(1210,660,1.6),1),('L4-.1',(1010,680,2.1),1),('L5-.1',(820,620,1.45),1),('go',(1200,560,1.),1.5)]),ww=GW); sky(c,'sunset'); lay(c,'cw',.25,-40,dx=-t*8,a=.7); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('geve'),0,0,LIN); c.saveLayer(None,DUSK); line(c,S,t,'back'); line(c,S,t,'front')
    lan=lambda c,h:(c.drawLine(h[0],h[1],h[0],h[1]+18,K(OL,5)),glow(c,h[0],h[1]+48,130,0xFFD978,.7),rr(c,h[0]-20,h[1]+18,40,56,9,0xFFE9A0,5),rr(c,h[0]-24,h[1]+12,48,12,4,0xC9973A,4),rr(c,h[0]-24,h[1]+70,48,12,4,0xC9973A,4))
    A(c,S,t,'gus',[(0,420),('L4+1',760,2)],940,1.15,face=1,pose=[(0,'hold'),('go','hips')],emo=[(0,'happy'),('L4','sad'),('L5+2','happy')],hold=lan if t<go else None)
    A(c,S,t,'mina',[(0,1230),('go+.9',2300,3.2)],950,face=[(0,-1),('go',1)],pose=[(0,'shy'),('L3','open'),('E3','shy'),('go','up')],emo=[(0,'sad'),('go','happy')])
    A(c,S,t,'toby',[(0,1040),('go+.6',2150,3.2)],960,face=[(0,1),('L5',-1),('go+.4',1)],pose=[(0,'shy'),('L2','open'),('E2','face'),('L3','shy'),('L5','idle'),('go','hold')],emo=[(0,'sad'),('L5+3','happy'),('go','happy')],tears=T('L4')-.5<t<T('L5'),hold=lan if t>=go else None)
    puffat(c,S,t,S.tr(t,[(0,1420),('go+.9',2500,3)]),620,.8,[(0,'sad'),('go','happy')],face=-1 if t<go else 1); c.restore(); c.restore(); iris(c,t,S.dur)
def s07(c,S,t):
    T=S.T; si,jo,li=T('sing'),T('join'),T('light'); singing(S,'toby',('sing+.4','L6-.6')); singing(S,'echo',('join+1','L6-.6'))
    g=.12*clamp(t/2)+.45*ease((t-si)/(jo-si))+.25*ease((t-jo)/6)+.5*ease((t-li)/1.2); ap=ease((t-jo-1)/5)
    cam(c,S.tr(t,[(0,(700,520,1.)),(0,(1150,620,1.3),T('in')),('L2-.1',(1230,660,1.6),.6),('L3',(1400,560,1.05),1.2),('L4-.1',(1330,640,1.6),.8),('L5-.1',(1230,680,1.8),.6),('sing',(1240,680,2.),.8),('sing+4',(1500,560,1.),7),('join',(1620,640,1.35),3),('join+7',(1500,620,1.15),4),('L6-.1',(1740,700,1.9),.6),('L7-.1',(1260,680,1.8),.4),('L8-.1',(1700,680,1.7),.5),('light',(1500,560,1.),1.)]),ww=CW)
    c.drawRect(skia.Rect.MakeWH(W,H),F(0x1D1838)); wld(c); c.drawImage(IM('cave'),0,0,LIN); crystals(c,g,t)
    if t<li: 
        for i in range(12): k=(t*.05+h01(i,61))%1; x=600+h01(i,62)*1800+sin(t+i)*50; y=760-k*560; text(c,'...',x,y,40,0x9BB5E8,0) if i%3 else c.drawCircle(x,y,5,F(0x9BEAF7,.6))
    tx=S.tr(t,[(0,420),(.4,1230,T('in')-.6)]); gl=1+.05*sin(t*9); glow(c,tx+90,840,330*gl,0xFFD978,.42); c.saveLayer(None,CAVEP)
    lan=lambda c,h:(c.drawLine(h[0],h[1],h[0],h[1]+18,K(OL,5)),glow(c,h[0],h[1]+48,130,0xFFD978,.7),rr(c,h[0]-20,h[1]+18,40,56,9,0xFFE9A0,5),rr(c,h[0]-24,h[1]+12,48,12,4,0xC9973A,4),rr(c,h[0]-24,h[1]+70,48,12,4,0xC9973A,4))
    puffat(c,S,t,tx-330 if t<li else 1000,640,.75,[(0,'scared'),('L4','sad'),('sing+2','surprised'),('join+2','happy'),('light','laugh')],glowa=.2,arms='up' if t>li else 'idle')
    A(c,S,t,'mina',[(0,240),(.4,1050,T('in')-.6)],950,face=1,pose=[(0,'shy'),('L2','open'),('E2','shy'),('join+2','tum'),('light','up')],emo=[(0,'scared'),('L2','happy'),('L4','sad'),('sing+1','happy'),('light','laugh')])
    A(c,S,t,'toby',[(0,420),(.4,1230,T('in')-.6)],965,face=1,pose=[(0,'hold'),('L1','hold'),('sing','open'),('L7','reach'),('E7','hug'),('light','dance')],emo=[(0,'scared'),('L3','sad'),('L5','sad'),('sing','closed'),('join+1.5','surprised'),('join+3','happy'),('light','laugh')],hold=lan if t<si else None,look=(.5,-.1))
    if t>=si: c.save(); c.translate(1330,0); lan(c,(0,868)); c.restore()
    if ap>0: echo(c,lerp(1980,1620,ease((t-jo-5)/3)),965,1.05,t,S.st(t,[(0,'sad'),('join+4','shy'),('join+6','closed'),('L6','happy'),('L8','happy'),('light','laugh')]),S.talk('echo',t),a=.15+.85*ap if ap<1 else 1.,face=-1,arms='shy' if t<jo+6 else 'up' if t>li else 'idle',hop=40*(t>li),look=(.4,-.1))
    c.restore()
    if si+.5<t<T('L6')-.6: notes(c,1330,640,t*.7,5)
    if jo+2<t<T('L6')-.6: notes(c,1640,640,t*.7+.4,5)
    if t>li: hearts(c,1450,700,t-li,12)
    c.restore(); iris(c,t,S.dur)
def s08(c,S,t):
    T=S.T; ms,stg,s1,s2,al,en,ch_=map(T,('msing','stage','song1','song2','all','end','cheer')); singing(S,'mayor',('msing','L2-.8'),('all+2','end')); singing(S,'toby',('song1+.6','end')); singing(S,'echo',('song2','end')); [singing(S,n,('all+1','end')) for n in('ann','bob','rosa','lee','mina','puff')]
    A4=(en-al)/4
    v=S.tr(t,[(0,(1700,540,.95)),(0,(1700,590,1.05),4),('msing',(1700,620,1.5),.6),('L2-.1',(2240,700,1.5),0),('L3-.1',(1700,600,1.3),0),('stage',(1700,600,1.05),.5),('L4-.1',(1700,650,1.7),.6),('L5-.2',(1620,650,1.6),.6),('song1',(1690,600,1.2),1),('song1+3',(1700,640,1.75),4),('song2',(1660,640,1.4),1.5),('song2+6',(1700,560,1.),5)])
    if al<=t<en: k=int((t-al)/A4); u=(t-al)-k*A4; v=[(1700,590,1.+.012*u),(1290,700,1.5),(2160,700,1.5),(1700,560,.98)][k]
    if t>=en: v=S.tr(t,[(en,(1700,590,1.1)),('L7-.1',(1700,610,1.4),.5),('L8-.1',(1640,650,1.7),0),('L9-.1',(1720,620,1.4),0),('cheer',(1700,560,.98),.6)])
    cam(c,v,8*(ms<t<T('L2')-.8),t,ww=TW); tbase(c,S,t,True); stagebg(c,S,t)
    for sd in(-1,1): 
        a=sin(t*.9+sd)*16; c.save(); c.translate(1700+sd*430,330); c.rotate(sd*24+a*.5); c.drawPath(poly([(-14,0),(14,0),(130,560),(-130,560)]),F(0xFFF3C4,.13)); c.restore()
    P=al<=t<en or t>ch_; c.saveLayer(None,NIGHT)
    mx=S.tr(t,[(0,1700),('L3',1980,1.),('all+2',1920,1.)]); A(c,S,t,'mayor',mx,816,1.12,face=-1 if t>T('L3')+1 else 1,pose='dance' if P else S.st(t,[(0,'open'),('msing','up'),('L2-.8','hips'),('L3','open'),('stage','hips'),('song1+2','think'),('song2+4','shy'),('end','face'),('L7','open'),('L9','open')]),emo='laugh' if P else S.st(t,[(0,'happy'),('msing','closed'),('L2-.8','happy'),('song1','surprised'),('song2+4','sad'),('end','sad'),('L7','happy')]),tears=s2+5<t<al or en<t<T('L7')+1,bob=24*abs(sin(t*7))*P)
    if ms<t<T('L2')-.8:
        for i in range(7): u=(t*1.3+i/7)%1; a=i*.9; c.drawCircle(1700+cos(a)*u*620,640-abs(sin(a))*u*360,16*(1-u)+4,F(ROOF[i%6]))
    if t>stg: A(c,S,t,'toby',[('stage',1250),('stage',1650,2.)],[('stage',960),('stage+.6',816,.9)],1.12,face=1,pose='dance' if P else S.st(t,[(0,'idle'),('L4','shy'),('L5','idle'),('song1','shy'),('song1+4','open'),('song2','open'),('end','wave'),('L8','point')]),emo='laugh' if P else S.st(t,[(0,'scared'),('L5+2','surprised'),('song1','shy'),('song1+4','happy'),('song2+3','closed'),('end','happy')]),bob=24*abs(sin(t*7+1))*P+3*abs(sin(t*28))*(T('L4')<t<T('L5')))
    ex=S.tr(t,[('L5-.8',1250),('L5-.7',1480,.6)]) if t>T('L5')-.8 else 0
    if ex: echo(c,ex,816-(130*sin(clamp((t-T('L5')+.7)/.6)*pi)),.95,t,'laugh' if P else S.st(t,[(0,'happy'),('song2','closed'),('song2+6','happy')]),S.talk('echo',t),arms='up' if P or t>s2+5 else 'idle',hop=30*P,face=1)
    jaw=S.st(t,[(0,'happy'),('msing','surprised'),('L2','surprised'),('L3','happy'),('song1','surprised'),('song1+6','happy'),('song2+4','laugh')])
    for i,(n,x,f) in enumerate((('bob',1040,1),('rosa',1190,1),('ann',2230,-1),('lee',2390,-1))): A(c,S,t,n,x,1000+(i%2)*22,1.15,face=f,emo='laugh' if P else jaw,pose='dance' if P else 'face' if ms+.4<t<T('L2') else 'open' if S.speaking(n,t) else 'idle',bob=28*abs(sin(t*7+i))*P,look=(.4,-.3))
    A(c,S,t,'mina',[(0,700),(.5,1340,2.6)],1010,face=1,emo='laugh' if P else S.st(t,[(0,'happy'),('msing','surprised'),('L3','happy'),('song1','surprised'),('song1+6','laugh')]),pose='dance' if P else S.st(t,[(0,'idle'),('msing+.4','face'),('L2','idle'),('stage','up'),('song1','tum'),('song2+4','up'),('end','up')]),bob=28*abs(sin(t*7+2))*P)
    puffat(c,S,t,1400,600 if t<stg else 560,.7,'laugh' if P else jaw,arms='up' if t>stg else 'idle',glowa=.2)
    for i in range(3): duck(c,1560+i*120,1050,1.1,t+i,1 if i%2 else -1,talk=abs(sin(t*8+i))*P)
    if t>T('L9')+.5: c.save(); c.translate(1700,560+min(0,-0)); z=back(clamp((t-T('L9')-.5)/.5)); c.scale(z,z); glow(c,0,0,180,0xFFF0A0,.6); shp(c,path(('M',-52,-70),('L',52,-70),('C',52,10,20,24,12,30),('L',12,56),('L',40,74),('L',-40,74),('L',-12,56),('L',-12,30),('C',-20,24,-52,10,-52,-70),close=True),0xF2C230,6); [c.drawArc(skia.Rect.MakeLTRB(sd*54-30,-58,sd*54+30,2),90 if sd<0 else -90,180,False,K(0xF2C230,11)) for sd in(-1,1)]; c.restore()
    c.restore()
    if s1+.6<t<en: notes(c,1650,520,t,4 if t<s2 else 9)
    if al<t<en: notes(c,1150,760,t+.3,7); notes(c,2300,760,t+.6,7)
    c.restore()
    if t>al+A4*2 and t<en or t>ch_:
        for i in range(60): k=(t*.2+h01(i,1))%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
    iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; hi,cl=T('hill'),T('close')
    if t<hi:
        cam(c,S.tr(t,[(0,(1100,540,1.)),(0,(1130,640,1.35),4),('L1-.2',(1360,690,1.8),.5)]),ww=GW); sky(c,'day'); wld(c,.12); sun(c); c.restore(); lay(c,'cw',.25,-40,dx=-t*12); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('glush'),0,0,LIN); line(c,S,t,'back'); line(c,S,t,'front'); sunflower(c,980,926,1.3,t)
        A(c,S,t,'gus',820,935,pose='hold',emo='happy'); A(c,S,t,'toby',980,950,pose='idle',emo='laugh',face=1); echo(c,1400,960,1.05,t,'happy' if t<T('L1') else 'laugh',max(S.talk('echo',t),0),face=-1,arms='up' if t>T('L1') else 'idle'); A(c,S,t,'mina',1600,945,face=-1,emo='laugh'); puffat(c,S,t,1200,600,.7,'laugh')
        shp(c,poly([(1010,850),(1330,850),(1360,905),(980,905)]),0xF2F2F7,5); [c.drawLine(1010+i*64,850,1000+i*70,905,K(0xE5484D,16)) for i in range(1,5)]; c.drawLine(1010,905,1010,990,K(OL,16)); c.drawLine(1330,905,1330,990,K(OL,16)); [shp(c,poly([(1060+i*90,866),(1112+i*90,866),(1086+i*90,826)]),0xF7E3B4,4) for i in range(3)]; rr(c,1290,815,34,48,8,0x9BCB6B,4); c.restore()
    else:
        z=ease((t-cl)/6); cam(c,S.tr(t,[(hi,(1500,520,1.)),(hi,(1500,600,1.25),4),('L3-.1',(1420,640,1.6),.6),('L4-.1',(1950,560,1.4),.6),('L5-.1',(1420,640,1.6),.6),('L6-.1',(1950,560,1.4),.6),('close',(1600,430,1.),6)]),ww=CW); cbase(c,S,t,'canyonsun','sunset')
        if t>cl: c.restore(); wld(c,.35); rainbow(c,1100,900,720,z*.6); c.restore(); wld(c); c.drawImage(IM('canyonsun'),0,0,LIN)
        c.saveLayer(None,DUSK)
        for m in('L4','L6'): 
            d=t-T(m)
            if 0<d<2.4: ring(c,2100,760,d,0xFFFFFF,4,460,11)
        A(c,S,t,'toby',1420,965,face=1,pose=[(0,'idle'),('L3','up'),('E3','shy'),('close','wave')],emo='happy'); A(c,S,t,'mina',1240,955,face=1,pose=[(0,'idle'),('L5','up'),('E5','shy'),('close','wave')],emo='happy'); puffat(c,S,t,1600,560,.8,'happy',arms='up' if t>cl else 'idle')
        echo(c,2100,965,1.05,t,'happy' if t<cl else 'laugh',S.talk('echo',t),face=-1,arms='up' if t>T('L4') else 'idle',hop=20*(t>cl)); hearts(c,1750,760,t-T('L6'),12) if t>T('L6') else None; c.restore(); c.restore()
    iris(c,t,S.dur)
def s10(c,S,t):
    T=S.T; cr=T('cred'); cam(c,(1450,540,1.),ww=CW); cbase(c,S,t); L=[('bob',-790),('ann',-630),('gus',-440),('mina',-250),('toby',-80),('mayor',310),('rosa',520),('lee',680)]
    if VERT: L=[('mina',-300),('toby',-120)]
    for i,(n,x) in enumerate(L): k=back(clamp((t-.3-i*.1)/.5)); char(c,n,CAM[0]+x,985+(1-k)*500,1.15,1 if x<100 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0)
    echo(c,CAM[0]+110,985,1.1,t,'laugh',.4*abs(sin(t*5)),arms='up',hop=30); c.restore(); puff(c,W-190,300+sin(t*2)*30,.8,t,'laugh',.4,face=-1,arms='up')
    if t<cr: title(c,t-.4,ENDT[0],330,210,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],240,92,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,340,52,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,335,52,0xFFFFFF,1,14)
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
