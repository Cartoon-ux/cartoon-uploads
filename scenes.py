from bg import *
from functools import lru_cache as lc
@lc(None)
def IM(k):
    if k=='day': return skyimg((0x6FC4EE,0xC4E9F5,0xFFF1D0))
    if k=='dawn': return skyimg((0x6A79C9,0xF2A6A0,0xFFE0A3))
    if k=='sunset': return skyimg((0x5A4A9A,0xE8768A,0xFFC97A))
    if k=='grey': return skyimg((0x9FB2C4,0xC9D3D9,0xE8E2D2))
    if k=='rainy': return skyimg((0x5E7FA6,0x8FB2CC,0xC2DCE6))
    if k=='night': return skyimg((0x10173F,0x2A3A7C,0x5C62A8),170)
    if k=='storm': return skyimg((0x14122E,0x2A2550,0x4A3F70),30,4)
    if k=='gold': return skyimg((0x5B4F9E,0xD98BB0,0xFFE3A8))
    if k=='hdry': return hills(2400,(0xD9C08A,0xCBAE72),1)
    if k=='hwet': return hills(2400,(0x8CCB8A,0x6DB573),1)
    if k=='hnight': return hills(2400,(0x2E3A70,0x27305F),1)
    if k=='tday': return townimg()
    if k=='twet': return townimg(wet=True)
    if k=='tdusk': return townimg(tint=0xE8B8C8)
    if k=='tnight': return townimg(lit=True,tint=0x5A66B4)
    if k=='gdry': return gardenimg()
    if k=='glush': return gardenimg(True)
    if k=='geve': return gardenimg(True,0xF2B8C0)
    if k=='gsun': return gardenimg(False,0xF0A8A0)
    if k=='hall': return surf(2200,H,hall)
    if k=='cw': return cloudrow(2400,700,0xFFFFFF,1,3,9,120,420,.7,1.5)
    if k=='cn': return cloudrow(2400,900,0x5968AE,1,5,10,200,800,.8,1.7)
    if k=='cnd': return cloudrow(2400,900,0x39457F,1,8,9,300,860,1.2,2.4)
    if k=='cs': return cloudrow(2400,1080,0x2B2550,1,11,18,150,1040,1.5,3.2)
    if k=='cs2': return cloudrow(2400,1080,0x3D3568,1,12,14,100,1000,1.2,2.4)
    if k=='cg': return cloudrow(2400,1080,0xFFE9D0,1,13,14,760,1060,1.3,2.8)
    if k=='cg2': return cloudrow(2400,1080,0xF2B5C4,1,14,12,560,1000,1.,2.2)
    if k=='crain': return cloudrow(2400,700,0x7C93AE,1,15,17,60,280,1.5,2.8)
CAM=[960,540,1.,0,0]
def cam(c,v,shake=0,t=0,ww=0):
    x,y,z=v
    if VERT: z*=.86; y=min(y,690)-40; ww=ww and max(ww,2)
    if ww and VERT:
        if ww>2: x=max(W/2/z,min(ww-W/2/z,x))
    elif ww:
        m=shake/z+3; y=min(y,1080-540/z-m*(shake>0))
        if ww>1: x=max(960/z+m,min(ww-960/z-m,x))
    CAM[:]=[x,y,z,shake*sin(t*61),shake*cos(t*53)]
def wld(c,p=1.):
    cx,cy,z,sx,sy=CAM; c.save(); c.translate(W/2+sx*p,H/2+sy*p); zz=1+(z-1)*p; c.scale(zz,zz); c.translate(-960-(cx-960)*p,-540-(cy-540)*p)
def lay(c,k,p,y=0,w=2400,dx=0,a=1.):
    wld(c,p); im=IM(k); off=dx%w; cx=960+(CAM[0]-960)*p; half=W/2/(1+(CAM[2]-1)*p)+80
    q0=math.floor((cx-half-off)/w)
    pt=skia.Paint(Alphaf=a)
    x=off+q0*w
    while x<cx+half: c.drawImage(im,x,y,LIN,pt); x+=w
    c.restore()
def sky(c,k,a=1.): c.drawImage(IM(k),0,0,LIN,skia.Paint(Alphaf=a))
def sun(c,x=1500,y=170,col=0xFFF0B0):
    glow(c,x,y,330,col,.7); c.drawCircle(x,y,70,F(0xFFE27A))
NIGHT=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffBCC2EC,skia.BlendMode.kModulate))
DUSK=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffFFE6E2,skia.BlendMode.kModulate))
HALLP=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffD8D8F6,skia.BlendMode.kModulate))
GREY=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffD5DDEC,skia.BlendMode.kModulate))
def A(c,S,t,n,x,y=930,s=1.15,pose=None,emo=None,face=None,look=None,**kw):
    X=S.tr(t,x) if isinstance(x,list) else x; X2=S.tr(t+.02,x) if isinstance(x,list) else x
    Y=S.tr(t,y) if isinstance(y,list) else y
    v=(X2-X)/.02; walk=None; run=0
    f=S.st(t,face) if isinstance(face,list) else (face if face else 1)
    if abs(v)>25: walk=abs(X)/(24*s) if abs(v)<430 else abs(X)/(42*s); f=1 if v>0 else -1; run=1 if abs(v)>430 else 0
    if 'walk' in kw: walk=kw.pop('walk')
    if 'run' in kw: run=kw.pop('run')
    po=S.st(t,pose) if isinstance(pose,list) else (pose or 'idle'); em=S.st(t,emo) if isinstance(emo,list) else (emo or 'happy')
    lk=S.st(t,look) if isinstance(look,list) else (look or (.35,0))
    char(c,n,X,Y,s,f,t,walk=walk,pose=po,emo=em,talk=S.talk(n,t),speak=S.speaking(n,t),look=lk,run=run,**kw); return X,Y
def iris(c,t,dur,x=960,y=540,xi=960,yi=540,i=True,o=True):
    r=None
    if i and t<.8: r=1250*ease(t/.8); X,Y=xi,yi
    elif o and t>dur-.8: r=1250*ease((dur-t)/.8); X,Y=x,y
    if r is not None:
        p=skia.Path(); p.addRect(skia.Rect.MakeWH(W,H)); p.addCircle(X,Y,max(.1,r)); p.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(p,F(0x17122B))
def flash(c,k,col=0xF2ECFF):
    if k>0: c.drawRect(skia.Rect.MakeWH(W,H),F(col,round(clamp(k),2)))
def dark(c,a,col=0x0B0820): c.drawRect(skia.Rect.MakeWH(W,H),F(col,round(clamp(a),2)))
def fl(dt,d=.5): return 0 if dt<0 or dt>d*2.4 else max(0,1-dt/d)*(.9 if dt<.1 or dt>.17 else .25)
def stars(c,x,y,k,n=8,r=130):
    for i in range(n):
        a=i/n*2*pi+.3; q=ease(k)*r; c.save(); c.translate(x+cos(a)*q,y+sin(a)*q*.7); c.rotate(k*200+i*40); z=16*(1-k)
        c.drawPath(poly([(cos(j*pi/5)*z*(1 if j%2==0 else .45),sin(j*pi/5)*z*(1 if j%2==0 else .45)) for j in range(10)]),F(0xFFD84A)); c.restore()
def heart(c,x,y,s,a=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(path(('M',0,14),('C',-30,-8,-14,-30,0,-12),('C',14,-30,30,-8,0,14),close=True),F(0xFF6B8A,round(a,2))); c.restore()
def hearts(c,x,y,dt,n=8):
    for i in range(n):
        k=(dt*.45-i*.09)
        if 0<k<1: heart(c,x+(h01(i,4)-.5)*300+sin(k*8+i)*14,y-k*260,1.1+h01(i),1-k)
def notes(c,x,y,t,n=6):
    for i in range(n):
        k=(t*.4+i/n)%1; X=x+(h01(i,8)-.5)*700+sin(k*7+i)*20; Y=y-k*300; cc=ROOF[i%6]; a=round(min(1,(1-k)*2),1)
        c.drawOval(skia.Rect.MakeLTRB(X-12,Y-8,X+10,Y+8),F(cc,a)); c.drawLine(X+8,Y-2,X+8,Y-44,K(cc,5,a)); c.drawLine(X+8,Y-44,X+24,Y-34,K(cc,6,a))
def drop(c,x,y,s=1.): shp(c,path(('M',x,y-22*s),('C',x+20*s,y+4*s,x+12*s,y+18*s,x,y+18*s),('C',x-12*s,y+18*s,x-20*s,y+4*s,x,y-22*s),close=True),0x5DB9F0,3)
def title(c,t,s,y,sz,col,d=.045,o=26):
    if CL!='en':
        if t>0: ltitle(c,s,W/2,y-sz*.3,int(sz*.95),col,back(t/.6)*(1+.012*sin(t*2.6)),o,sin(t*1.8)*1.2)
        return
    f=font(sz); w=sum(f.measureText(ch) for ch in s); x=W/2-w/2
    for i,ch in enumerate(s):
        cw=f.measureText(ch); k=clamp((t-i*d)/.5)
        if k>0 and ch!=' ':
            c.save(); c.translate(x+cw/2,y+sin(t*2.4+i*.6)*6); z=max(.01,back(k)); c.scale(z,z); c.rotate(sin(t*1.8+i)*2)
            b=skia.TextBlob(ch,f); c.drawTextBlob(b,-cw/2,8,K(0x1C1540,o)); c.drawTextBlob(b,-cw/2,0,K(0x3A2A6F,o)); c.drawTextBlob(b,-cw/2,0,F(col)); c.restore()
        x+=cw
# ------------------------------------------------ scenes
def s01(c,S,t):
    b,f,ti=S.T('boom'),S.T('fall'),S.T('title')
    fa=max(0,t-f); fall=ease(fa/3.2)*1500 if t<ti else 0
    cam(c,(960,540,S.tr(t,[(0,1.0),(1,1.35,9),('fall-.2',1.,.7)]) if t<ti else 1),18*max(0,1-abs(t-b-.4)/.9),t)
    sky(c,'night')
    if t<ti:
        wld(c,.15); glow(c,1420,250-fall*.1,300,0xFFF3C4,.45); c.drawCircle(1420,250-fall*.1,96,F(0xFFF3C4)); [c.drawCircle(1420+a,250-fall*.1+q,r,F(0xE8D9A0)) for a,q,r in((-30,-20,20),(34,16,26),(-12,44,13))]; c.restore()
        lay(c,'cnd',.35,120-fall*.35,dx=-t*14); lay(c,'cn',.7,170-fall*.8,dx=-t*28)
        wld(c)
        for i in range(7):
            k=(t*.05+h01(i,2))%1; x=300+h01(i,3)*1300+sin(t+i)*60; y=k*1200-100-fall; c.save(); c.translate(x,y); c.rotate(sin(t*1.3+i)*40); c.drawPath(path(('M',-24,0),('Q',0,-13,24,0),('Q',0,13,-24,0),close=True),F(0xE8EEFF,.8)); c.drawLine(-30,0,20,0,K(0x9AA6D8,2)); c.restore()
        em='happy' if t<S.T('L2') else 'surprised' if t>=b else 'happy'
        if S.T('L1')<t<S.T('E1'): em='closed'
        y=540+(0 if fa<=0 else -90*sin(min(1,fa/.5)*pi)*(fa<.5)+ (0 if fa<.5 else 80*sin(fa*3)))
        if t<b: 
            for i in range(3):
                k=(t*.35+i/3)%1
                if S.T('L1')<t<S.T('E1')+.5: text(c,'z',1080+k*90,440-k*130,int(30+k*40),0xDDE6FF)
        if fa>.5:
            for i in range(26):
                yy=1200-((t*2600*(.6+h01(i))+h01(i,1)*1400)%1400); xx=h01(i,2)*1920; c.drawLine(xx,yy,xx,yy+150,K(0xDDE6FF,5,.35))
        puff(c,960+sin(t*.6)*40*(fa<=0),y,1.1*(1 if fa<2.3 else max(.05,1-(fa-2.3)/1.1)),t,em if fa<=0 else 'scared',talk=.8 if fa>.1 else (.5 if t>=b else 0),rot=0 if fa<.5 else (fa-.5)*380,arms='up' if t>=b else 'idle',look=(.3,.1) if t<b else (.5,-.5),glowa=.18)
        if t>=b and fa<=0:
            q=(t-b)/1.8; c.drawPath(path(*[('M' if i==0 else 'L',0,0) for i in range(1)]),F(0)); 
        c.restore()
        if t>=b and t<b+2: 
            q=t-b; text(c,'BOOM!',960,240,int(170*back(q/.35))+1,0xFFE066,26,0x3A2A6F) if q<1.6 else None
        flash(c,fl(t-b)*.85)
    else:
        q=t-ti; lay(c,'cnd',.3,150,dx=-t*20); lay(c,'hnight',.4,140); 
        k=clamp(q/.6)
        if k<1: x,y=lerp(1250,1480,k),lerp(-50,800,k*k); c.drawLine(x,y,x-60,y-200,K(0xFFFFFF,9,.7)); circ(c,x,y,16,0xFFFFFF,0)
        else: 
            stars(c,1480,800,clamp((q-.6)/.8),10,170); glow(c,1480,800,120+20*sin(t*5),0xFFF3C4,.6)
        title(c,q-.8,TITLE[0],300,230,0xFFD23F,.09,34); title(c,q-1.3,TITLE[1],480,118,0xFFFFFF,.05,28)
        if q>2.6: puff(c,960,690+max(0,1-(q-2.6)/.6)*600,1.15,t,'shy' if q<4.6 else 'happy',arms='up' if q>4.6 else 'idle',look=(0,-.3))
    iris(c,t,S.dur)
def crowd(c,S,t,emo,look,y=990,pose='idle',xs=((1290,'bob',1),(1130,'rosa',1),(2120,'ann',-1),(2290,'lee',-1)),bob=0,poses=None):
    for i,(x,n,f) in enumerate(xs): A(c,S,t,n,x,y+(i%2)*26,1.12,pose=(poses[i] if poses else pose),emo=emo,face=f,look=look,bob=bob*abs(sin(t*7+i)))
def podium(c,x=1700,y=900):
    rr(c,x-150,y-60,300,90,8,0xB07A4E,6); rr(c,x-170,y-74,340,26,8,0xC9905C,5); c.drawPath(path(('M',x-150,y-46),('Q',x-75,y-8,x,y-46),('Q',x+75,y-8,x+150,y-46)),K(0x7A3FA0,11))
def s02(c,S,t):
    fo,du,ma,mi=map(S.T,('fount','ducks','mayor','mina'))
    if t<fo: v=S.tr(t,[(0,(900,470,1.)),(0,(1500,540,1.),fo+1)])
    elif t<du: v=S.tr(t,[(fo,(1700,700,1.5)),(fo,(1700,760,1.75),du-fo)])
    elif t<ma: v=(760,660,1.3)
    elif t<mi:
        v=S.tr(t,[(ma,(1700,560,1.05)),('L4-.3',(1700,560,1.45),1.6),('frown',(1700,640,1.0),.5),('L6-.1',(1700,540,1.7),.3),('E6+.5',(2160,690,1.7),0),('L8-.1',(1700,560,1.5),0)])
    else: v=S.tr(t,[(mi,(2850,560,1.05)),(mi,(2560,640,1.3),5),('L10-.2',(2430,700,1.7),1.),])
    cam(c,v,ww=3400); sky(c,'day'); wld(c,.12); sun(c,1380,150); c.restore()
    lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hdry',.45,30); wld(c); c.drawImage(IM('tday'),0,0,LIN)
    if t<ma+.01 or t>=mi:
        fountain(c,1700,900)
    if t<fo:
        A(c,S,t,'bob',[(0,500),(0,1700,16)],955,emo='sad',look=(.2,.4)); A(c,S,t,'rosa',[(0,1950),(0,900,15)],1010,emo='sad'); A(c,S,t,'lee',1290,960,pose='think',emo='sad',look=(.2,-.6))
        duck(c,1420+sin(t*.5)*20,890,1.1,t)
    elif t<du:
        for i in range(3): 
            k=ease((t-fo-1.2-i*.35)/.9); c.save(); c.translate(1440+i*46-60,880); c.rotate(k*(70+i*10)); c.drawLine(0,0,0,-90,K(OL,13)); c.drawLine(0,0,0,-90,K(mix(0x6BAF5B,0xA39248,k),7)); [circ(c,0+13*cos(q*1.26),-96+13*sin(q*1.26),9,mix(0xF2668B,0xB98A7A,k),2) for q in range(5)]; circ(c,0,-96,7,0xFFD84A,2); c.restore()
        rr(c,1360,872,170,46,10,0xC8553D,5)
        duck(c,1870,985,1.2,t,-1); k=(t-fo)%1.6
        A(c,S,t,'lee',2060,960,face=-1,pose='shrug',emo='sad')
    elif t<ma:
        q=t-du; bx=lerp(1900,840,1-(1-clamp(q/1.7))**2) if q<3 else 840-900*max(0,(q-3.3)/1.5)**2
        c.drawLine(560,900,560,610,K(OL,18)); c.drawLine(560,900,560,610,K(0x5FB0D8,9)); rr(c,500,560,120,80,12,0x5FB0D8,6); text(c,'BUS',560,614,42,0xFFFFFF)
        bus(c,bx,930,t,q>2.5,1 if q<1.6 or q>3.3 else 0)
        if q<2.5:
            for i in range(3): 
                k=clamp((q-1.75-i*.12)/.55); duck(c,lerp(600+i*92-20,bx-200+i*50,k),985-k*70-sin(k*pi)*90,1.15*(1-.3*k),t,1,walk=t*14 if k>0 else 0,pas=k==0)
    elif t<mi:
        fr=S.T('frown'); em='angry' if fr<=t<S.T('L7')-.2 or t>S.T('L8') else 'happy'
        lk=(.3,-.8) if fr<=t<S.T('L7') else (.4,-.3)
        podium(c); A(c,S,t,'mayor',1700,832,1.2,pose=[(0,'open'),('L5-.6','pointup'),('frown','hips'),('L6','pointup'),('L7','hips'),('L8','pointup')],emo='angry' if fr<=t<S.T('E6')+1 else 'happy',look=(.2,-.8) if fr<=t<S.T('L7') else None,squash=1+.05*sin(t*20)*(S.T('L6')<t<S.T('E6')+.7))
        crowd(c,S,t,em if t<S.T('L7')-.2 else 'sad',lk)
    else:
        A(c,S,t,'mina',[(mi,3300),(mi,2540,5.2)],945,1.15,face=-1 if t<S.T('L11')-.1 else 1,pose=[(0,'idle'),('L9+4','up'),('L9+5.5','idle'),('L10','pointup'),('L12','hips')],look=(.2,-.5) if t<S.T('L11') else None,emo='happy')
        A(c,S,t,'toby',[('L9+1',1700),('L9+1',2290,4.4)],945,1.15,face=1,pose=[(0,'idle'),('L11','shrug'),('E11','idle')],emo=[(0,'happy'),('L11','sad'),('L12','happy')])
    c.restore(); iris(c,t,S.dur)
def line(c,S,t,part,reveal=None):
    sn=S.m.get('sneeze',-99) if S.name=='s03' else -99
    y=lambda x:492+48*4*((x-1360)/700)*(1-(x-1360)/700)*.5
    sh=1 if -.1<t-sn<1.9 else 0
    if part=='back':
        cloth(c,1400,y(1400),0,0,0,t,'sock') if 0 else None
        for x,cc in((1395,0xE8607A),(1470,0x5FB0D8)): cloth(c,x,y(x)-2,0,0,cc,t,'sock')
        cloth(c,1880,y(1880)-4,150,200,0xFFC928,t)
    else:
        k=reveal or 0; w=lerp(270,90,ease(k)); x=1560+(300-30-w)*ease(k)*1.05
        cloth(c,x,y(x)-4,w,250,0x9ED8C8,t*(1+sh*6),sh=sh)
def gbase(c,S,t,img='gdry',skyk='day',hk='hdry',g=0.,wash=True):
    sky(c,skyk); wld(c,.12); sun(c,1500,160); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,hk,.45,20); wld(c); c.drawImage(IM(img),0,0,LIN); sunflower(c,980,926,g,t)
def s03(c,S,t):
    v=S.tr(t,[(0,(700,500,1.)),(0,(930,600,1.25),4),('L1',(860,620,1.5),1.2),('L2-.2',(1080,660,1.7),0),('E2+.2',(960,620,1.4),0),('sneeze+.2',(1300,600,1.05),.5),('L5-.2',(960,620,1.5),0),('walk',(1420,620,1.25),1.6),('L7',(1660,680,1.7),1.2),('L9',(1740,680,2.0),1.),('L10-.1',(1620,690,1.7),0),('L11-.2',(1740,680,1.9),0),('L12-.1',(1620,690,1.6),1),('hug+.3',(1560,640,1.35),3)])
    cam(c,v,ww=2400); gbase(c,S,t)
    rv=clamp((t-S.T('reveal'))/.7); hg=ease((t-S.T('hug'))/.7)
    line(c,S,t,'back')
    def pf():
        e=S.st(t,[(0,'scared'),('L8','shy'),('L9','happy'),('L9','happy'),('L11','sad'),('L12','surprised'),('hug','laugh')])
        k=S.since(t,'sneeze'); puff(c,lerp(1690,1612,hg),lerp(665,772,hg)-sin(hg*pi)*60,lerp(.82,.72,hg),t,e,S.talk('puff',t),face=-1,arms='face' if e=='scared' else 'hug' if hg>.5 else 'idle',tears=S.T('L11')+1.5<t<S.T('L12'),look=(.4,.2))
    if rv>0 and hg<=0: pf()
    line(c,S,t,'front',rv)
    sn=t-S.T('E4')+.55
    if 0<sn<.8:
        for i in range(9): c.drawCircle(1690+cos(i*.7+.2)*220*ease(sn/.8),700+sin(i*.7+.2)*150*ease(sn/.8),8*(1-sn/.8)+1,F(0x9ED8F5))
    A(c,S,t,'gus',[(0,780),('walk+.6',1265,2.6)],930,1.12,face=1,pose=[(0,'idle'),('L1','open'),('E1','hips'),('L3','idle'),('E3','hips'),('L6','shrug'),('E6','idle')],emo=[(0,'happy'),('L1','sad'),('L1+3','happy'),('sneeze','surprised'),('L6','surprised'),('reveal','surprised'),('L8','happy')],look=[(0,(.6,.3)),('sneeze',(.7,-.1))])
    A(c,S,t,'mina',[(0,330),(0,1160,3.4),('walk',1470,1.7)],935,1.15,face=[(0,-1),('sneeze',1),('L5',-1),('walk',1)],pose=[(0,'idle'),('L2','shy'),('E2','idle'),('L5','think'),('walk','idle'),('reveal','reach'),('reveal+1.2','shy'),('L8','wave'),('L9','idle'),('L10','shy'),('L12','open'),('hug','hug')],emo=[(0,'happy'),('sneeze','surprised'),('L5','surprised'),('reveal','surprised'),('L8','happy'),('L11+2','sad'),('L12','happy'),('hug','laugh')],look=[(0,(.4,.2)),('reveal',(.5,-.6))])
    if hg>0: pf()
    if t>S.T('hug'): hearts(c,1600,660,t-S.T('hug'))
    c.restore(); iris(c,t,S.dur)
def s04(c,S,t):
    pl,sp=S.T('play'),S.T('spy'); T=S.T
    if pl<=t<sp-.05: return montage(c,S,t)
    g=.0 if t<T('grow') else ease((t-T('grow')+.4)/2.2)
    if t>=sp: g=1
    v=S.tr(t,[(0,(1000,540,1.)),(0,(1000,600,1.2),4),('L1',(800,560,1.55),.8),('L4-.1',(860,480,1.6),1),('drop1+.3',(760,620,2.0),.4),('L6-.1',(1080,600,1.2),.6),('L8',(800,620,1.4),.6),('L10',(800,640,1.4),0),('laugh',(930,580,1.3),.6),('grow',(980,640,1.4),1.2),('L16-.3',(1000,560,1.),0),('spy',(1850,600,1.6),0)])
    if t>=T('L16')-.3 and t<sp: v=S.tr(t,[('L16-.3',(1000,560,1.)),('L16',(1000,600,1.15),4)])
    cam(c,v,ww=2400); gbase(c,S,t,g=g); line(c,S,t,'back'); line(c,S,t,'front',.0)
    if t>=sp:
        q=t-sp; y=1290-375*back(clamp(q/.6)); c.save(); c.clipRect(skia.Rect.MakeLTRB(1700,0,2400,790))
        A(c,S,t,'mayor',2190,y,1.12,face=-1,pose=[(0,'hips'),('L18','hold')],emo=[(0,'surprised'),('L18','happy')],look=(.4,.2),shadow=False)
        if t<T('L18')-.1:
            hx,hy=2190-20,y-1.12*(66+150+58-6+2); limb(c,[(hx-10,hy+2),(hx-120,hy+14)],40,0xF2C230,12); limb(c,[(hx-120,hy+14),(hx-190,hy+22)],54,0xC9973A,12); c.drawOval(skia.Rect.MakeLTRB(hx-216,hy-6,hx-190,hy+50),F(0xBEE6F5))
        c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(2066,660,2400,812)); fence(c,740,GW); c.restore()
        for i in range(3): duck(c,1850+i*110-t*0,985,1.,t+i,-1) if i==0 else None
        c.restore(); iris(c,t,S.dur); return
    tr=t-T('trip'); lg=t>=T('laugh')
    px=S.tr(t,[(0,1000),('L4-.3',800,.8),('L6',1150,.8),('drop2+.9',1000,.5),('laugh',980,.6)]); py=S.tr(t,[(0,560),('L4-.3',400,.8),('L6',440,.6),('laugh',430,.5)])
    st=T('strain')<t<T('drop1'); em=S.st(t,[(0,'shy'),('L2','happy'),('strain','angry'),('drop1','surprised'),('L6','happy'),('drop2-.6','angry'),('drop2','happy'),('drop3-.6','angry'),('drop3','happy'),('L9','surprised'),('trip','surprised'),('laugh','laugh'),('L13','happy'),('L14','happy')])
    rn=t>T('rain'); 
    if rn: rain(c,t,46,.95,px-85,px+85+60,py+50,900,30,1100,.0,5,0x4FB3EE); splashes(c,t,8,px-90,px+90,915,945)
    A(c,S,t,'toby',[(0,330),(.6,745,3.)],940,1.15,face=1,pose=[(0,'idle'),('L1','point'),('E1','idle'),('L3','open'),('E3','idle'),('L5','shrug'),('E5','idle'),('L8','up'),('E8','idle'),('L10','dance'),('trip','up'),('trip+.5','reach'),('laugh','reach'),('L13','up')],emo=[(0,'happy'),('L1-.4','surprised'),('L4','happy'),('drop1+.35','surprised'),('L5','sad'),('L6','happy'),('trip-.5','scared'),('L13','laugh')],look=[(0,(.4,0)),('L0+3',(.6,-.7)),('L5',(.3,.1)),('L6',(.5,-.5))],bucket=clamp((tr-.25)/.25) if t<T('L13') and tr>.0 else 0,lean=-28*sin(clamp(tr/.8)*pi)*(tr>-.0) if tr<.8 else sin(t*9)*5*(t<T('L13')),bob=60*sin(clamp(tr/.6)*pi) if tr>0 else 18*abs(sin(t*8))*(t>T('L13')))
    A(c,S,t,'mina',[(0,1240)],940,1.15,face=-1,pose=[(0,'idle'),('L2','open'),('E2','idle'),('L6','up'),('E6','idle'),('L7','up'),('E7','idle'),('L13','up'),('E13','hips'),('L15','point'),('grow+.8','up')],emo=[(0,'happy'),('trip+.3','surprised'),('laugh','laugh'),('L13','surprised'),('L14','happy'),('grow+.8','laugh')],look=(.4,-.4),bob=18*abs(sin(t*7))*(T('L13')<t<T('L15')))
    puff(c,px,py,.95*(1+.12*st*sin(t*40)*.4+.1*st),t,em,S.talk('puff',t),face=-1 if px<900 or t>T('L6') else 1,col=0xFFFFFF if not st else 0xFFC9D2,look=(.3,.5),arms='up' if lg else 'idle')
    for m,x0,y1 in(('drop1',800,670),('drop2',1130,900),('drop3',1000,900)):
        d=t-T(m)
        if 0<=d<.35: drop(c,x0,lerp(500,y1,(d/.35)**2),1.2)
        elif .35<=d<.8: 
            for i in range(6): c.drawCircle(x0+cos(i)*70*(d-.35)*2,y1-sin(pi*(d-.35)/.45)*40+i*3,5,F(0x5DB9F0))
    if tr>.3 and tr<1.3: stars(c,745,640,(tr-.3)/1.)
    if t>T('grow')+.8: 
        for i in range(10): k=(t*.8+i/10)%1; c.drawCircle(980+cos(i*2.4)*120*(.4+k),760-k*140+sin(i)*50,6*(1-k),F(0xFFE066))
    if lg and t<T('grow'): notes(c,px,py-40,t)
    c.restore(); iris(c,t,S.dur)
def montage(c,S,t):
    q=t-S.T('play'); D=S.T('spy')-S.T('play'); k=int(q/(D/3)); u=q-k*D/3; 
    if k==0:
        cam(c,(1000,560,1.12+u*.03),ww=2400); gbase(c,S,t,g=1.); line(c,S,t,'back'); line(c,S,t,'front')
        rain(c,t,70,.9,720,1260,470,930,30,1100,0,5,0x4FB3EE); splashes(c,t,14,700,1260,925,960)
        A(c,S,t,'toby',780,945,pose='dance',emo='laugh',bob=26*abs(sin(t*7)),face=1 if sin(t*3.5)>0 else -1); A(c,S,t,'mina',1200,945,pose='dance',emo='laugh',bob=26*abs(sin(t*7+1.5)),face=-1 if sin(t*3.5)>0 else 1); puff(c,990+sin(t*3.5)*170,410,1.05,t,'laugh',.6,arms='up'); notes(c,980,500,t)
    elif k==1:
        cam(c,(1000+u*170,590,1.12),ww=2400); gbase(c,S,t,g=1.); line(c,S,t,'back'); line(c,S,t,'front')
        x=560+u*430; A(c,S,t,'mina',x+330,950,emo='laugh',walk=x/50,run=1,face=1); A(c,S,t,'toby',x+80,975,emo='laugh',walk=x/46+1,run=1,face=1,pose='reach')
        rain(c,t,34,.95,x+180-75,x+180+75,520,960,30,1100,0,5,0x4FB3EE); puff(c,x+190,450+sin(t*6)*24,.95,t,'laugh',.5,arms='up')
    else:
        cam(c,(1020,640,1.35+u*.04),ww=2400); gbase(c,S,t,'gsun','sunset','hdry',1.); c.saveLayer(None,DUSK)
        A(c,S,t,'toby',860,950,emo='closed',pose='tum',lean=4); A(c,S,t,'mina',1110,950,emo='happy',face=-1,pose='shy',look=(.4,-.5)); puff(c,868,585+sin(t*1.5)*3,.62,t*.6,'closed',arms='hug'); 
        for i in range(3): kk=(t*.4+i/3)%1; text(c,'z',930+kk*70,520-kk*120,int(24+kk*34),0xFFFFFF,6,0x5A4A9A)
        c.restore()
    c.restore()
    w=min(u,D/3-u); 
    if w<.16: flash(c,(1-w/.16)*.8,0xFFF6DC)
def net(c,x,y,a):
    c.save(); c.translate(x,y); c.rotate(a); c.drawLine(0,40,0,-230,K(OL,18)); c.drawLine(0,40,0,-230,K(0xB07A4E,9))
    p=path(('M',-84,-290),('Q',-60,-120,20,-110),('Q',90,-150,84,-290),close=True); c.drawPath(p,F(0xFFFFFF,.35)); c.save(); c.clipPath(p,True); [c.drawLine(i*24-140,-300,i*24-40,-100,K(0x6B7A94,3)) for i in range(12)]; [c.drawLine(i*24-40,-300,i*24-140,-100,K(0x6B7A94,3)) for i in range(12)]; c.restore(); c.drawPath(p,K(0x6B7A94,4)); ell(c,0,-290,86,20,0xFFFFFF,0) if 0 else c.drawOval(skia.Rect.MakeLTRB(-86,-310,86,-270),K(OL,11)); c.restore()
def s05(c,S,t):
    T=S.T; ne,ja,sh=T('net'),T('jar'),T('shrink')
    if t<ja:
        cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1560,600,1.25),4.5),('L1',(1520,660,1.55),1),('L2',(1640,640,1.35),1.),('net-.3',(1660,600,1.2),.5),('L3',(1980,600,1.5),.4),('L5-.1',(1560,650,1.6),0)]),10*max(0,1-abs(t-ne-.45)*3),t,ww=3400)
        sky(c,'day'); lay(c,'cw',.25,-40,dx=-t*12); lay(c,'hdry',.45,30); wld(c); c.drawImage(IM('tday'),0,0,LIN); fountain(c,1700,900)
        rr(c,1912,800,14,120,2,0xB07A4E,4); rr(c,1850,730,140,86,8,0xF4EBDD,5); text(c,'TOWN',1920,768,32,OL); text(c,'FOUNTAIN',1920,800,24,OL)
        k=clamp((t-ne)/.45); got=k>=1
        px,py=S.tr(t,[(0,1080),(.4,1560,3.8)]),600
        if got: q=ease((t-ne-.45)/.5); px,py=lerp(1560,1825,q),lerp(600,560,q)
        A(c,S,t,'toby',[(0,850),(.3,1230,3.8)],945,pose=[(0,'idle'),('L3','up'),('L5','face')],emo=[(0,'happy'),('net+.3','surprised'),('L4','scared')],look=(.5,-.1))
        A(c,S,t,'mina',[(0,1040),(.3,1400,3.8),('L5',1500,.7)],950,pose=[(0,'idle'),('L2','point'),('E2','idle'),('net+.4','up'),('L5','reach')],emo=[(0,'happy'),('net+.4','surprised'),('L4','scared'),('L5','sad')],look=(.5,-.3))
        mx=S.tr(t,[(0,2560),('sneak',1950,ne-T('sneak')-.3)],lin=True); my=[(0,1000)]
        A(c,S,t,'mayor',mx,1000,1.18,face=-1,pose=[(0,'hold')],emo=[(0,'happy'),('L3','laugh')],walk=t*7 if T('sneak')<t<ne-.3 else None,bob=14*abs(sin(t*7)) if t<ne-.3 else 0)
        puff(c,px,py,.8,t,S.st(t,[(0,'happy'),('L1','surprised'),('L2','happy'),('net+.4','scared')]),S.talk('puff',t),look=(.5,-.1),arms='up' if got else 'idle')
        an=lerp(-14,-62,ease(k)) if not got else lerp(-62,0,ease((t-ne-.45)/.5)); nx,ny=mx-135,860
        if got: 
            c.save(); c.translate(px-(-0),py+290-20); net(c,0,0,0); c.restore()
        else: net(c,nx,ny,an)
        c.restore()
    else:
        d=ease((t-sh+1)/3); 
        cam(c,S.tr(t,[(ja,(1700,560,1.0)),('L7-.2',(1330,650,1.6),0),('L8-.2',(1780,600,1.35),0),('L9-.1',(1700,650,2.0),0),('L10-.1',(1860,580,1.6),0),('L11-.1',(2130,650,1.6),0),('L12-.1',(1240,680,1.7),0),('L13-.1',(1370,660,1.7),.4),('L14-.1',(1840,590,1.4),0),('shrink',(1700,660,1.5),1.),('shrink+1',(1700,700,2.1),4.5)]),6*(S.talk('mayor',t)>.75 and t>T('L8')),t,ww=3400)
        sky(c,'day'); sky(c,'sunset',a=d) if d>0 else None; lay(c,'cw',.25,-40,dx=-t*12); lay(c,'hdry',.45,30); wld(c); c.drawImage(IM('tday'),0,0,LIN); 
        if d>0: c.drawImage(IM('tdusk'),0,0,LIN,skia.Paint(Alphaf=d))
        sc=S.tr(t,[(0,.95),('L8',.85,3),('L10',.7,2),('L14',.58,3),('shrink',.34,3.5)])
        rr(c,1500,850,400,80,8,0xB07A4E,6); rr(c,1480,834,440,28,8,0xC9905C,5)
        # pipes
        for q in(0,1): c.drawPath(path(('M',1560,560+300),('L',1500,860),('L',1500,470),('L',1610,470)),K(OL if q==0 else 0xB8C4CE,30 if q==0 else 18))
        circ(c,1500,640,40,0xFFFFFF,6); an=sin(t*5)*.6-1.57; c.drawLine(1500,640,1500+28*cos(an),640+28*sin(an),K(0xE5484D,6))
        jar(c,1700,834,1.15,0,True)
        puff(c,1700,834-150-(1-sc)*-60,sc,t,S.st(t,[(0,'scared'),('L9','sad'),('L10','scared'),('L15','sad')]),S.talk('puff',t),arms='face' if t>T('L10') else 'idle',col=mix(0xFFFFFF,0xB9C2DC,d*.8),tears=T('L9')<t<T('L10') or t>sh,look=(.4,0))
        jar(c,1700,834,1.15,0)
        rr(c,1530,874,340,46,8,0xF2C230,5); text(c,'BUMBLE RAIN MACHINE',1700,906,26,OL)
        A(c,S,t,'mayor',1990,960,1.18,face=-1,pose=[(0,'open'),('L8','pointup'),('E8','hips'),('L10','up'),('E10','hips'),('L14','point'),('E14','hips')],emo=[(0,'happy'),('L8','happy'),('L9','angry'),('L15+2','sad')],look=(.5,-.1))
        A(c,S,t,'mina',1390,965,face=1,pose=[(0,'hips'),('L7','point'),('E7','hips'),('L9','reach'),('L10','hips'),('L13','open'),('E13','shy')],emo=[(0,'angry'),('L9','sad'),('L10','angry'),('L15','sad')],tears=t>sh+1)
        A(c,S,t,'toby',1215,985,face=1,pose=[(0,'shy'),('L12','open'),('E12','shy')],emo='sad'); A(c,S,t,'ann',2220,975,1.12,face=-1,pose=[(0,'idle'),('L11','open'),('E11','shy')],emo='sad'); A(c,S,t,'bob',2390,1000,1.12,face=-1,emo='sad',pose='think')
        c.restore(); dark(c,d*.18,0x2A1040)
    iris(c,t,S.dur)
def s06(c,S,t):
    T=S.T; po,ja,op,do=T('pop'),T('jar'),T('open'),T('door')
    cam(c,S.tr(t,[(0,(1040,560,1.)),(0,(700,560,1.25),4),('L1-.2',(600,520,1.7),1),('pop',(680,600,1.3),.3),('jar-.4',(1100,600,1.3),1.6),('L4',(1330,680,1.9),1),('L5',(1240,660,1.6),.8),('L6-.1',(1400,700,2.2),1.),('L7-.1',(1230,660,1.7),1.),('L8-.1',(1060,650,1.7),1),('L10-.1',(1200,600,1.35),1.),('open',(1300,560,1.35),.8),('L11',(1130,620,1.5),.8),('door',(1560,580,1.15),.3),('L14+.1',(1250,580,1.),.4)]),8*(0<t-po-.5<.25),t,ww=2200)
    c.drawRect(skia.Rect.MakeWH(W,H),F(0x241A3A)); wld(c); c.drawImage(IM('hall'),0,0,LIN)
    # door
    dk=clamp((t-do)/.25); rr(c,1880,390,220,412,10,0xFFE3A0 if dk else 0x4A3048,8,0x241A3A)
    if dk: c.drawPath(poly([(1880,800),(2100,800),(1700,1080),(1100,1080)]),F(0xFFE3A0,.25*dk)); glow(c,1990,600,300,0xFFE3A0,.4)
    else: circ(c,1905,610,9,0xC9973A,4)
    c.saveLayer(None,HALLP)
    lid=ease((t-op)/.7); free=ease((t-op-.5)/.9); run=t-T('L14')
    # pedestal, jar
    rr(c,1330,800,240,130,8,0x8A7A9A,6); rr(c,1310,780,280,30,8,0xA596B5,5); jar(c,1450,782,.95,lid,True)
    ps=S.tr(t,[(0,.34),('L6',.28,2),('L9',.42,.6),('L10+1',.5,2),('open+.3',.75,1.2)]); 
    rx=-900*max(0,run-.1)*(run>.1)
    px,py=lerp(1450,1250,free)+rx,lerp(700,560,free)-sin(free*pi)*160
    pf=lambda: puff(c,px,py,ps,t,S.st(t,[(0,'sad'),('L4','happy'),('L6','sad'),('L8','shy'),('L9','laugh'),('L10','happy'),('open','surprised'),('open+1.4','happy'),('L13-.4','scared')]),S.talk('puff',t),face=-1,look=(.4,-.1),tears=T('L6')<t<T('L8'),glowa=.3,arms='up' if T('open')<t<T('L11') else 'idle')
    if free<=0: pf()
    jar(c,1450,782,.95,lid)
    # toby
    if t<po+.12:
        wg=sin(t*13)*5*(t>T('L1')); c.save(); c.clipRect(skia.Rect.MakeLTRB(407,200,1200,622)); 
        k=ease((t-1.2)/1.6); char(c,'toby',560+wg,lerp(1010,722,k),1.1,1,t,pose='reach' if t>T('L1') else 'idle',emo='scared' if t>T('L1') else 'happy',talk=S.talk('toby',t),look=(.5,.4),lean=wg*.8,shadow=False); c.restore(); rr(c,386,618,328,24,6,0x2C1F3E,5,0x1A1230)
    else:
        k=clamp((t-po-.12)/.45)
        if k<1: char(c,'toby',lerp(560,850,k),lerp(722,940,k*k)-sin(k*pi)*110,1.1,1,t,pose='up',emo='scared',look=(.5,.4),lean=k*85,talk=.6,shadow=False)
        elif t<ja-1.1: 
            char(c,'toby',760,925,1.1,1,t,pose='reach',emo='happy' if t>T('L3') else 'closed',lean=82,talk=S.talk('toby',t),shadow=False); stars(c,980,800,clamp((t-po-.57)/1.)) if t<po+1.5 else None
        else: A(c,S,t,'toby',[(0,850),('jar-1',1010,1.2),('L14+.1',-300,1.6)],945,pose=[(0,'idle'),('L8','open'),('E8','idle'),('L11','shrug'),('E11','idle'),('L13','up')],emo=[(0,'happy'),('L6','sad'),('L8','happy'),('L13','scared')],look=[(0,(.4,-.2)),('L11+2',(.3,-.8)),('L12',(.4,0))],hold=(lambda c,h:(shp(c,poly([(h[0]-6,h[1]-4),(h[0]+54,h[1]-14),(h[0]+40,h[1]-46)]),0xF7E3B4,4),c.drawLine(h[0]+2,h[1]-8,h[0]+48,h[1]-20,K(0xF2B70F,7)))) if T('L8')<t<T('L10') else None)
    A(c,S,t,'mina',[(0,250),(.5,395,1),('jar-1.2',1190,1.7),('L14',-100,1.45)],950,face=[(0,1),('jar-1',1),('L11+1.5',-1),('L13-.4',1)],pose=[(0,'idle'),('L1','reach'),('pop+.2','face'),('L3','idle'),('L5','shy'),('E5','idle'),('L7','shy'),('E7','idle'),('L10','open'),('open-.1','reach'),('open+1.3','idle'),('L12','pointup'),('E12','idle'),('L13','up')],emo=[(0,'happy'),('pop','surprised'),('L3','happy'),('L6','sad'),('L7','sad'),('L7+4','happy'),('L13-.4','surprised'),('L14','scared')],look=(.45,-.15))
    if free>0: pf()
    if dk: A(c,S,t,'mayor',[(do,1990),('L14+.4',1500,1.2)],940,1.15,face=-1,cap=True,pose=[(0,'up'),('L13+1.2','point')],emo=[(0,'surprised'),('L13+1.1','angry')])
    c.restore(); c.restore(); iris(c,t,S.dur)
def occ(S,t,ped=False,wave=False,emo={},pose={},look=None,puffin=None):
    def f(c):
        for n,x,y in(('toby',-170,-100),('mina',-8,-96),('gus',150,-58)):
            e=S.st(t,emo[n]) if n in emo else 'happy'; p=S.st(t,pose[n]) if n in pose else 'pedal'
            char(c,n,x,y+sin(t*8+x)*5,.98,1,t,sit=True,pose=p,emo=e,talk=S.talk(n,t),look=(S.st(t,look[n]) if look and n in look else (.4,0)),shadow=False)
        if puffin: puffin(c)
    return f
def s07(c,S,t):
    T=S.T; ho,li,ju,cr=T('hop'),T('lift'),T('jump'),T('crash'); V=620
    if t>=cr:
        q=t-cr; cam(c,(1700,650,1.55+q*.02),22*max(0,1-q*3),t,ww=3400); sky(c,'night'); lay(c,'hnight',.45,30); wld(c); c.drawImage(IM('tnight'),0,0,LIN); c.saveLayer(None,NIGHT); fountain(c,1700,900,front=False)
        k=clamp(q/.22); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,-2000,3400,900)); char(c,'mayor',1700,lerp(200,975,k*k),1.15,-1,t,cap=True,pose='up' if k<1 else 'hips',emo='scared' if k<1 else 'sad',talk=S.talk('mayor',t) if q>.4 else .8,squash=1-.25*max(0,sin(clamp((q-.2)/.35)*pi)),shadow=False,look=(.4,-.5)); c.restore()
        fountain(c,1700,900,back=False); 
        if q>.22: stars(c,1700,740,clamp((q-.22)/1.2),12,260)
        if q>.6:
            for i in range(3): a=t*4+i*2.1; c.save(); c.translate(1700+cos(a)*90,560+sin(a)*20); c.scale(.8,.8); duck(c,0,30,.5,t) if 0 else circ(c,0,0,9,0xFFD84A,3); c.restore()
        c.restore(); c.restore(); iris(c,t,S.dur); return
    stop=ho+.3; X0=300; dist=lambda u: V*min(u,stop-.6)+ (V*.6*(1-(1-clamp((u-stop+.6)/1.2))**2) if u>stop-.6 else 0); D=X0+dist(t); vv=(dist(t+.02)-dist(t))/.02
    up=max(0,t-li); rise=up*up*38+up*50 if t<cr else 0
    z=S.tr(t,[(0,1.05),('L1-.1',1.35,.6),('L2',1.3,.3),('L3',1.5,.4),('E6',1.1,.5),('tub',.92,.8),('hop',1.,.8),('lift',.9,1.2)]); yy=S.tr(t,[(0,560),('L1-.1',640,.6),('E6',580,.4),('tub',520,.7)])
    ox=S.tr(t,[(0,0),('L0',-240,.4),('L1-.1',120,.6),('L2',160,.3),('L3',130,.3),('throw',-120,.5),('tub',60,.8)])
    cam(c,(D+960+ox,yy-min(rise,520)*.75,z),ww=1); sky(c,'night'); wld(c,.1); mx=960+(CAM[0]-960)*.1+420; glow(c,mx,190,260,0xFFF3C4,.45); c.drawCircle(mx,190,72,F(0xFFF3C4)); c.restore()
    lay(c,'cn',.2,-220,a=.8); lay(c,'hnight',.45,30); lay(c,'tnight',1.,0,TW); wld(c); c.saveLayer(None,NIGHT)
    B=D+960; k3=clamp((t-T('tub'))/1.3); tx,ty=B+330+(1-ease(k3))*700,lerp(-300,870,ease(k3))+sin(t*3)*8-rise*.9
    ink=t>=T('hop'); jk=lambda d: clamp((t-ho-d)/.6)
    # thrown sandwich & mayor
    th=t-T('throw'); sl=t-T('slip')
    lag=0 if sl<0 else (V*min(sl,1.6)*.55 if 1 else 0); catch=ease((t-T('slip')-2.2)/3.5)*lag*.95
    mX=B-650-lag+catch
    if t>ju:
        q=t-ju; 
    gone=t>=ju+.45
    A1=dict(walk=D/50 if vv>60 else None,run=1 if vv>60 else 0)
    mrun=1 if t<ju else 0
    if not gone:
        if 0<sl<1.7:
            char(c,'mayor',mX,950-60*sin(clamp(sl/.6)*pi),1.15,1,t,cap=True,pose='up',emo='scared',lean=-88*ease(sl/.35)*(1-ease((sl-1.2)/.5)),talk=.7,shadow=True)
            stars(c,mX-60,850,clamp((sl-.5)/.9)) if sl>.5 else None
        else:
            jx=mX if t<ju else lerp(mX,tx-210,ease((t-ju)/.45)); jy=950 if t<ju else lerp(950,ty+390,ease((t-ju)/.45))
            char(c,'mayor',jx,jy,1.15,1,t,walk=t*13 if t<ju else None,run=mrun,cap=True,pose='reach' if t<li or t>ju else 'point',emo='angry',talk=S.talk('mayor',t),look=(.6,-.2))
    if 0<=th<.9:
        u=clamp(th/.75); sx,sy=lerp(B-250,B-660,u),lerp(780,935,u)-sin(u*pi)*260; c.save(); c.translate(sx,sy); c.rotate(u*700); shp(c,poly([(-34,20),(34,20),(0,-32)]),0xF7E3B4,5); c.drawLine(-26,10,26,10,K(0xF2B70F,9)); c.drawLine(-20,0,20,0,K(0x7CC36A,6)); c.restore()
    if t>=T('tub'):
        kids=[]
        def o(c):
            char(c,'gus',150,-58,.98,1,t,sit=True,pose=S.st(t,[(0,'pedal'),('L7','wave'),('L8','pedal'),('L9','shrug'),('hop','reach'),('lift','pedal')]),emo='happy',talk=S.talk('gus',t),shadow=False,look=(-.5,.1) if t<li else (.4,0))
            if jk(.35)>=1: char(c,'toby',-170,-100,.98,-1 if t>li else 1,t,sit=True,pose='pedal',emo='scared',talk=S.talk('toby',t),shadow=False)
            if jk(0)>=1: char(c,'mina',-8,-96,.98,1,t,sit=True,pose='pedal',emo='happy',talk=S.talk('mina',t),shadow=False)
        tub(c,tx,ty,.92,t,o,rot=sin(t*2.2)*2.5-(3 if gone else 0),rope=True)
    if gone:
        q=t-ju-.45; slip=max(0,q-1.5); char(c,'mayor',tx-205+sin(t*5)*16,ty+390+slip**2*900,1.15,1,t,cap=True,pose='up',emo='scared' if q>.4 else 'angry',talk=.7,lean=sin(t*5)*12,shadow=False,look=(.2,.8))
    def kid(n,x0,d,sc=1.15,**kw):
        k=jk(d)
        if k>=1: return
        if k>0: char(c,n,lerp(x0,tx-30,k),lerp(945,ty-60,k)-sin(k*pi)*230,sc,1,t,pose='up',emo='happy',shadow=False)
        else: char(c,n,x0,945 if n=='mina' else 965,sc,1,t,emo=kw['emo'],talk=S.talk(n,t),pose=kw.get('pose','idle'),look=kw.get('look',(.4,0)),**A1)
    kid('toby',B-230,.35,emo=S.st(t,[(0,'scared'),('L4','sad'),('L5','angry'),('L6','sad'),('tub','surprised')]),pose=S.st(t,[(0,'idle'),('L4','hug'),('L6','hug'),('throw-.1','up'),('slip','idle')]))
    kid('mina',B-10,0,emo=S.st(t,[(0,'scared'),('L3','surprised'),('L5','angry'),('tub','surprised'),('L8','happy')]),pose=S.st(t,[(0,'idle'),('L3','point'),('E3','idle'),('L8','point'),('E8','idle')]))
    if T('L4')<t<T('throw'): x=B-230+82; shp(c,poly([(x,770),(x+62,762),(x+38,722)]),0xF7E3B4,5); c.drawLine(x+10,762,x+52,756,K(0xF2B70F,8))
    k=jk(.1); puff(c,lerp(B+130,tx+60,k),lerp(600,ty-330,k)+sin(t*7)*14*(k<1),.66,t,S.st(t,[(0,'scared'),('tub','surprised'),('L8','happy')]),S.talk('puff',t),face=-1 if t<T('L3') else 1,look=(.5,.2),glowa=.2)
    if vv>200 and t<ho:
        for i in range(8): kk=(t*3+i/8)%1; c.drawCircle(B-260-kk*120+(i%3-1)*220,950-kk*20,16*(1-kk),F(0xE3C08E,.5))
    c.restore(); c.restore(); iris(c,t,S.dur)
def s08(c,S,t):
    T=S.T; pa,gl,sc,ru=T('past'),T('glide'),T('scared'),T('rumble')
    d=ease((t-ru)/2)
    sky(c,'night'); wide=gl<=t<T('L3')-.2
    cam(c,S.tr(t,[(0,(960,470,.95)),('L1-.4',(1040,640,1.45),1),('glide',(960,540,1.),0),('L3-.2',(1050,600,1.75),0),('L4-.1',(960,650,1.75),0),('scared',(900,640,1.75),.6),('L9',(1000,600,1.35),1.),('L10-.2',(1060,520,1.25),.6),('rumble',(960,520,1.),1.),('L11',(1150,480,1.8),1.)]),14*max(0,1-abs(t-ru-.6)/1.1),t)
    wld(c,.1)
    if wide: 
        glow(c,960,470,620,0xFFF3C4,.5); c.drawCircle(960,470,330,F(0xFFF3C4)); [c.drawCircle(960+a,470+q,r,F(0xEBDCA6)) for a,q,r in((-110,-90,64),(130,40,88),(-60,150,46),(60,-190,34))]
    else: glow(c,420,220,260,0xFFF3C4,.45); c.drawCircle(420,220,80,F(0xFFF3C4))
    if t>T('L10')-.3: 
        k=back(clamp((t-T('L10')+.3)/.5))*(1-d*.7); c.save(); c.translate(1500,190); c.rotate(sin(t*2)*8); c.scale(k,k); glow(c,0,0,170,0xFFE9A0,.7); c.drawPath(poly([(cos(j*pi/5-pi/2)*(46 if j%2==0 else 20),sin(j*pi/5-pi/2)*(46 if j%2==0 else 20)) for j in range(10)]),F(0xFFF6D0)); c.restore()
    c.restore()
    lay(c,'cn',.3,80,dx=-t*50,a=.8)
    if t<gl:
        g=ease(t/9)*800; lay(c,'hnight',.45,60+g*.5,dx=-t*120); lay(c,'tnight',.8,140+g*1.6,TW,dx=-t*260) if g<620 else None
    if wide: lay(c,'cnd',.5,330,dx=-t*70)
    if d>0: lay(c,'cs2',.4,-200+(1-d)*-600,dx=-t*70,a=.95*d)
    wld(c); c.saveLayer(None,NIGHT)
    if wide:
        q=t-gl; x=lerp(420,1420,q/(T('L3')-gl)); tub(c,x,700+sin(t*1.5)*20,.52,t,occ(S,t),rot=sin(t*1.2)*3); puff(c,x+280,400+sin(t*2)*40,.42,t,'laugh',arms='up',glowa=.35)
        for i in range(5): bx=300+q*150+i*70-(abs(i-2)*30); by=250+abs(i-2)*36; f=sin(t*9+i)*14; c.drawPath(path(('M',bx-26,by-f),('Q',bx-10,by-6,bx,by+4),('Q',bx+10,by-6,bx+26,by-f)),K(0x2A2A5A,6))
    else:
        em={'toby':[(0,'happy'),('scared','scared'),('L6','shy'),('L10','happy'),('rumble','scared')],'mina':[(0,'happy'),('L4','happy'),('L6','happy'),('L8','shy'),('L8+1.5','happy'),('rumble','surprised')],'gus':[(0,'happy'),('L9','surprised'),('L10','happy'),('rumble','surprised')]}
        po={'toby':[(0,'pedal'),('L2','wave'),('E2','pedal'),('scared','face'),('L5+1.6','up'),('L6','shy'),('L7','pedal')],'mina':[(0,'pedal'),('L4','shy'),('L6','reach'),('L7','shy'),('L8','open'),('E8','pedal')],'gus':[(0,'pedal'),('owl','shrug'),('past','pedal')]}
        lk={'toby':[(0,(.4,-.2)),('L5+1.6',(.2,.9)),('L6',(.5,0))],'mina':[(0,(.4,0)),('L4',(.5,-.5)),('L6',(-.6,0)),('L9',(.4,0))]}
        hop=0; tub(c,900,830+sin(t*2)*12,1.0,t,occ(S,t,emo=em,pose=po,look=lk),rot=sin(t*1.7)*2+d*sin(t*7)*2)
        puff(c,1290,560+sin(t*1.8)*16,.8,t,S.st(t,[(0,'happy'),('L3','sad'),('L4','sad'),('E4','happy'),('scared','happy'),('L10-.3','surprised'),('L10+1','laugh'),('rumble','scared')]),S.talk('puff',t),face=-1 if T('L3')-.3<t<T('scared')+1 else 1,look=(.4,-.4) if t>T('L10')-.3 else (.4,.2),arms='up' if T('L10')<t<ru else 'face' if t>ru else 'idle',glowa=.2)
        ow=t-T('owl')+.9
        if 0<ow<5: owl(c,2130-ow*330 if ow<1.6 else 1602-(ow-1.6)*30 if ow<3.0 else 1560+(ow-3)*900,430-(max(0,ow-3)*200),1.,t,S.talk('owl',t))
    c.restore(); c.restore()
    if t<gl or wide or 1: lay(c,'cnd',1.25,560+(0 if wide else 90),dx=-t*330,a=.55)
    dark(c,d*.32); flash(c,fl(t-ru-.25,.4)*.5); iris(c,t,S.dur)
def ring(c,x,y,dt,col=0xCDBEFF,n=4,sp=700,w=16):
    for i in range(n):
        r=(dt-i*.22)*sp
        if 0<r<1700: c.drawCircle(x,y,r,K(col,w,round(max(0,.7*(1-r/1700)),2)))
def s09(c,S,t):
    T=S.T; bs=[T(m) for m in('b1','b2','b3','b4')]; sh=T('shout'); cl=T('L6')-.3<t
    f=max([fl(t-b,.55) for b in bs]+[0]); shake=max([26*max(0,1-(t-b)/1.3)*(t>=b) for b in bs]+[0])
    v=S.tr(t,[(0,(1100,480,.9)),(0,(1060,500,1.),4.5),('L1-.1',(820,600,1.5),0),('b2',(960,520,1.),0),('L3-.1',(1120,520,1.7),0),('L4-.1',(800,600,1.6),0),('b3',(1050,480,.95),0),('L6-.2',(800,600,1.7),0),('b4',(1050,480,.95),0),('L8-.2',(1120,520,1.9),0),('L9-.1',(800,600,1.6),0),('breath',(1110,520,1.6),0),('shout',(1050,500,1.),.4)])
    cam(c,v,shake,t); sky(c,'storm'); lay(c,'cs2',.25,0,dx=t*25)
    wld(c,.6)
    for i,b in enumerate(bs+[3.2]):
        d=t-b
        if 0<=d<.45: bolt(c,1250+[250,-650,420,-500,100][i],-60,760,i+int(d*12),1-d*1.6)
    grandma(c,1560,380,1.15,t*.7,'happy',flash=f*.8,face_a=0,talk=0,tone=.62); c.restore()
    c.drawRect(skia.Rect.MakeWH(W,H),F(0x120E2A,.28))
    lay(c,'cs',.7,430,dx=-t*90)
    wld(c); c.saveLayer(None,NIGHT)
    for i in(2,3):
        d=t-bs[i]-.15
        if 0<d<2.4:
            ring(c,1560,330,d); c.save(); c.translate(1480,215); z=back(clamp(d/.4)); c.scale(z,z); c.rotate(-6+sin(t*30)*1.2*(d<1)); a=round(clamp((2.2-d)*2),1)
            f0=font(210 if i==3 else 170); s='PUUUFF!' if i==3 else 'PuuuFF...'; w=f0.measureText(s); b=skia.TextBlob(s,f0); c.drawTextBlob(b,-w/2,60,K(0x2C2658,30,a)); c.drawTextBlob(b,-w/2,60,F(0xE9DEFF,a)); c.restore()
    em={'toby':[(0,'scared'),('b4+1','surprised'),('shout','happy')],'mina':[(0,'surprised'),('L4','surprised'),('L6','happy'),('L9','happy')],'gus':[(0,'surprised'),('L6','surprised'),('shout','happy')]}
    po={'toby':[(0,'face'),('L2','up'),('b2','face'),('b4+1','shy'),('shout','up')],'mina':[(0,'pedal'),('L4','pointup'),('b3','think'),('L6','open'),('b4','think'),('L9','open'),('E9','shy'),('shout','up')],'gus':[(0,'pedal'),('b3','think'),('L6','pedal')]}
    tub(c,700,810+sin(t*2.6)*18,.9,t,occ(S,t,emo=em,pose=po,look={'mina':[(0,(.5,-.4)),('L9',(.7,-.4))]}),rot=sin(t*3.1)*4)
    br=t-T('breath'); big=S.tr(t,[(0,0),('breath',.55,2.6),('shout',.1,.25)])
    puff(c,1130,520,.8*(1+big),t,S.st(t,[(0,'scared'),('b4+.9','surprised'),('L8','surprised'),('L9','shy'),('E9','happy'),('breath','closed'),('shout','happy')]),max(S.talk('puff',t),0) if t<sh else max(.5,S.talk('puff',t)),look=(.5,-.3),tears=T('L3')<t<T('L4') or T('L9')+2<t<T('breath'),arms='face' if t<T('b4')+.8 else 'up' if t>=sh else 'idle',glowa=.2+big*.7,sq=big*.1)
    if t>sh: ring(c,1160,520,t-sh,0xFFFFFF,6,620,12)
    # wind
    c.restore()
    for i in range(12): k=(t*(.9+h01(i))+h01(i,2))%1; y=100+h01(i,3)*850; x=2000-k*2300; c.drawLine(x,y,x+190,y-8,K(0xCDD6FF,4,.28))
    c.restore(); flash(c,f*.55); iris(c,t,S.dur)
def s10(c,S,t):
    T=S.T; op=ease((t-T('open'))/2.2); hu=T('hug'); hk=ease((t-hu)/1.2); ha=t-T('ha')
    cam(c,S.tr(t,[(0,(960,540,1.)),('L0',(1180,450,1.25),2),('L1-.1',(860,560,1.8),0),('L2-.1',(1180,450,1.25),0),('hug',(1130,480,1.15),1.),('hug+1.2',(1180,540,1.6),1.2),('L5',(1180,480,1.3),1),('L6-.1',(760,560,1.),1.),('L7-.1',(1080,600,1.9),0),('L8-.1',(1180,470,1.25),0),('L9-.1',(330,650,2.),0),('ha',(960,520,1.),.3)]),16*(ha>0)*S.talk('thun',t),t)
    sky(c,'storm'); sky(c,'gold',a=op) if op>0 else None
    wld(c,.15); glow(c,1250,420,900,0xFFE9B0,round(.7*op,2)) if op>.02 else None; c.restore()
    if op>0: lay(c,'cg2',.3,60,dx=-t*8,a=op)
    if op<1:
        lay(c,'cs2',.4,0,dx=-op*900,a=1-op)
    wld(c)
    e=S.st(t,[(0,'surprised'),('L0+1','happy'),('L2','happy'),('hug','closed'),('hug+2.4','happy'),('L4+2.5','sad'),('L6','surprised'),('L7','happy'),('ha','laugh')])
    grandma(c,1260,430,.95*(1+.04*(ha>0)*sin(t*22)),t,e,S.talk('thun',t),face_a=1 if op>.45 else 0,flash=0,look=S.st(t,[(0,(-.5,.4)),('hug',(-.05,.8)),('L6',(-.8,.6))]),arms=hk*(1-ease((t-hu-3.2)/1)),tone=.62*(1-op))
    hx,hy=lerp(860,1190,hk),lerp(560,690,hk)-sin(hk*pi)*70
    pf=S.st(t,[(0,'shy'),('L1','surprised'),('L2','surprised'),('hug-.3','laugh'),('L3','shy'),('L4+1','happy'),('ha','laugh')])
    puff(c,hx,hy,.8*(1-.1*hk),t,pf,S.talk('puff',t),face=1 if t<T('L6') else -1,look=(.3,-.6) if t<T('L7') else (.5,.1),tears=T('L2')+1<t<hu+1,arms='up' if hu-.2<t<hu+.9 else 'hug' if hu<t<T('L4') else 'idle',glowa=.2)
    if t>hu+1: hearts(c,1190,600,t-hu-1,12)
    c.restore()
    lay(c,'cg',.8,120,dx=-t*30,a=round(op,2)) if op>0 else None
    wld(c); em={'toby':[(0,'surprised'),('L2','happy'),('hug','sad'),('L4','happy'),('L9','surprised'),('ha','laugh')],'mina':[(0,'surprised'),('L2','happy'),('hug','laugh'),('L4','happy')],'gus':[(0,'surprised'),('L2','happy')]}
    po={'toby':[(0,'pedal'),('hug','face'),('L4','pedal'),('L6','wave'),('L9','open'),('ha','up')],'mina':[(0,'pedal'),('hug','shy'),('L4','pedal'),('L6','wave'),('L7','shy'),('ha','up')],'gus':[(0,'pedal'),('L6','wave'),('L7','pedal')]}
    tub(c,380,790+sin(t*2)*14,.82,t,occ(S,t,emo=em,pose=po,look={n:[(0,(.6,-.4))] for n in('toby','mina','gus')}),rot=sin(t*1.7)*2.5); c.restore()
    if op<1: lay(c,'cs',.8,200-op*0,dx=op*1500,a=1-op); dark(c,(1-op)*.25)
    flash(c,fl(t-T('ha'),.4)*.4,0xFFF6DC); iris(c,t,S.dur)
def s11(c,S,t):
    T=S.T; dr,ra,da,du,la,so,lg=map(T,('drop','rain','dance','ducks','land','soak','laugh'))
    wet=ease((t-ra)/2.5); clear=ease((t-la)/2.5); ri=clamp((t-ra)/.8)*(1-clear)
    v=S.tr(t,[(0,(1700,540,1.)),(0,(1700,590,1.12),5),('drop',(1700,470,1.8),.5),('L2-.1',(2150,680,1.6),0),('rain',(1700,480,.92),0),('L3+1',(1700,560,1.1),4),('dance',(1700,600,1.1),0),('dance+2.8',(1230,680,1.5),0),('dance+5.6',(2190,680,1.5),0),('dance+8.4',(1700,600,1.),0),('ducks',(1700,740,1.6),0),('land',(1500,500,.92),0),('L5-.2',(1650,610,1.5),1),('L6-.1',(1560,560,1.7),.5),('soak',(1740,590,1.4),.6),('laugh',(1600,560,1.1),.7)])
    cam(c,v,10*max(0,1-abs(t-ra-.3)*2),t,ww=3400); sky(c,'grey'); sky(c,'rainy',a=round(ri,2)) if ri>0 else None; sky(c,'day',a=round(clear,2)) if clear>0 else None
    if clear>.1: wld(c,.12); rainbow(c,1000,760,640,clear*.75); c.restore()
    lay(c,'crain',.25,-160+(-500)*(1-ease((t-dr+2)/3))-500*clear,dx=-t*30,a=.95) if t>dr-2 and clear<1 else None
    lay(c,'hdry',.45,30); lay(c,'hwet',.45,30,a=round(wet,2)) if wet>0 else None
    wld(c); c.drawImage(IM('tday'),0,0,LIN); c.drawImage(IM('twet'),0,0,LIN,skia.Paint(Alphaf=wet)) if wet>0 else None
    c.saveLayer(None,GREY) if ri>.05 else c.save()
    fountain(c,1700,900 if t>=ra else 900,water=1. if t>ra+3 else 0,t=t,front=not(du<=t<la))
    dance=t>ra+1 and t<la
    if t<ra: podium(c,1700,1010)
    if du<=t<la:
        for i in range(4): x=1560+i*92+sin(t*1.3+i)*24; duck(c,x,872+sin(t*4+i)*5,1.05,t,1 if i%2 else -1,talk=abs(sin(t*9+i)))
        fountain(c,1700,900,water=1.,t=t,back=False)
        q=t-du; k=clamp(q/.7); duck(c,lerp(1200,1480,k),lerp(960,872,k)-sin(k*pi)*210,1.05,t,1) if k<1 else None
        if .7<q<1.3: [c.drawCircle(1480+cos(i)*160*(q-.7),860-sin(clamp((q-.7)/.6)*pi)*90*h01(i),8,F(0xBFE9FF)) for i in range(9)]
    xs=((1290,'bob',1),(1130,'rosa',1),(2120,'ann',-1),(2290,'lee',-1))
    if t<ra: crowd(c,S,t,S.st(t,[(0,'angry'),('drop+.6','surprised')]),(.3,-.8),1000)
    elif dance: 
        em='surprised' if t<ra+1.6 else 'laugh'; crowd(c,S,t,em,(.2,-.7),985,bob=30,poses=('dance','up','dance','dance') if t>=da else ('up','up','open','up'))
    else: crowd(c,S,t,'happy',(.4,-.2),985,xs=((950,'bob',1),(810,'rosa',1),(2120,'ann',-1),(2290,'lee',-1)))
    my=[(0,942)] ; md=t>=ra
    mpose=S.st(t,[(0,'hips'),('L1','pointup'),('E1','hips'),('drop+.45','think'),('rain','open'),('rain+1.8','up'),('dance','dance'),('land','shy'),('L5','open'),('E5','shy'),('soak','shrug'),('L7','shrug'),('laugh','hips')])
    mem=S.st(t,[(0,'angry'),('drop+.45','surprised'),('rain+1.8','laugh'),('land','sad'),('L6','happy'),('soak+.3','surprised'),('L7','sad'),('laugh','laugh')])
    mx=1700 if t<la else 1840
    if not(du<=t<la): A(c,S,t,'mayor',mx,942 if t<ra else 985,1.18,face=1 if t<la else -1,pose=mpose,emo=mem,look=(.2,-.8) if t<ra+2 else (.4,-.3),bob=26*abs(sin(t*7))*(da<=t<du))
    d=t-dr
    if 0<=d<.45: drop(c,1700,lerp(100,530,(d/.45)**2),1.5)
    if .45<=d<1: [c.drawCircle(1700+cos(i*.7)*120*(d-.45),530-sin((d-.45)/.55*pi)*50,6,F(0x5DB9F0)) for i in range(9)]
    if dance and t>=da and t<du: notes(c,1700,700,t,10); notes(c,1250,700,t+.5,5); notes(c,2150,700,t+.7,5)
    if t>=la:
        q=ease((t-la)/1.8); ty=lerp(-200,860,q)
        em={'gus':[(0,'happy')],'mina':[(0,'happy'),('L5','happy'),('soak','surprised'),('laugh','laugh')],'toby':[(0,'happy'),('L5','surprised'),('soak','laugh')]}
        po={'toby':[(0,'wave'),('L5','idle'),('laugh','up')],'mina':[(0,'wave'),('L5','shy'),('laugh','up')],'gus':[(0,'pedal'),('L5','idle')]}
        tub(c,1330,ty+sin(t*2)*6*(q<1),.86,t,occ(S,t,emo=em,pose=po),rot=sin(t*2)*2*(1-q),prop=1 if q<1 else 0)
        px=S.tr(t,[(la,1560),('soak-.2',1840,.6),('laugh',1680,.8)]); py=S.tr(t,[(la,-100),('land',560,1.8),('soak-.2',420,.6),('laugh',480,.6)])
        if so+.3<t<lg+.4: rain(c,t,70,.95,1765,1915,py+40,985,34,1300,0,6,0x4FB3EE); splashes(c,t,12,1730,1950,970,1010)
        puff(c,px,py,.85,t,S.st(t,[(0,'happy'),('L5','shy'),('L6','happy'),('soak','laugh')]),S.talk('puff',t),face=1,look=(.5,.4),arms='up' if t>so else 'idle')
    c.restore(); c.restore()
    if ri>0: 
        rain(c,t,int(300*clamp((t-ra)/1.5)),round(.6*ri,2)); splashes(c,t,40,0,1920,800,1070) if t>ra+.5 else None
    iris(c,t,S.dur)
def s12(c,S,t):
    T=S.T; bo,sn,en=T('boom'),T('snow'),T('end'); eve=ease((t-T('L1')+1.5)/2)
    v=S.tr(t,[(0,(700,560,1.)),(0,(1000,480,1.1),5),('L0+5.6',(960,170,1.05),2.6),('L1-.6',(1150,520,1.),1.6),('L3-.1',(1130,640,1.4),.8),('L4-.1',(1180,560,1.35),.5),('L5-.2',(1010,640,2.),.5),('end',(1150,560,1.),1.5),('end+3',(1150,150,.95),7)])
    cam(c,v,10*max(0,1-abs(t-bo-.3)),t,ww=2400); sky(c,'day'); sky(c,'sunset',a=round(eve,2)) if eve>0 else None
    if eve<1: wld(c,.12); sun(c,1500,160); c.restore()
    if t>T('L1')-1: 
        wld(c,.35); k=ease((t-T('L1')+1)/2.5); f=fl(t-bo)*.6; grandma(c,1500,lerp(760,330,k)-(CAM[1]-540)*.0,.62,t,'laugh' if bo<t<bo+1.4 else 'happy',.6*abs(sin(t*9)) if bo<t<bo+1.3 else 0,flash=f,look=(-.3,.5)); c.restore()
    if t>en: wld(c,.35); rainbow(c,900,900,700,ease((t-en)/3)*.7); c.restore()
    lay(c,'cw',.25,-60,dx=-t*12,a=.8); lay(c,'hwet',.45,20)
    wld(c); c.drawImage(IM('glush'),0,0,LIN); c.drawImage(IM('geve'),0,0,LIN,skia.Paint(Alphaf=eve)) if eve>0 else None
    c.saveLayer(None,DUSK) if eve>.5 else c.save()
    line(c,S,t,'back'); line(c,S,t,'front')
    sunflower(c,980,926,1+ease((t-.8)/5)*.95 if t<8 else 1.95,t)
    # ladder + gus
    for q in(-34,34): c.drawLine(760+q,930,790+q,380,K(OL,17)); c.drawLine(760+q,930,790+q,380,K(0xB07A4E,9))
    for i in range(9): y=880-i*58; x=760+(930-y)*.0545; c.drawLine(x-34,y,x+34,y,K(OL,14)); c.drawLine(x-34,y,x+34,y,K(0xC9905C,7))
    char(c,'gus',782,560,1.0,1,t,pose='wave' if t<T('L1') or t>bo else 'idle',emo='happy',look=(.4,-.6),shadow=False)
    out=ease((t-T('L2')+.3)/1.2); 
    A(c,S,t,'mina',[(0,1500),('L2-.4',1230,1.5)],955,face=[(0,-1),('L2+1',1),('L5',-1),('end',1)],pose=[(0,'idle'),('L2+1','wave'),('L4','idle'),('snow','up'),('end','wave')],emo=[(0,'happy'),('snow','surprised'),('snow+1.5','laugh'),('end','happy')],look=(.4,-.6)) if t>T('L1')-1 else None
    A(c,S,t,'toby',[(0,1750),('L2-.2',1030,1.9)],950,face=1,pose=[(0,'idle'),('L2+1.7','wave'),('L4','idle'),('snow','open'),('L5','shrug'),('end','wave')],emo=[(0,'happy'),('snow+1.5','surprised'),('L5+.5','laugh'),('end','happy')],look=[(0,(.4,-.6)),('snow+1.4',(.1,.2)),('end',(.4,-.6))]) if t>T('L1')-1 else None
    if t>T('L4')-.9:
        k=ease((t-T('L4')+.9)/.9); puff(c,lerp(1900,1130,k),lerp(200,470,k),.9,t,S.st(t,[(0,'happy'),('snow-.5','angry'),('snow','laugh'),('end','happy')]),S.talk('puff',t),face=-1,look=(.2,.4),arms='up' if t>sn else 'idle')
    if t>sn:
        for i in range(70):
            a=(t-sn)*(.16+.1*h01(i,3))+h01(i,1); 
            if a-h01(i,1)>0:
                y=480+((a)%1)*470; x=1130+(h01(i,2)-.5)*620*(1 if i%3 else 1.6)+sin(t*2+i)*18
                if y>480+(t-sn)*330 : continue
                c.save(); c.translate(x,y); c.rotate(t*60+i*30); [c.drawLine(-9,0,9,0,K(0xFFFFFF,3.5)) or c.rotate(60) for _ in range(3)]; c.restore()
        if t>sn+1.3 and t<en: c.drawCircle(1052,770,9,F(0xFFFFFF))
    c.restore(); c.restore(); flash(c,fl(t-bo,.4)*.35); iris(c,t,S.dur)
def s13(c,S,t):
    T=S.T; cr=T('cred'); cam(c,(1050,540,1.)); sky(c,'day'); wld(c,.12); rainbow(c,960,820,700,.6); c.restore(); lay(c,'cw',.25,-20,dx=-t*16); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('glush'),90,0,LIN)
    L=[('bob',330),('ann',500),('toby',800),('mina',1000),('gus',1220),('mayor',1460),('rosa',1650),('lee',1810)]
    for i,(n,x) in enumerate(L):
        k=back(clamp((t-.3-i*.1)/.5)); b=26*abs(sin(t*5+i*.8)); char(c,n,x,985+(1-k)*500,1.12,1 if x<1050 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=b,talk=.3 if i%2 else 0)
    for i in range(3): duck(c,620+i*0+i*30-30+[0,560,620][i],1050,1.,t+i,1 if i==0 else -1,talk=abs(sin(t*8+i)))
    c.restore()
    puff(c,1730+sin(t*1.4)*60,330+sin(t*2)*30,.8,t,'laugh',.4,face=-1,arms='up')
    grandma(c,185,200,.26,t,'happy',.0)
    if t<cr: title(c,t-.4,ENDT[0],360,220,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],240,78,0xFFD23F,.03,28); a=clamp((q-1.2)/.6)
        if a>0 and CL=='en': text(c,TITLE[0]+' '+TITLE[1],960,350,52,0xFFFFFF,14,0x3A2A6F)
        elif a>0: ltitle(c,TITLE[0]+' '+TITLE[1],960,345,52,0xFFFFFF,1,14)
    for i in range(50): k=(t*.16+h01(i,1))%1; x=h01(i,2)*1920+sin(t*2+i)*30; c.save(); c.translate(x,k*1150-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
    dark(c,clamp((t-S.dur+1.2)/1.1)); iris(c,t,S.dur,o=False)
def handicon(c,x,y,s,press):
    c.save(); c.translate(x,y); c.scale(s*(1-.12*press),s*(1-.12*press)); c.rotate(-14)
    p=path(('M',-18,6),('C',-18,-14,18,-14,18,6),('L',18,86),('C',30,74,46,80,46,96),('C',60,88,74,96,72,112),('C',88,106,98,118,96,134),('L',90,196),('Q',84,232,44,232),('L',16,232),('Q',-14,230,-34,196),('L',-62,140),('C',-70,122,-46,108,-34,124),('L',-18,146),close=True)
    shp(c,p,0xFFFFFF,9); [c.drawLine(a,b,a,b+34,K(OL,6)) for a,b in((20,92),(46,104),(72,120))]; c.restore()
def bellicon(c,x,y,s,rot,col):
    c.save(); c.translate(x,y-70*s); c.rotate(rot); c.scale(s,s); circ(c,0,0,13,col,7); circ(c,0,142,19,col,7)
    shp(c,path(('M',-74,124),('C',-52,100,-60,70,-56,48),('C',-50,-2,50,-2,56,48),('C',60,70,52,100,74,124),close=True),col,8); c.drawPath(path(('M',-30,40),('Q',-34,70,-36,92)),K(0xFFFFFF,9,.7)); c.restore()
def sub(c,S,t):
    """Shows small children what to tap: the hand taps Subscribe, then the bell, twice"""
    T=S.T; cam(c,(960,540,1.)); sky(c,'day'); wld(c,.12); sun(c,1330,40 if VERT else 150); c.restore(); lay(c,'cw',.25,-20,dx=-t*16); lay(c,'hwet',.45,20)
    c.drawRect(skia.Rect.MakeLTRB(0,H*.76,W,H),F(0x7CC36A)); c.drawLine(0,H*.76,W,H*.76,K(OL,5))
    cx,by=W/2,(H*.36 if VERT else 330); bx=cx-(0 if VERT else 150); lx,ly=(cx,by+330) if VERT else (cx+400,by); z=1.25 if VERT else 1.15
    ta,be,ag=T('tap'),T('bell'),T('again'); cyc=[(ta,be),(ag+.3,ag+1.6)]
    on=(ta+.35<=t<ag) or t>=ag+.65; ring=(be+.35<=t<ag) or t>=ag+1.95
    pr=max([max(0,1-abs(t-a-.35)/.22) for a,_ in cyc]+[0]); pb=max([max(0,1-abs(t-b-.35)/.22) for _,b in cyc]+[0])
    k=back(clamp((t-T('pop'))/.5)); pul=1+.035*sin(t*7)*(not on)
    if k>0:
        c.save(); c.translate(bx,by); q=k*z*pul*(1-.09*pr); c.scale(q,q)
        if not on: glow(c,0,0,430,0xFFF3A0,.55)
        rr(c,-300,-82+10,600,164,82,0x8A1420 if not on else 0x8A8A94,0); rr(c,-300,-82,600,164,82,0xF0283C if not on else 0xC9CCD6,9)
        text(c,'SUBSCRIBE' if not on else 'SUBSCRIBED',0 if not on else 34,26,84 if not on else 68,0xFFFFFF if not on else 0x3A3A48)
        if on: c.drawPath(path(('M',-262,2),('L',-236,30),('L',-190,-30)),K(0x2FA05A,18))
        c.restore()
        kb=back(clamp((t-T('pop')-.4)/.5))
        if kb>0:
            c.save(); c.translate(lx,ly); q=kb*z*(1-.09*pb); c.scale(q,q); circ(c,0,0,104,0xFFFFFF,9)
            bellicon(c,0,0,.82,sin(t*24)*20 if ring else sin(t*3)*3,0xFFC928 if ring else 0xD9DCE6); c.restore()
            if ring:
                for sd in(-1,1):
                    for r in(150,186): c.drawArc(skia.Rect.MakeLTRB(lx-r*z,ly-r*z,lx+r*z,ly+r*z),(-28 if sd>0 else 152),56,False,K(0xFFC928,12,round(.5+.5*abs(sin(t*9)),1)))
    hx=S.tr(t,[(0,(W+200.,H*.9)),(ta-.7,(bx+120.,by+30.),.8),(be-.6,(lx+14.,ly+20.),.7),(be+1.1,(W*.8,H*.72),.6),(ag-.35,(bx+120.,by+30.),.6),(ag+.95,(lx+14.,ly+20.),.6),(ag+2.5,(W*.85,H*.72),.6)])
    fy=H*.93; m=310 if not VERT else 250
    char(c,'mina',m,fy,1.35,1,t,pose='pointup' if t<be else 'up',emo='happy' if t<be+.4 else 'laugh',talk=S.talk('mina',t),look=(.5,-.7),bob=22*abs(sin(t*7))*(on))
    puff(c,W-m,fy-250,1.15,t,'happy' if t<be+.4 else 'laugh',S.talk('puff',t),face=-1,arms='up',look=(.5,-.6))
    if on: stars(c,bx,by,clamp((t-ta-.35)/.9),12,420) if t<ag else stars(c,bx,by,clamp((t-ag-.65)/.9),12,420)
    for x,y in((T('pop')+.05,0),): pass
    for d0 in(ta+.35,ag+.65):
        if 0<t-d0<.5: c.drawCircle(bx+120,by+30,(t-d0)*340,K(0xFFFFFF,12,round(1-(t-d0)*2,1)))
    for d0 in(be+.35,ag+1.95):
        if 0<t-d0<.5: c.drawCircle(lx,ly,(t-d0)*340,K(0xFFFFFF,12,round(1-(t-d0)*2,1)))
    if t>ta-1: handicon(c,hx[0],hx[1],1.15,max(pr,pb))
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,W/2,H/2,W/2,H/2,o=False)
if EP=="ep1": FN={n:globals()[n] for n in SC}
