from scenes import *
import scenes as _s
CW=3000; HX=1500
NAME={'en':'TARA','hi':'तारा','pa':'ਤਾਰਾ'}[CL]
PC=(0xF2668B,0xFFC928,0x5FB0D8,0x7CC36A,0x9A7BE8,0xF08A3C,0xF7E3C0,0x4E9A86)
DASH=skia.Paint(AntiAlias=True,Color=0xffFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=4,StrokeCap=skia.Paint.kRound_Cap,PathEffect=skia.DashPathEffect.Make([11,10],0))
# ------------------------------------------------ new things
def bow(c,x,y,s,col,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    for d in(-1,1): shp(c,path(('M',0,0),('L',d*30,-17),('L',d*30,17),close=True),col,4)
    circ(c,0,0,8,col,4); c.restore()
def kite(c,x,y,s,t,emo='happy',talk=0.,rot=0,big=0.,look=(.2,0),tail=(-.35,1.),wag=1.,bend=0):
    """Tara: a patchwork kite with a face. big 0..1 adds the quilt that everybody sews"""
    e=1+1.9*big; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    D=lambda k:[(0,-150*k),(112*k,-22*k),(0,150*k),(-112*k,-22*k)]
    bx,by=0,146*e; P=[(bx+tail[0]*i*34+sin(t*4*wag-i*.7)*(6+i*2.6)*wag,by+tail[1]*i*34) for i in range(13)]
    p=path(('M',*P[0]),*[('L',*q) for q in P[1:]]); c.drawPath(p,K(OL,9)); c.drawPath(p,K(0xF7E3C0,4))
    for i in(3,6,9,12): bow(c,*P[i],.9,PC[i%5],sin(t*5-i)*16)
    if big>0:
        q=poly(D(e)); c.drawPath(q,F(0xF7E3C0)); c.save(); c.clipPath(q,True)
        for i in range(-6,6):
            for j in range(-7,7):
                if h01(i,j,3)<big*1.25: 
                    cc=PC[int(h01(i,j,7)*8)]; R=skia.Rect.MakeXYWH(i*62,j*62,62,62); c.drawRect(R,F(cc))
                    if h01(i,j,9)>.55: [c.drawLine(i*62,j*62+12+k*20,i*62+62,j*62+12+k*20,K(0xFFFFFF,6,.45)) for k in range(3)]
                    elif h01(i,j,9)>.25: [c.drawCircle(i*62+16+a*30,j*62+16+b*30,6,F(0xFFFFFF,.5)) for a in(0,1) for b in(0,1)]
                    c.drawRect(R,DASH)
        c.restore(); c.drawPath(q,K(OL,6))
    A4=D(1); m=(0,-22)
    for i,cc in enumerate((0xF2668B,0x5FB0D8,0xFFC928,0x7CC36A)): c.drawPath(poly([A4[i],A4[(i+1)%4],m]),F(cc))
    q=poly(A4); c.save(); c.clipPath(q,True)
    for k in range(5): c.drawLine(20+k*26,-160,20+k*26,-22,K(0xFFFFFF,6,.4))
    for a,b in((-70,20),(-45,50),(-20,80),(-40,8),(-14,38),(-14,112)): c.drawCircle(a,b,8,F(0xFFFFFF,.5))
    c.save(); c.translate(56,40); c.rotate(12); c.drawRect(skia.Rect.MakeXYWH(-26,-24,46,46),F(0x9A7BE8)); c.drawRect(skia.Rect.MakeXYWH(-26,-24,46,46),DASH); c.restore()
    c.restore(); c.drawLine(0,-150,0,150,K(OL,3,.35)); c.drawLine(-112,-22,112,-22,K(OL,3,.35)); c.drawPath(q,K(OL,6))
    c.drawCircle(0,-14,62,F(0xFFF6E0)); c.drawCircle(0,-14,62,K(OL,4))
    for d in(-1,1): c.drawOval(skia.Rect.MakeLTRB(d*38-11,-4,d*38+11,10),F(0xFF7FA0,.6))
    eyes(c,0,-26,24,14,19,emo,t,4,look,ic=0x5A2A6A,brow=OL,bw=5 if emo in('sad','angry','scared','shy') else 0); mouth(c,0,8,16,talk,emo,teeth=False); c.restore()
def sheep(c,x,y,s,t,face=1,emo='happy',look=(.3,0),seed=0):
    c.save(); c.translate(x,y+2*sin(t*3+seed)); c.scale(s*face,s)
    for q in(-34,-12,16,38): c.drawLine(q,-34,q,-2,K(OL,13))
    for a,b,r in((-46,-66,34),(-14,-88,40),(24,-84,38),(46,-58,30),(0,-52,46)): c.drawCircle(a,b,r+5,F(OL))
    for a,b,r in((-46,-66,34),(-14,-88,40),(24,-84,38),(46,-58,30),(0,-52,46)): c.drawCircle(a,b,r,F(0xFFFDF6))
    ell(c,66,-90,30,35,0x4A3A4F,5); 
    for d in(-1,1): ell(c,66+d*32,-104,14,8,0x4A3A4F,4)
    circ(c,60,-122,15,0xFFFDF6,0); circ(c,76,-120,13,0xFFFDF6,0); eyes(c,70,-92,11,9,11,emo,t,seed+1,look,bw=0); mouth(c,70,-72,8,.0,'happy'); c.restore()
def spider(c,x,y,s,t,top,hat=False,col=0x6A5A9A):
    y+=sin(t*1.6+x)*12; c.drawLine(x,top,x,y,K(0xFFFFFF,2,.5)); c.save(); c.translate(x,y); c.scale(s,s)
    for d in(-1,1):
        for k in range(4): a=-.5+k*.42+.12*sin(t*6+k); c.drawPath(path(('M',d*20,0),('L',d*46,-20+k*13),('L',d*58,2+k*15+4*sin(t*6+k))),K(OL,5))
    circ(c,0,0,30,col,5); eyes(c,0,-4,12,9,12,'happy',t,int(x)%5,(0,.2),bw=0); mouth(c,0,12,8,.0,'happy')
    if hat: shp(c,poly([(-15,-26),(15,-26),(0,-62)]),0xF2C230,4); circ(c,0,-62,6,0xE5484D,3)
    c.restore()
def trunk(c,x,y,lid,t=0,shake=0,front=True):
    c.save(); c.translate(x+sin(t*60)*shake*7,y-abs(sin(t*34))*shake*12); 
    if not front:
        c.save(); c.translate(-170,-160); c.rotate(-lid*104); p=path(('M',0,0),('L',0,-30),('Q',170,-104,340,-30),('L',340,0),close=True); shp(c,p,0x8A5A3A,6); [c.drawLine(q,-2,q,-52,K(0xC9973A,12)) for q in(60,280)]; c.restore(); rr(c,-164,-158,328,60,6,0x2E1C22,5)
    else:
        rr(c,-172,-150 if lid>.05 else -160,344,150 if lid>.05 else 160,10,0xA06A44,6); [rr(c,q-9,-150,18,150,3,0xC9973A,4) for q in(-110,110)]; rr(c,-22,-146,44,46,6,0xF2C230,4); c.drawCircle(0,-126,6,F(OL)); c.drawLine(-168,-74,168,-74,K(0x7A4A2E,4))
    c.restore()
def balloon(c,x,y,r,col,t,ln=120,sway=1.):
    a=sin(t*1.7+x*.01)*10*sway; c.drawPath(path(('M',x+a,y+r),('Q',x-a,y+r+ln*.5,x,y+r+ln)),K(OL,3)); ell(c,x+a,y,r*.88,r,col,5); shp(c,poly([(x+a-8,y+r+10),(x+a+8,y+r+10),(x+a,y+r-2)]),col,3); c.drawOval(skia.Rect.MakeLTRB(x+a-r*.5,y-r*.62,x+a-r*.12,y-r*.15),F(0xFFFFFF,.6))
def umb(c,x,y,s,col,up=True,part=2,rot=0):
    """umbrella. up=True planted like a tree; up=False a seat (part 0 = pole, 1 = bowl in front)"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if up:
        c.drawLine(0,0,0,-210,K(OL,15)); c.drawLine(0,0,0,-210,K(0xC9973A,7)); p=path(('M',-135,-190),('C',-125,-330,125,-330,135,-190),('Q',101,-222,68,-190),('Q',34,-222,0,-190),('Q',-34,-222,-68,-190),('Q',-101,-222,-135,-190),close=True); shp(c,p,col,6)
        for q in(-68,0,68): c.drawPath(path(('M',q,-192),('Q',q*.8,-260,0,-296)),K(OL,3,.5))
        circ(c,0,-300,7,0xF2C230,3)
    else:
        if part in(0,2): c.drawLine(0,60,0,-250,K(OL,13)); c.drawLine(0,60,0,-250,K(0xC9973A,6))
        if part in(1,2):
            p=path(('M',-125,-26),('Q',-92,2,-62,-26),('Q',-31,2,0,-26),('Q',31,2,62,-26),('Q',92,2,125,-26),('C',112,112,-112,112,-125,-26),close=True); shp(c,p,col,6)
            for q in(-62,0,62): c.drawPath(path(('M',q,-24),('Q',q*.8,50,0,78)),K(OL,3,.5))
            circ(c,0,84,7,0xF2C230,3)
    c.restore()
def bowl(c,h,t=0,s=1.,duckin=0):
    x,y=h; c.save(); c.translate(x+18,y-8); c.scale(s,s)
    for i in range(3): k=(t*.5+i/3)%1; c.drawCircle(-20+i*20+sin(t*3+i)*5,-34-k*50,9*(1-k)+3,F(0xFFFFFF,round(.6*(1-k),1)))
    if duckin: duck(c,-4,14-0*duckin,.85,t,1,talk=abs(sin(t*7)))
    ell(c,0,-8,50,13,0xF08A3C,5); shp(c,path(('M',-50,-8),('C',-46,46,46,46,50,-8),('Q',0,16,-50,-8),close=True),0x5FB0D8,5); c.restore()
def chairgus(c,S,t,x,y,s=1.05,emo='happy',look=(.3,.1),face=1,duckin=0,talk=None,pose='hold',hold=None):
    c.save(); c.translate(x,y); c.scale(s*face,s)
    for q in(-62,62): c.drawLine(q,-60,q*1.1,0,K(OL,20)); c.drawLine(q,-60,q*1.1,0,K(0x8A5A3A,11))
    rr(c,-84,-250,150,200,40,0xB8475F,6); [c.drawCircle(-50+a*42,-205+b*44,5,F(OL,.5)) for a in range(3) for b in range(3)]; c.restore()
    char(c,'gus',x+6*face,y-92*s,s*.98,face,t,sit=True,pose=pose,emo=emo,talk=S.talk('gus',t) if talk is None else talk,look=look,shadow=False,hold=(lambda c,h:bowl(c,h,t,1.,duckin)) if pose=='hold' else hold)
    c.save(); c.translate(x,y); c.scale(s*face,s); rr(c,-90,-96,170,56,20,0xD9688A,6); rr(c,-104,-142,42,100,18,0xB8475F,6); shp(c,path(('M',-52,-100),('L',84,-100),('Q',96,-60,88,-30),('Q',20,-16,-56,-30),close=True),0x7CC36A,5); [c.drawLine(-50+k*34,-98,-52+k*36,-28,K(0xFFFFFF,6,.5)) for k in range(1,4)]; c.restore()
ORD=('ann','toby','mina','gus','mayor','bob')
def hh(n,s): C=CH[n]; return (C['leg']+C['tor']-20+.7*C['arm'])*s
def chpos(i,kx,ky,t,dx=205,dy=86): return kx-dx*(i+1),ky+70+dy*(i+1)+sin(t*1.9-i*.8)*12
def rope(c,pts,w=6):
    if len(pts)<2: return
    p=skia.Path(); p.moveTo(*pts[0])
    for a,b in zip(pts,pts[1:]): p.quadTo((a[0]+b[0])/2,(a[1]+b[1])/2+16,*b)
    c.drawPath(p,K(OL,w+5)); c.drawPath(p,K(0xFFF6E0,w))
def chain(c,S,t,kx,ky,on,emo={},s=1.,kemo='happy',ks=.95,krot=None,look=None,ducks=0,own={}):
    """everybody who has been picked up, hanging on Tara's string. on: 0..1 how far each one has joined"""
    P=[(kx,ky+60)]+[chpos(i,kx,ky,t) for i in range(len(ORD)) if on.get(ORD[i],0)>=1]; rope(c,P)
    if ducks:
        e=P[-1]
        for i in range(3): d=(e[0]-150-i*95,e[1]+190+i*30+sin(t*4+i)*10); duck(c,*d,1.05,t+i,1,talk=abs(sin(t*3+i))*.6)
        rope(c,[e]+[(e[0]-125-i*95,e[1]+190-86*1.05+i*30+sin(t*4+i)*10) for i in range(3)],4)
    for i,n in enumerate(ORD):
        if on.get(n,0)<=0: continue
        x,y=chpos(i,kx,ky,t); e=S.st(t,emo[n]) if n in emo else 'surprised'; k=on[n]
        lk=look.get(n,(.4,-.2)) if look else (.4,-.2)
        if n=='gus':
            Y=y+300*s; rope(c,[(x,y),(x-10,y+48)]); chairgus(c,S,t,x,Y,s*1.02,'happy' if 'gus' not in emo else e)
        else: char(c,n,x,y+hh(n,s),s,1,t,walk=t*3.2+i*2,pose='up',emo=e,talk=S.talk(n,t),look=lk,lean=sin(t*2.1+i)*5,shadow=False)
    kite(c,kx,ky,ks,t,S.st(t,kemo) if isinstance(kemo,list) else kemo,S.talk('kite',t),rot=(14+sin(t*2.2)*6) if krot is None else krot,tail=(.35,.85))
# ------------------------------------------------ new places
def attic(c):
    c.drawRect(skia.Rect.MakeWH(CW,2600),grad(0,820,(0x5A3E46,0x7E5748)))
    for i in range(34): c.drawLine(i*92,0,i*92,800,K(0x4A3038,4)); c.drawLine(i*92+40,120+h01(i,3)*500,i*92+44,190+h01(i,3)*500,K(0x4A3038,3))
    circ(c,1700,330,150,0xBEE6F5,20,0x3A242A); c.save(); p=skia.Path(); p.addCircle(1700,330,141); c.clipPath(p,True); c.drawRect(skia.Rect.MakeLTRB(1550,180,1850,480),grad(180,480,(0x6FC4EE,0xE4F6FA))); fluffy(c,1660,360,.7,0xFFFFFF); fluffy(c,1790,300,.5,0xFFFFFF,1,3); c.restore(); c.drawLine(1700,185,1700,475,K(0x3A242A,12)); c.drawLine(1555,330,1845,330,K(0x3A242A,12))
    for a,b in((500,-40),(1150,-40),(2250,-40)): c.drawLine(a,b,a-150,800,K(0x3A242A,52)); c.drawLine(a,b,a-150,800,K(0x96694C,38))
    c.drawLine(-10,60,CW,60,K(0x3A242A,64)); c.drawLine(-10,60,CW,60,K(0xA87652,50))
    c.drawRect(skia.Rect.MakeLTRB(0,800,CW,2600),F(0xA0714F)); c.drawLine(0,800,CW,800,K(0x3A242A,7))
    for i in range(1,8): c.drawLine(0,800+i*i*9,CW,800+i*i*9,K(0x7E5640,4))
    for x,y,w,h,cc in((620,660,190,150,0xC99A66),(650,560,140,104,0xB9855A),(2060,640,220,170,0xC99A66),(2100,520,160,122,0xD6AB78),(860,720,130,90,0xD6AB78)): rr(c,x,y,w,h,6,cc,6); c.drawRect(skia.Rect.MakeXYWH(x+w*.4,y+3,w*.2,h-6),F(0xF0D9A8,.7))
    c.drawLine(1010,806,1010,470,K(OL,17)); c.drawLine(1010,806,1010,470,K(0xC9973A,8)); shp(c,poly([(930,500),(970,390),(1050,390),(1090,500)]),0xE8607A,6)
    for x,y,f in((0,95,1),(2990,95,-1)):
        for k in range(4): c.drawPath(path(('M',x+f*(60+k*60),y),('Q',x+f*(30+k*20),y+20+k*20,x,y+60+k*60)),K(0xFFFFFF,3,.45))
        for a in((250,0),(190,150),(60,240)): c.drawLine(x,y,x+f*a[0],y+a[1],K(0xFFFFFF,3,.45))
def windhill(c):
    p=path(('M',0,800),('Q',700,772,1500,792),('Q',2300,812,CW,784),('L',CW,2600),('L',0,2600),close=True); c.drawPath(p,F(0x8CD06F)); c.drawPath(p,K(OL,5))
    c.drawPath(path(('M',0,940),('Q',800,890,1500,930),('Q',2300,970,CW,920),('L',CW,2600),('L',0,2600),close=True),F(0x7CC362))
    for i in range(230):
        a,b=h01(61,i)*CW,816+h01(62,i)*256; k=h01(63,i)
        for d in(8,18,28): c.drawPath(path(('M',a,b),('Q',a+d*.4,b-16,a+d+14,b-20-6*k)),K(0x5FA84E,4))
        if i%4==0: [c.drawCircle(a+7*cos(q*1.26),b-24+7*sin(q*1.26),6,F((0xFFFFFF,0xFFD84A,0xF2A0C0)[i%3])) for q in range(5)]; c.drawCircle(a,b-24,5,F(0xF08A3C))
    x=2350; shp(c,path(('M',x-110,800),('L',x-66,380),('L',x+66,380),('L',x+110,800),close=True),0xF7EBD8,7); shp(c,path(('M',x-84,386),('Q',x,250,x+84,386),close=True),0xC8553D,7); rr(c,x-34,690,68,110,30,0x4E7FA8,5); rr(c,x-26,520,52,62,26,0xBEE6F5,5); rr(c,x-60,470,120,14,4,0xB07A4E,4)
    c.drawLine(1010,800,1010,560,K(OL,18)); c.drawLine(1010,800,1010,560,K(0xB07A4E,10)); rr(c,900,566,230,62,10,0xC9905C,6)
    ltxt={'en':'WINDY HILL','hi':'हवा पहाड़ी','pa':'ਹਵਾ ਪਹਾੜੀ'}[CL]; ltitle(c,ltxt,1015,598,34,0xFFFFFF,1,9)
    for q in range(0,520,70): c.drawLine(120+q,800,120+q,716,K(OL,15)); c.drawLine(120+q,800,120+q,716,K(0xF4EEE2,8))
    for y in(736,768): c.drawLine(110,y,620,y,K(OL,14)); c.drawLine(110,y,620,y,K(0xF4EEE2,7))
def island(c):
    p=path(('M',0,800),('Q',800,770,1500,796),('Q',2300,820,CW,790),('L',CW,2600),('L',0,2600),close=True); c.drawPath(p,F(0x8FD9B6)); c.drawPath(p,K(OL,5))
    for i in range(170):
        a,b=h01(41,i)*CW,816+h01(42,i)*256
        for d in(-9,0,9): c.drawLine(a,b,a+d,b-20,K(0x62B892,4))
        if i%3==0: circ(c,a+30,b-6,9,PC[i%8],3); [c.drawCircle(a+30+q*4,b-6,1.6,F(OL)) for q in(-1,1)]
    for x,s,cc in((180,1.5,0xE8607A),(520,1.1,0x5FB0D8),(1130,1.35,0xFFC928),(2080,1.55,0x9A7BE8),(2480,1.15,0xF08A3C),(2820,1.45,0x4E9A86)): umb(c,x,815,s,cc)
    for i in range(15): x=2240+(i%5)*44+(i//5)*22; y=838-(i//5)*36; ell(c,x,y,38,10,PC[i%8],4); shp(c,path(('M',x-22,y-2),('C',x-20,y-44,x+20,y-44,x+22,y-2),close=True),PC[i%8],4)
    for a,b in((1500,600),(1960,600)): c.drawLine(a,806,a,b-20,K(OL,18)); c.drawLine(a,806,a,b-20,K(0xB07A4E,10))
    c.drawPath(path(('M',1500,604),('Q',1730,660,1960,604)),K(OL,5))
    for i in range(8):
        x=1535+i*50; y=612+26*sin((i+.7)/8*pi); shp(c,path(('M',x,y),('L',x+26,y),('L',x+27,y+50),('Q',x+54,y+58,x+50,y+76),('L',x+4,y+74),close=True),PC[i%8],4); c.drawLine(x+2,y+12,x+25,y+12,K(0xFFFFFF,6))
_im=_s.IM
def _tint(f,col):
    def g(c): f(c); mulA(c,CW,max(H,1080),col)
    return surf(CW,max(H,1080),g,True)
@lc(None)
def IM2(k):
    if k=='attic': return surf(CW,max(H,1080),attic)
    if k=='whill': return surf(CW,max(H,1080),windhill,True)
    if k=='whilleve': return _tint(windhill,0xF2B8B4)
    if k=='isle': return surf(CW,max(H,1080),island,True)
    if k=='isleeve': return _tint(island,0xEEB4BE)
    return _im(k)
_s.IM=IM2; IM=IM2
def puffat(c,S,t,x,y,s=.8,emo='happy',**k): puff(c,x,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('puff',t),**k)
def leaves(c,t,n=14,sp=520,a=.9):
    for i in range(n):
        x=(h01(i,51)*2300+t*sp*(.7+.5*h01(i,52)))%2300-180; y=(h01(i,53)*900+sin(t*3+i)*50)*H/1080; c.save(); c.translate(x,y); c.rotate(t*200+i*50); c.drawPath(path(('M',-15,0),('Q',0,-13,15,0),('Q',0,13,-15,0),close=True),F((0x7CC36A,0xF2B04A,0xF2668B)[i%3],a)); c.restore()
    for i in range(6):
        k=(t*.55+i/6)%1; y=(130+i*150)*H/1080; x=k*2500-300; c.drawPath(path(('M',x,y),('C',x+90,y-26,x+180,y+26,x+270,y),('C',x+320,y-18,x+322,y-50,x+288,y-46)),K(0xFFFFFF,6,round(.6*sin(k*pi),1)))
def sails(c,t,sp=1.):
    c.save(); c.translate(2350,410); c.rotate(t*70*sp)
    for i in range(4): c.rotate(90); c.drawLine(0,0,0,-250,K(OL,14)); rr(c,4,-246,56,176,4,0xFFF6E0,5); [c.drawLine(6,-230+k*34,58,-230+k*34,K(OL,3)) for k in range(5)]; c.drawLine(32,-244,32,-72,K(OL,3))
    circ(c,0,0,17,0xF2C230,5); c.restore()
def hbase(c,S,t,eve=False,wind=1.):
    sky(c,'sunset' if eve else 'day'); wld(c,.12); sun(c,1300,300 if eve else 150); c.restore(); lay(c,'cw',.25,-50,dx=t*46*wind,a=.75 if eve else .95); lay(c,'hwet',.45,40); wld(c); c.drawImage(IM('whilleve' if eve else 'whill'),0,0,LIN); sails(c,t,wind)
def skyup(c,t,sk='day',sp=260,n=12,a=.95,dx=-60,col=0xFFFFFF):
    """climbing through the sky"""
    for i in range(n):
        s=.6+1.3*h01(i,21); y=(h01(i,22)*1700+t*sp*(.4+.5*s))%1700-250; x=(h01(i,23)*2700+t*dx*s)%2700-400; fluffy(c,x*W/1920,y*H/1080,s*1.3,col,a,i)
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; ti,th,tb,op,sn=map(T,('title','thump','thumpb','open','sneeze'))
    if t<ti:
        cam(c,S.tr(t,[(0,(1700,400,1.35)),(0,(1450,540,1.),6),('L1',(1420,640,1.25),3),('thump-.1',(1400,720,1.7),.5),('L2-.1',(1230,620,1.45),.5),('thumpb-.1',(1400,720,1.7),.4),('open',(1380,620,1.3),.8),('L4',(1380,640,1.55),3),('L5-.1',(1440,560,1.9),.5),('L6-.1',(1210,620,1.7),.3),('L7-.1',(1440,560,1.8),.3),('L8-.1',(1210,620,1.6),.3),('L9-.1',(1420,560,1.7),.4)]),ww=CW); wld(c); c.drawImage(IM('attic'),0,0,LIN)
        c.drawPath(poly([(1610,440),(1790,440),(1500,1080),(1120,1080)]),F(0xFFF3C4,.13))
        for x,y in((560,330),(1880,420),(2010,260)): spider(c,x,y,.8,t,60)
        ld=back(clamp((t-op)/.7)); sh=max(clamp(1-abs(t-th-.5)/.5),clamp(1-abs(t-tb-.5)/.5)) if t<op else 0
        trunk(c,1440,945,ld,t,sh,False)
        if t>op+.2:
            u=ease((t-op-.2)/1.1); j=max(0,1-abs(t-sn-.35)/.3); kite(c,1440,lerp(900,585,u)-40*j+sin(t*2)*7,.92,t,S.st(t,[(0,'sleepy'),('L4',"closed"),('sneeze','surprised'),('L5','happy'),('L9','laugh')]),S.talk('kite',t),rot=sin(t*1.8)*5+22*j,look=(-.6,.1),tail=(0,.55),wag=.6)
        trunk(c,1440,945,ld,t,sh,True)
        if 0<t-T('L4')<sn-T('L4')+1.4:
            for i in range(26): k=clamp((t-T('L4')-.6-i*.03)/2.2); c.drawCircle(1440+(h01(i,1)-.35)*460*k,760-h01(i,2)*330*k,(8+16*h01(i,3))*sin(k*pi)+.1,F(0xE8D8C4,.55))
        if sn<t<sn+.9: ltitle(c,{'en':'ACHOO!','hi':'आछूँ!','pa':'ਆਛੂੰ!'}[CL],1500,370,96,0xFFE066,back((t-sn)/.3),22,-6)
        A(c,S,t,'ann',[(0,800),(1.5,1130,3.5),('thump+.4',1060,.4),('L2',1130,.8)],945,1.2,face=1,pose=[(0,'idle'),('thump+.2','face'),('L2','shy'),('thumpb+.2','face'),('open','reach'),('L3','open'),('E3','hug'),('L4','hold'),('sneeze','face'),('L5-.3','idle'),('L6','shrug'),('L8','point'),('L9','up')],emo=[(0,'happy'),('thump+.2','surprised'),('open','surprised'),('L3+.6','happy'),('sneeze','surprised'),('L8','happy'),('L9','laugh')],look=(.6,0))
        c.restore()
    else:
        q=t-ti; cam(c,(960,540,1.)); sky(c,'day'); lay(c,'cw',.3,60,dx=q*90); lay(c,'cw',.5,340,dx=q*150+700)
        a=q*1.1; kite(c,W/2+sin(a)*330,H*.66+cos(a*1.7)*50+max(0,1-q/.7)*700,1.25,t,'laugh' if q>3 else 'happy',.4*abs(sin(t*4)),rot=sin(a)*24,tail=(-.5-.4*cos(a),.7)); leaves(c,t)
        title(c,q-.5,TITLE[0],230,200,0xFFD23F,.09,34); title(c,q-1.,TITLE[1],395,96 if CL=='en' else 110,0xFFFFFF,.03,28)
    iris(c,t,S.dur)
def string(c,a,b,sag=30): c.drawPath(path(('M',*a),('Q',(a[0]+b[0])/2,(a[1]+b[1])/2+sag,*b)),K(OL,6)); c.drawPath(path(('M',*a),('Q',(a[0]+b[0])/2,(a[1]+b[1])/2+sag,*b)),K(0xFFF6E0,3))
def flock(c,t,emo='happy',look=(.3,-.2)):
    for i in range(4): sheep(c,330+i*118,955+(i%2)*16,1.05,t,1,emo,look,i)
def s02(c,S,t):
    T=S.T; la,lo,su=T('launch'),T('loops'),T('supper'); ev=t>=su
    cam(c,S.tr(t,[(0,(520,640,1.5)),(0,(700,600,1.2),4),('L1-1',(1500,600,1.25),1.2),('L1-.1',(1330,680,1.7),.4),('L2-.1',(1680,680,1.8),.4),('L3-.1',(1760,600,1.7),.4),('L4-.1',(1480,660,1.5),.4),('L6-.1',(1680,680,1.9),.3),('L7-.1',(1600,620,1.25),.4),('launch',(1800,440,1.0),1.6),('L8-.1',(2080,360,1.5),.5),('loops',(1800,470,.98),1.2),('supper',(1850,540,1.),0),('L11-.1',(1560,640,1.6),.5),('L12-.1',(2060,360,1.7),0),('L13-.1',(1560,640,1.8),0),('L14-.1',(2060,360,1.8),0)]),ww=CW); hbase(c,S,t,ev)
    if ev: c.saveLayer(None,DUSK)
    flock(c,t); 
    # name in the air
    D=max(.1,su-lo-1.4); u=clamp((t-lo-3.8)/(D-4.2)); kx,ky,rot=1690,800,8+sin(t*3)*5
    if t>=la:
        k=ease((t-la)/2.4); kx,ky=lerp(1690,2080,k)+sin(t*1.1)*26,lerp(800,300,k)+sin(t*1.7)*18; rot=16+sin(t*2)*8
        if lo<t<su:
            d=t-lo
            if d<3.8: a=d/3.8*4*pi; kx,ky=2080+sin(a)*200,300-(1-cos(a))*-110*1.1; rot=16+d/3.8*720
            else: kx,ky=lerp(1380,2220,ease(u)),300+sin(u*24)*46; rot=20+20*cos(u*24)
            if d>3.8:
                im=ltext(NAME,230,0xFFFFFF,26,0x5FB0D8); w=kx-1420; c.save(); c.clipRect(skia.Rect.MakeLTRB(1200,-200,kx-20,700)); c.drawImage(im,1800-im.width()/2,300-im.height()/2,LIN,skia.Paint(Alphaf=.92)); c.restore()
    hand=(1652,800) if t<la else (1655,776)
    if t>=la-.1: string(c,hand,(kx,ky+60),70)
    A(c,S,t,'mina',1360,975,1.15,face=1,pose=[(0,'idle'),('L4','point'),('E4','idle'),('launch','up'),('L9+5','up'),('supper','idle')],emo=[(0,'happy'),('launch','laugh'),('L12','surprised')],look=(.5,-.3))
    A(c,S,t,'toby',1180,985,1.15,face=1,pose=[(0,'idle'),('L1','shy'),('E1','idle'),('launch','up'),('supper','tum'),('L12','shrug')],emo=[(0,'surprised'),('L3','happy'),('launch','laugh'),('supper','happy'),('L12','surprised')],look=(.5,-.3))
    A(c,S,t,'ann',1560,980,1.15,face=1,pose=[(0,'hold'),('launch','reach'),('L11','reach'),('L13','shrug'),('E13+.2','reach')],emo=[(0,'happy'),('launch','laugh'),('supper','happy'),('L12+.6','surprised')],look=(.5,-.5))
    puffat(c,S,t,1840 if t<la else S.tr(t,[('launch',1840),('launch',1330,2)]),560 if t<la else S.tr(t,[('launch',560),('launch',400,2)]),.75,[(0,'happy'),('L3','laugh'),('L4','happy'),('launch','laugh'),('L12','surprised')],face=-1,arms='up' if t>la and not ev else 'idle')
    kite(c,kx,ky,.72 if t<la else .8,t,S.st(t,[(0,'happy'),('L6','laugh'),('L9','laugh'),('L10','happy'),('L12','shy'),('L14','laugh')]),S.talk('kite',t),rot=rot,look=(-.4,.3),tail=(-.7,.55) if t>la else (.5,.35))
    if ev: c.restore()
    c.restore(); leaves(c,t); iris(c,t,S.dur)
def s03(c,S,t):
    T=S.T; u1,u2,u3,sh=map(T,('up1','up2','up3','sheep')); 
    if t>=sh:
        cam(c,S.tr(t,[(sh,(620,560,1.15)),(sh,(640,680,1.6),5)]),ww=CW); hbase(c,S,t,True); c.saveLayer(None,DUSK)
        c.save(); c.translate(900+(t-sh)*30,250-(t-sh)*22); c.scale(.3,.3); chain(c,S,t,600,-100,{'ann':1,'toby':1,'mina':1}); c.restore(); flock(c,t,'surprised' if t<sh+2 else 'happy',(.5,-.9) if t<sh+2 else (.7,.2)); 
        kite(c,960,880,.6,t,'closed',0,rot=8,tail=(.6,.12),wag=.3); [text(c,'z',985+k*40,770-k*70,int(26+k*30),0xFFFFFF,8,0x5A4A8A) for k in((t*.4)%1,(t*.4+.5)%1)]; c.restore(); c.restore(); leaves(c,t); iris(c,t,S.dur); return
    lift=lambda m,h: S.tr(t,[(0,0),(m,h,1.5)])
    a=lift('up1',90)+lift('up2',90)+lift('up3',110)+lift('L7+3',520); b=0+lift('up2',90)+lift('up3',110)+lift('L7+3',520); m_=lift('up3',110)+lift('L7+3',520); m0=S.T('E4')
    cam(c,S.tr(t,[(0,(1750,520,1.0)),(0,(1700,600,1.25),4),('L1-.1',(1720,560,1.5),.4),('L2-.1',(1560,640,1.5),.4),('L3-.1',(1540,600,1.6),.4),('L4-.1',(1340,680,1.7),.3),('up3',(1560,540,1.1),.8),('L5-.1',(1370,640,1.8),.3),('L6-.1',(1430,560,1.2),.5),('L7+3',(1600,300,1.),1.6)]),6*(t<u1),t,ww=CW); hbase(c,S,t,True); c.saveLayer(None,DUSK); flock(c,t,'surprised',(.6,-.6))
    X={'ann':1740,'toby':1535,'mina':1330}; ft={'ann':980-a,'toby':985-b,'mina':975-m_}; ga=u1; gt=T('E2'); gm=T('E4')
    kx,ky=2010+sin(t*1.3)*30,330-a*.9+sin(t*2)*14; H_=lambda n:(X[n],ft[n]-hh(n,1.1)); P=[(kx,ky+60)]
    P+= [H_('ann')] if t>=ga-.2 else [(1836,800)]
    if t>=gt: P.append(H_('toby'))
    else: P.append((P[-1][0]-60,P[-1][1]+130))
    if t>=gm: P[-1:]=[H_('toby'),H_('mina')]
    rope(c,P); wob=lambda i:sin(t*2.6+i)*7
    if t<ga-.2: A(c,S,t,'ann',1740+10*sin(t*7),980,1.1,face=1,pose='reach',emo='angry',look=(.6,-.6),lean=-10)
    else: char(c,'ann',X['ann'],ft['ann'],1.1,1,t,walk=t*8 if t<u2 else t*3,pose='up',emo='surprised' if t>u1+.4 else 'scared',talk=S.talk('ann',t),lean=wob(0),look=(.3,.7),shadow=False)
    if t<gt: A(c,S,t,'toby',[(0,1180),('L2',1535,.8)],985,1.1,face=1,pose=[(0,'face'),('L2','reach')],emo='surprised',look=(.5,-.5))
    else: char(c,'toby',X['toby'],ft['toby'],1.1,1,t,walk=t*8 if t<u3 else t*3,pose='up',emo=S.st(t,[(0,'happy'),('up2+.3','scared'),('L5','surprised')]),talk=S.talk('toby',t),lean=wob(1),look=(-.3,.6),shadow=False)
    if t<gm: A(c,S,t,'mina',[(0,980),('L4',1180,1.),('E4-.6',1330,.5)],975,1.1,face=1,pose=[(0,'idle'),('up1','face'),('L4','hips'),('E4-.7','reach')],emo=[(0,'happy'),('up1','surprised'),('L4','happy')],look=(.5,-.4))
    else: char(c,'mina',X['mina'],ft['mina'],1.1,1,t,walk=t*7 if t<T('L5') else t*3,pose='up',emo=S.st(t,[(0,'happy'),('up3+.5','surprised'),('L6','happy')]),talk=S.talk('mina',t),lean=wob(2),look=(.5,.5),shadow=False)
    py=lerp(450,ft['mina']+36,ease((t-T('L6'))/1.6)) if t>T('L6') else 450
    puffat(c,S,t,1120 if t<T('L6') else lerp(1120,1330,ease((t-T('L6'))/1.6)),py,.72,[(0,'surprised'),('L6','happy'),('E6+.3','angry'),('L7+2','surprised')],arms='up' if t>T('L6') else 'idle',sq=.08*sin(t*18)*(T('E6')+.5<t<T('L7')+3)); kite(c,kx,ky,.95,t,S.st(t,[(0,'happy'),('up1','laugh'),('L6','happy')]),S.talk('kite',t),rot=20+6*sin(t*3),tail=(.4,.85))
    c.restore(); c.restore(); leaves(c,t); iris(c,t,S.dur)
def tb(c,S,t):
    sky(c,'sunset'); wld(c,.12); sun(c,1380,260); c.restore(); lay(c,'cw',.25,-40,dx=t*30,a=.75); lay(c,'hwet',.45,30); wld(c); c.drawImage(IM('tdusk'),0,0,LIN)
def s04(c,S,t):
    T=S.T; ho,gr,bo,du,dg=map(T,('hook','grab','bob','ducks','dgo'))
    KX=S.tr(t,[(0,900),(0,2230,ho+.3)]); KY=S.tr(t,[(0,260),('hook+.3',120,2),('grab+.4',20,1.6),('bob+.4',-120,1.8),('L7+2',-420,4)])+sin(t*1.6)*8; gx=2230-205*4
    if t>=du:
        up=[ease((t-dg-i*.35)/2.4) for i in range(3)]; cam(c,S.tr(t,[(du,(1500,640,1.3)),(du,(1500,720,1.7),3),('dgo',(1520,520,1.1),1.5)]),ww=TW); tb(c,S,t); c.saveLayer(None,DUSK); fountain(c,1700,880,water=1.,t=t); d=t-du
        c.drawLine(1560,-200,1500,lerp(1500,640,ease((t-dg+1.4)/1.)),K(0xFFF6E0,6)) if t>dg-1.4 else None
        for i in range(3): duck(c,1380+i*130+up[i]*(1530-1380-i*130)*.6,985-up[i]*900,1.4,t+i,(1 if i<1 else -1) if d<4 else (-1 if i%2 else 1),talk=abs(sin(t*6+i))*(d>1),walk=t*16 if up[i]>0 else 0)
        c.restore(); c.restore(); iris(c,t,S.dur); return
    cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1420,680,1.45),4),('L1-.1',(1410,690,1.75),.6),('hook',(1500,600,1.1),1.),('L2-.1',(1410,620,1.7),.4),('L3-.1',(1080,680,1.5),.3),('grab',(1350,560,1.05),.6),('L4-.1',(1205,560,1.6),.4),('L5-.1',(960,640,1.5),.4),('bob',(1200,520,1.05),.6),('L6-.1',(1000,530,1.7),.4),('L7-.1',(1500,480,.86),1.),('L7+2',(1500,200,.86),3.),('L8-.1',(1410,120,1.4),.6)]),ww=TW); tb(c,S,t); c.saveLayer(None,DUSK); fountain(c,1700,880,water=1.,t=t)
    c.drawLine(1545,960,1545,860,K(OL,18)); ell(c,1545,860,90,20,0xF7F2E6,5); rr(c,1520,820,40,36,8,0xC8553D,4) # little table
    on={'ann':1,'toby':1,'mina':1,'gus':1 if t>ho+.6 else 0,'mayor':1 if t>gr+.5 else 0,'bob':1 if t>bo+.5 else 0}
    if t<=ho+.6: chairgus(c,S,t,gx,985,1.07,S.st(t,[(0,'happy'),('L1','laugh'),('hook','surprised')]))
    if on['gus']==1 and t<T('L3'): pass
    if t>bo-.1 and not on['bob']: pass
    chain(c,S,t,KX,KY,on,emo=dict(ann=[(0,'scared'),('L7','surprised')],toby=[(0,'scared')],mina=[(0,'surprised'),('L7','happy')],gus=[(0,'surprised'),('L2','happy'),('L8','laugh')],mayor=[(0,'angry'),('bob','surprised'),('L7','sad')],bob=[(0,'surprised'),('L6','sad')]),kemo=[(0,'happy'),('L4','laugh')],s=1.05)
    if not on['mayor']: k=clamp((t-gr)/.5); A(c,S,t,'mayor',[(0,760),('L3',1080,1.2),('grab',1200,.5)],985-sin(k*pi*.6)*200*(k>0),1.1,face=1,pose=[(0,'hips'),('L3','pointup'),('grab','up')],emo='angry',look=(.5,-.6))
    if not on['bob']: k=clamp((t-bo)/.5); A(c,S,t,'bob',[(0,560),('L4+1',820,1.5),('bob',1000,.5)],985-sin(k*pi*.6)*200*(k>0),1.1,face=1,pose=[(0,'idle'),('L5','reach'),('bob','up')],emo=[(0,'surprised'),('L5','happy')],look=(.5,-.6))
    puffat(c,S,t,KX-900,KY+330 if t<ho else KY+300,.6,'surprised'); c.restore(); c.restore(); iris(c,t,S.dur)
def below(c,t):
    """looking straight down at the little town"""
    c.drawRect(skia.Rect.MakeWH(W,H),F(0x8CCB8A)); c.save(); c.translate(W/2,H/2); c.rotate(-8+t*.6); c.translate(-960+t*10,-540)
    for i in range(9):
        for j in range(6): c.drawRect(skia.Rect.MakeXYWH(-300+i*290,-300+j*290,284,284),F((0x8CCB8A,0xA8D67E,0xE8D28A,0x7CBF7C)[int(h01(i,j,77)*4)]))
    c.drawPath(path(('M',-300,300),('C',500,200,800,900,2300,700)),K(0xE8D9B8,56)); c.drawPath(path(('M',1300,-300),('C',1100,300,1500,700,1200,1500)),K(0x7FC4E8,64))
    for i in range(34):
        x,y=100+h01(i,71)*1750,40+h01(i,72)*980; s=26+18*h01(i,73); rr(c,x-s,y-s*.8,2*s,1.6*s,4,WALL[i%6],3); shp(c,poly([(x-s-5,y-s*.8),(x-s*.4,y-s*1.5),(x+s*.4,y-s*1.5),(x+s+5,y-s*.8)]),ROOF[i%6],3); c.drawCircle(x+s+22,y+6,14,F(0x4FA64B))
    c.restore()
def s05(c,S,t):
    T=S.T; cl,ow=T('cloud'),T('owl'); on={n:1 for n in ORD}
    if T('L7')-.1<=t<T('E7')+.3:
        q=t-T('L7'); below(c,q); cam(c,(960,600,1.)); wld(c); char(c,'toby',960,820,1.5,1,t,walk=t*3,pose='up',emo='happy',talk=S.talk('toby',t),look=(.1,.9),shadow=False); c.drawLine(960+20,520,1500,-300,K(0xFFF6E0,7)); c.restore()
        for i in range(4): fluffy(c,((h01(i,5)*2600+q*90)%2600-300)*W/1920,H*(.2+.25*i),1.1,0xFFFFFF,.55,i)
        iris(c,t,S.dur); return
    KX,KY=1620,150+sin(t*1.4)*12
    cam(c,S.tr(t,[(0,(960,620,.86)),(0,(960,560,.92),5),('L1-.1',(720,660,1.15),.6),('owl',(1000,560,1.),.8),('L2-.1',(1100,450,1.45),.5),('L3-.1',(640,760,1.5),.4),('L4-.1',(1100,450,1.45),.4),('L5-.1',(1040,560,1.5),.5),('L6-.1',(1560,290,1.5),.5),('E6+.3',(960,560,.92),.5),('L8-.1',(790,700,1.6),.5),('E8+.5',(960,540,.86),1.2)])); k=t/S.dur; sky(c,'sunset'); sky(c,'gold',clamp(k*1.5-.2)); skyup(c,t,sp=300,a=1.,col=mix(0xF6B9B4,0xFFE9DC,.25+.5*k)); wld(c)
    puffat(c,S,t,300+sin(t)*20,420,.75,[(0,'happy'),('L1','laugh'),('E1+.5','happy')],arms='up' if t<T('L2') else 'idle',look=(.4,0)); chain(c,S,t,KX,KY,on,emo=dict(ann=[(0,'scared'),('L5','surprised'),('L8','happy')],toby=[(0,'scared'),('L2','surprised')],mina=[(0,'happy'),('L5','sad'),('L8','happy')],gus=[(0,'happy')],mayor=[(0,'scared'),('L3','angry'),('L4','sad')],bob=[(0,'closed'),('L2','surprised')]),kemo=[(0,'laugh'),('L5','happy'),('L6','laugh')],ducks=1)
    if t>ow-.6: x=S.tr(t,[('owl-.6',2300),('owl-.6',1000,1.4),('L5-.3',1000),('L5-.3',2500,1.6)]); owl(c,x,215,.95,t,S.talk('owl',t)) if x<2450 else None
    c.restore()
    if cl-1.<t<cl+3.2:
        q=(t-cl+1.)/4.2
        for i in range(12): y=lerp(-900,H+900,clamp(q*1.5-h01(i,31)*.5)); fluffy(c,W*(i+.5)/12,y,3.4*max(1,H/1500),0xFFFFFF,1,i+40)
        dark(c,.55*sin(clamp(q)*pi),0xFFFFFF)
    iris(c,t,S.dur)
def isle_far(c,x,y,s,t):
    c.save(); c.translate(x,y+sin(t*1.2)*10); c.scale(s,s); shp(c,path(('M',-420,0),('C',-360,120,-200,130,-150,230),('C',-90,340,-20,330,20,250),('C',80,160,320,170,420,0),close=True),0xB98AA8,8)
    for i in range(7): c.drawCircle(-250+i*80,60+40*h01(i,3),14+10*h01(i,4),F(0x9A6A8C))
    ell(c,0,0,430,70,0x8FD9B6,8); [umb(c,q,10,.8*z,cc) for q,z,cc in((-300,1.,0xE8607A),(-90,.8,0xFFC928),(170,1.05,0x9A7BE8),(330,.8,0x5FB0D8))]
    for i in range(9): balloon(c,-340+i*82,-250-90*h01(i,8),34,PC[i%8],t+i,130)
    c.restore()
BL=[(660,430,62,0),(760,370,70,2),(850,440,58,4),(720,500,50,1),(960,360,60,5),(2620,420,66,3),(2710,350,60,0),(2560,340,54,1),(330,380,60,4),(400,450,54,5),(1340,330,50,2)]
def ibase(c,S,t,eve=0.,wind=1.):
    sky(c,'gold'); 
    if eve>0: sky(c,'sunset',eve)
    lay(c,'cg2',.2,120,dx=t*20*wind); lay(c,'cg',.45,60,dx=t*34*wind,a=.9); wld(c)
    for x,y,r,cc in BL: balloon(c,x,y+(1-wind)*30,r,PC[cc],t,820-y-r,.3+.7*wind)
    if eve>.5: c.drawImage(IM('isleeve'),0,0,LIN)
    else: c.drawImage(IM('isle'),0,0,LIN)
def tinyhat(c,C,t,talk,emo): 
    c.save(); c.translate(6,-100); c.rotate(-8); ell(c,0,-24,46,9,0xE5484D,4); shp(c,path(('M',-24,-26),('C',-22,-74,22,-74,24,-26),close=True),0xE5484D,4); c.drawLine(-23,-32,23,-32,K(0xFFD84A,8)); circ(c,0,-66,8,0xFFFFFF,3); c.restore()
def s06(c,S,t):
    T=S.T; i_,ht,pl,stl=map(T,('isle','hat','play','still'))
    if t<i_:
        z=1+t*.02; cam(c,(960,540,z)); sky(c,'gold'); lay(c,'cg2',.3,120,dx=-t*30); wld(c); isle_far(c,1150,560,1.05,t); c.save(); k=t/i_; c.translate(lerp(-100,560,ease(k)),lerp(900,240,ease(k))); c.scale(.34,.34); chain(c,S,t,600,0,{n:1 for n in ORD},ducks=1); c.restore(); c.restore(); lay(c,'cg',.8,210,dx=-t*70); iris(c,t,S.dur); return
    w=1-ease((t-stl+1)/2); ev=ease((t-T('L9'))/5); XH.clear()
    if t>ht+.5: XH['mayor']=tinyhat
    cam(c,S.tr(t,[(i_,(1000,460,1.)),(i_,(1500,540,1.),5),('L2-.1',(800,520,1.35),.6),('L3-.1',(1640,660,1.5),0),('L4-.1',(2200,690,1.55),0),('hat',(2130,650,1.9),.6),('L6-.1',(1230,690,1.6),0),('L7-.1',(1700,420,1.4),0),('L8-.1',(960,640,1.7),0),('play',(1500,540,.98),0),('play',(1500,520,.94),9),('L9',(1500,540,1.),1),('still',(1500,480,1.1),2.5)]),ww=CW); ibase(c,S,t,ev,w); P=pl<t<T('L9')+3; B=lambda i:abs(sin(t*4.2+i*1.3))*210*P
    def ball(x,i):
        if P: q=1-B(i)/210; ell(c,x,1000-60+q*14,96+q*12,66-q*16,PC[i%8],6); c.drawOval(skia.Rect.MakeLTRB(x-50,905+q*18,x-14,922+q*18),F(0xFFFFFF,.6))
    X=dict(mina=930,toby=1500,mayor=2080,bob=1230,ann=1830,gus=2420) if P else {}
    for i,n in enumerate(X): ball(X[n],i)
    em=lambda k:'laugh' if P else k
    chairgus(c,S,t,2420,985-(110+B(5) if P else 0),1.05,em('happy')); hm=(lambda c,h:(c.save(),c.translate(h[0]+10,h[1]-26),c.rotate(-8),rr(c,-30,-40,60,74,3,0xFFFFFF,4),[c.drawLine(-20,-26+q*13,18,-26+q*13,K(0x5FB0D8,4)) for q in range(5)],c.restore()))
    A(c,S,t,'ann',X.get('ann',1850),985-(110+B(4) if P else 0),1.12,face=-1,pose='up' if P else [(0,'open'),('L7','reach'),('still','shy')],emo=em([(0,'happy'),('still','surprised')]),shadow=not P)
    A(c,S,t,'mayor',X.get('mayor',2130),990-(110+B(2) if P else 0),1.12,face=1 if t<ht else -1,pose='up' if P else [(0,'hips'),('L4','up'),('E4','reach'),('hat+.4','up'),('L5','hips'),('still','face')],emo=em([(0,'angry'),('L3','surprised'),('L4','laugh'),('L5','happy'),('still','surprised')]),shadow=not P)
    A(c,S,t,'bob',X.get('bob',1230),985-(110+B(3) if P else 0),1.12,face=1,pose='up' if P else [(0,'open'),('L6','hold'),('L7','idle'),('still','shrug')],emo=em([(0,'happy'),('L6','laugh'),('L7','happy'),('still','surprised')]),hold=hm if T('L6')-.3<t<pl else None,shadow=not P)
    A(c,S,t,'toby',X.get('toby',S.tr(t,[(i_,1100),('L2',1640,3)])),985-(110+B(1) if P else 0),1.12,face=1,pose='up' if P else [(0,'idle'),('L3','up'),('E3','reach'),('still','shrug')],emo=em([(0,'surprised'),('L3','laugh'),('L7','happy'),('still','surprised')]),shadow=not P)
    A(c,S,t,'mina',X.get('mina',S.tr(t,[(i_,500),(i_,900,3.5)])),980-(110+B(0) if P else 0),1.12,face=1,pose='up' if P else [(0,'idle'),('L2','up'),('E2','open'),('L7','idle'),('L8','think'),('still','shy')],emo=em([(0,'happy'),('L2','laugh'),('L7','happy'),('L8','surprised'),('still','surprised')]),look=(.6,-.6),shadow=not P)
    puffat(c,S,t,1100+sin(t*.8)*60,380 if P else 520,.75,em('happy'),arms='up' if P else 'idle'); [duck(c,560+i*80,1010-(B(i+2)*.5),1.1,t+i,1,talk=.4*P) for i in range(3)]
    a=t*1.3; dn=ease((t-stl-.5)/2.4); kite(c,1700+sin(a)*(300 if P else 40)*w,lerp(300+cos(a*1.6)*50*w,560,dn),.85,t,S.st(t,[(0,'happy'),('L7','happy'),('play','laugh'),('still','surprised')]),S.talk('kite',t),rot=sin(a)*22*w+dn*16*sin(t*2),look=(-.3,.5),tail=(-.5*w,.75))
    if P: notes(c,1500,560,t,8)
    c.restore(); XH.clear(); leaves(c,t,8,300*w+10,.7*w) if w>.05 else None; iris(c,t,S.dur)
def dkbox(c,S,t,q,spid):
    """the inside of the trunk"""
    c.drawRect(skia.Rect.MakeWH(W,H),F(0x1A1426)); cam(c,(960,540,1.+q*.012)); wld(c); L=0 if spid else clamp(1-(q-2.2)/1.8)
    for i in range(12): c.drawLine(i*180-60,0,i*180-60,1080,K(0x241B34,7))
    if L>0: c.drawPath(poly([(500,0),(1420,0),(1200,1080),(720,1080)]),F(0xFFE9A8,.35*L)); rr(c,lerp(1500,380,1-L),-60,1160,90,10,0x5A3A2A,6)
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xff000000|mix(0x7A74B0,0xFFFFFF,L*.8),skia.BlendMode.kModulate))); kite(c,960,640,1.15,t,'sad' if not spid else S.st(t,[(0,'happy'),('L6+5','sad')]),S.talk('kite',t),rot=-6,look=(.0,-.8 if not spid else -.3),tail=(.7,.22),wag=.2); c.restore()
    if spid: [spider(c,x,y,1.05,t,0,col=(0x6A5A9A,0x8A5A7A,0x5A7A9A)[i%3]) for i,(x,y) in enumerate(((330,300),(560,520),(730,220),(1210,260),(1400,500),(1620,320)))]
    c.restore()
def s07(c,S,t):
    T=S.T; hu=T('hug')
    if T('L4')+2.6<t<T('E4')+.5: dkbox(c,S,t,t-T('L4')-2.6,False); iris(c,t,S.dur); return
    if T('L6')-.1<t<T('E6')+.6: dkbox(c,S,t,t-T('L6'),True); iris(c,t,S.dur); return
    cam(c,S.tr(t,[(0,(1500,460,1.05)),(0,(1520,600,1.2),6),('L1-.1',(1080,690,1.7),0),('L2-.1',(2150,680,1.7),0),('L3-.1',(1330,680,1.75),0),('L4-.1',(1560,740,2.1),.6),('L5-.1',(1690,680,1.8),0),('L7-.1',(1700,680,1.7),0),('L7+3',(1660,700,1.9),4),('L9-.1',(1580,740,2.0),.5),('hug',(1620,700,1.6),.8),('L11-.1',(1560,730,1.9),.5),('L12-.1',(1400,640,1.35),.5)]),ww=CW); ibase(c,S,t,1.,.06); c.saveLayer(None,DUSK); XH['mayor']=tinyhat
    dn=ease(t/3.6); chairgus(c,S,t,2430,985,1.05,'happy' if t>hu else 'sad'); A(c,S,t,'mayor',2150,990,1.12,face=-1,pose=[(0,'hips'),('L2','shrug'),('E2','shy'),('L12','up')],emo=[(0,'surprised'),('L2','sad'),('hug','happy')]); A(c,S,t,'bob',910,985,1.1,face=1,pose='shy',emo=[(0,'sad'),('hug','happy')])
    A(c,S,t,'toby',1080,985,1.12,face=1,pose=[(0,'shy'),('L1','shrug'),('E1','shy'),('L12','up')],emo=[(0,'sad'),('hug','happy'),('L12','laugh')]); A(c,S,t,'mina',1310,980,1.12,face=1,pose=[(0,'idle'),('L3','open'),('E3','shy'),('L12-.1','pointup')],emo=[(0,'sad'),('hug','happy'),('L12','laugh')],look=(.5,.3))
    k=ease((t-hu)/.7); A(c,S,t,'ann',[(0,1900),('L4+1',1760,1.2),('hug-.1',1700,.5)],985,1.12,face=-1,pose=[(0,'shy'),('L5','face'),('L7','open'),('L8','reach'),('E8','shy'),('L10','open'),('hug','hug')],emo=[(0,'surprised'),('L4','sad'),('L10','happy'),('hug','closed'),('hug+2.4','happy')],tears=T('L5')<t<T('L9'),look=(.5,.5))
    kite(c,1545+k*30,lerp(430,830,dn)+sin(t*4)*20*(1-dn)-k*20,.92,t,S.st(t,[(0,'surprised'),('L3+3','sad'),('L9','shy'),('E10','happy'),('hug','closed'),('hug+2.4','happy'),('L11+2','shy'),('L12','surprised')]),S.talk('kite',t),rot=lerp(20*sin(t*3),-6+k*10,dn),look=(.5,-.3),tail=(-.8,.0),wag=.25)
    puffat(c,S,t,1180,560,.72,[(0,'sad'),('hug','happy'),('L12','laugh')]); hearts(c,1640,700,t-hu,10) if t>hu else None
    c.restore(); c.restore(); XH.clear(); iris(c,t,S.dur)
UM=(0xE8607A,0x5FB0D8,0xFFC928,0x9A7BE8,0xF08A3C,0x4E9A86)
def seats(c,S,t,x0,y0,dx,kx,ky,emo={},talkall=0,s=.95,sag=26,k=1.):
    """everybody sitting in an upside-down umbrella under the big quilt kite"""
    n=len(ORD); Q=[(x0+(i-(n-1)/2)*dx,y0+sag*(1-((i-(n-1)/2)/2.5)**2)+sin(t*1.7+i)*9*k) for i in range(n)]
    for x,y in Q: string(c,(x,y-240*s),(kx+(x-kx)*.24,ky+120-abs(x-kx)*.05),0)
    for i,(m,(x,y)) in enumerate(zip(ORD,Q)):
        umb(c,x,y,s,UM[i],False,0,sin(t*1.5+i)*3*k); C=CH[m]
        char(c,m,x,y+2-(20 if m in('toby','mina') else 0),.9*s,1 if i<3 else -1,t+i*.0,sit=True,pose='hold' if m=='gus' else S.st(t,[(0,'idle')]) if m!='mina' else 'up',emo=S.st(t,emo[m]) if m in emo else 'happy',talk=S.talk(m,t),shadow=False,look=(.4,-.2),hold=(lambda c,h:bowl(c,h,t,.9)) if m=='gus' else None); umb(c,x,y,s,UM[i],False,1,sin(t*1.5+i)*3*k)
def s08(c,S,t):
    T=S.T; se,bl=T('sew'),T('blow'); D=T('L4')-se; g=clamp((t-se-.8)/(D-1.5)); XH['mayor']=tinyhat
    if t<T('L7')-.6:
        cam(c,S.tr(t,[(0,(1500,540,1.)),(0,(1620,620,1.3),4),('L1-.1',(2010,690,1.7),0),('L2-.1',(1060,690,1.6),0),('L3-.1',(2300,690,1.6),0),('sew',(1500,560,1.05),0),('sew+4',(1500,520,.95),5),('L5-.1',(1500,430,1.5),.6),('L6-.1',(1730,560,1.5),.6)]),ww=CW); ibase(c,S,t,1.,.06); c.saveLayer(None,DUSK)
        ky=S.tr(t,[(0,790),('sew',560,2)]); ks=S.tr(t,[(0,.9),('sew',.95,1)]); kite(c,1500,ky+sin(t*1.4)*6,ks,t,S.st(t,[(0,'happy'),('sew+2','laugh'),('L4','happy'),('L5','scared'),('L6+3','happy')]),S.talk('kite',t),rot=sin(t*1.2)*3*(t>se),big=g,look=(.3,.2),tail=(-.8,.05) if t<se else (.3,.35),wag=.4)
        dn=se<t<T('L4'); X=dict(ann=1760,toby=1120,mina=1280,bob=930,mayor=2010)
        cloth_=lambda col,st:(lambda c,h:(shp(c,path(('M',h[0]-50,h[1]-14),('Q',h[0]+20,h[1]-36,h[0]+84,h[1]-10),('L',h[0]+78,h[1]+74),('Q',h[0]+14,h[1]+52,h[0]-46,h[1]+72),close=True),col,5),[c.drawLine(h[0]-30+q*30,h[1]-14,h[0]-28+q*30,h[1]+60,K(st,9)) for q in range(4)]))
        socks=lambda c,h:[shp(c,path(('M',h[0]-30+i*22,h[1]-60+14*(i%2)),('l' if 0 else 'L',h[0]-8+i*22,h[1]-60+14*(i%2)),('L',h[0]-6+i*22,h[1]-10),('L',h[0]+18+i*22,h[1]+10),('L',h[0]-28+i*22,h[1]+12),close=True),PC[(i*3)%8],4) for i in range(4)]
        needle=lambda c,h:(c.drawLine(h[0],h[1],h[0]+52,h[1]-40,K(OL,9)),c.drawLine(h[0],h[1],h[0]+52,h[1]-40,K(0xDDE3EA,4)),c.drawPath(path(('M',h[0],h[1]),('Q',h[0]-40,h[1]+60,h[0]-90,h[1]+30)),K(0xE5484D,4)))
        chairgus(c,S,t,2330,985,1.05,S.st(t,[(0,'happy'),('L3+3','surprised'),('E3','happy')]),face=-1,pose='open' if T('L3')<t<T('E3') else 'hold',hold=cloth_(0xE5484D,0xFFFFFF))
        A(c,S,t,'mayor',S.tr(t,[(0,2010),('sew',1960,.8)]),990,1.12,face=-1,pose=[(0,'hips'),('L1','hold'),('E1+.4','hips'),('sew','dance'),('L4','hips')],emo=[(0,'happy'),('L5','surprised'),('L6','happy')],hold=cloth_(0xF2C230,0xFFFFFF) if T('L1')-.2<t<T('E1')+.5 else None,bob=14*abs(sin(t*5))*dn)
        A(c,S,t,'bob',930,985,1.1,face=1,pose=[(0,'idle'),('sew','dance'),('L4','idle')],emo='happy',bob=14*abs(sin(t*5+1))*dn); A(c,S,t,'toby',1100,985,1.12,face=1,pose=[(0,'idle'),('L2-.1','hold'),('E2+.3','idle'),('sew','dance'),('L4','up'),('L5','idle')],emo=[(0,'happy'),('L2','laugh'),('L5','happy')],hold=socks if T('L2')-.3<t<se else None,bob=14*abs(sin(t*5+2))*dn)
        A(c,S,t,'mina',1270,980,1.12,face=1,pose=[(0,'idle'),('sew','reach'),('L4','up'),('L5','idle')],emo=[(0,'happy'),('sew','laugh'),('L5','happy')],bob=14*abs(sin(t*5+3))*dn); A(c,S,t,'ann',1740,985,1.12,face=-1,pose=[(0,'pointup'),('E0','hold'),('sew','reach'),('L4','hips'),('L6','open')],emo='happy',hold=needle if t<T('L4') else None,look=(.5,-.4)); puffat(c,S,t,1130+sin(t)*30,470,.72,'happy',arms='up' if dn else 'idle')
        if dn:
            for i in range(16): # patches fly in
                u=(t-se-.4-i*(D-2.4)/16)/1.3
                if 0<u<1: x0=(930,1120,1960,2330)[i%4]; a=h01(i,6)*6.3; x=lerp(x0,1500+cos(a)*90*(1+g),ease(u)); y=lerp(860,560+sin(a)*110*(1+g),ease(u))-sin(u*pi)*160; c.save(); c.translate(x,y); c.rotate(u*360); c.drawRect(skia.Rect.MakeXYWH(-32,-32,64,64),F(PC[i%8])); c.drawRect(skia.Rect.MakeXYWH(-32,-32,64,64),K(OL,5)); c.drawRect(skia.Rect.MakeXYWH(-26,-26,52,52),DASH); c.restore()
            notes(c,1500,460,t,7)
        c.restore(); c.restore()
    else:
        q=t-bl; up=max(0,q-1.4)**2*60 if q>0 else 0; cam(c,S.tr(t,[('L7-.6',(1500,540,.95)),('L7-.1',(760,560,1.25),.6),('blow+.6',(1400,470,.92),.8)]),8*(0<q),t,ww=CW); ibase(c,S,t,1.,1. if q>0 else .06); c.saveLayer(None,DUSK); inf=clamp((t-T('E7')+.2)/.8)*(1-clamp((q-.9)/1.6))
        seats(c,S,t,1600,930-up,232,1600,330-up,k=1 if q>0 else .2); kite(c,1600,330-up,1.0,t,S.st(t,[(0,'shy'),('blow+1','surprised'),('blow+2','laugh')]),0,big=1.,rot=sin(t*2)*3,look=(-.3,.4),tail=(0,.55),wag=.5)
        puffat(c,S,t,640,560,1.05+inf*.7,'surprised' if 0<q else 'happy',look=(.8,0),arms='up'); 
        if q>.7:
            for i in range(14): k=(t*1.7+i/14)%1; y=560+(h01(i,3)-.5)*420*k; c.drawLine(800+k*1100,y,800+k*1100+130,y+(h01(i,3)-.5)*50,K(0xFFFFFF,9,round(.8*(1-k),1)))
        for i in range(3): duck(c,1250+i*330,790-up+sin(t*3+i)*10,.9,t+i,1)
        c.restore(); c.restore()
    XH.clear(); iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; la=T('land'); XH['mayor']=tinyhat
    if t<la:
        k=t/la; cam(c,S.tr(t,[(0,(960,560,1.02)),(0,(960,540,.9),5),('L1-.2',(960,300,1.5),.8),('L2-.1',(620,700,1.45),.8),('L2+3',(960,540,.88),2.5)])); sky(c,'sunset'); sky(c,'night',ease((k-.2)/.7)); wld(c,.08); glow(c,1560,190,250,0xFFF3C4,.5*k); c.drawCircle(1560,190,66,F(0xFFF3C4,round(.3+.7*k,1))); c.restore()
        lay(c,'cg2',.2,lerp(150,-500,ease(k*1.2)),dx=-t*30,a=round(max(.01,.85-k*1.3),2)); lay(c,'hnight',.35,lerp(900,120,ease((k-.15)/.6)),dx=-t*40); 
        yy=lerp(1500,330,ease((k-.3)/.65)); 
        if yy<1200: lay(c,'tnight',.6,yy,TW,dx=-t*70)
        wld(c); c.saveLayer(None,DUSK if k<.45 else NIGHT); seats(c,S,t,960,890,248,960,300,emo=dict(ann=[(0,'happy'),('L2','happy')],mayor=[(0,'scared'),('L0+3','happy')],bob=[(0,'laugh')],toby=[(0,'laugh')],mina=[(0,'laugh')])); kite(c,960,300+sin(t*1.3)*10,1.05,t,S.st(t,[(0,'laugh'),('L0','happy'),('L1','surprised'),('L2+1','happy')]),S.talk('kite',t),big=1.,rot=sin(t*.9)*5,look=(0,.8) if t>T('L1') else (.4,0),tail=(0,.6),wag=.5)
        puffat(c,S,t,40+sin(t)*20,560,.95,'happy',look=(.7,0),arms='up'); [duck(c,(345,836,1580)[i],690+sin(t*3+i)*14,.8,t+i,1) for i in range(3)]; c.restore(); c.restore(); lay(c,'cn' if k>.4 else 'cg',.9,lerp(520,1050,k),dx=-t*160,a=.6)
        for i in range(8): kk=(t*.6+i/8)%1; y=h01(i,9)*H; c.drawLine(kk*W*1.3-200,y,kk*W*1.3-20,y+8,K(0xFFFFFF,5,round(.4*sin(kk*pi),1)))
    else:
        q=t-la; d=ease(q/2.6); cam(c,S.tr(t,[(la,(1700,440,.95)),(la,(1700,560,1.),2.6),('L3-.1',(1950,740,1.6),.5),('L4-.1',(1560,620,1.4),.5),('L5-.1',(1440,680,1.7),.5)]),ww=TW); sky(c,'night'); lay(c,'hnight',.45,30); wld(c); c.drawImage(IM('tnight'),0,0,LIN); c.saveLayer(None,NIGHT); fountain(c,1700,860,water=1.,t=t); sm=ease((t-T('L3')+.6)/.8)
        if t<T('L3')-.3: seats(c,S,t,1700,lerp(300,940,d),240,1700,lerp(-300,340,d),k=1-d); kite(c,1700,lerp(-300,340,d),1.05,t,'surprised' if d<.9 else 'laugh',0,big=1.,rot=sin(t*3)*6*(1-d),look=(0,.8),tail=(0,.6),wag=.5)
        else:
            for i,x in enumerate((1000,1180,2560,2690)): umb(c,x,945,.8,UM[i],False,2,(18,-14,12,-20)[i])
            chairgus(c,S,t,2250,985,1.,'happy',face=-1) if 0 else A(c,S,t,'gus',2430,980,1.1,face=-1,pose='hold',emo='happy',hold=lambda c,h:bowl(c,h,t))
            char(c,'mayor',2030,985,1.12,-1,t,pose='hug',emo='laugh' if t>T('E3') else 'closed',talk=S.talk('mayor',t),lean=S.tr(t,[('L3-.3',0),('L3-.1',74,.5),('E3+.4',74),('E3+.4',0,.5)]),shadow=False)
            A(c,S,t,'bob',2270,990,1.08,face=-1,pose='up',emo='laugh'); A(c,S,t,'mina',1230,985,1.12,face=1,pose='up',emo='laugh'); A(c,S,t,'toby',1090,990,1.12,face=1,pose='tum',emo='happy'); A(c,S,t,'ann',1400,985,1.12,face=1,pose=[(0,'open'),('L5','tum'),('E5','hug')],emo='happy',look=(.6,-.3)); kite(c,1650,640+sin(t*3)*14,.95,t,S.st(t,[(0,'laugh'),('L5','happy'),('E5','laugh')]),S.talk('kite',t),big=.35,rot=sin(t*2)*6,look=(-.6,.2),tail=(.4,.4)); puffat(c,S,t,1500,300,.7,'laugh',arms='up'); hearts(c,1560,620,t-T('E5'),9) if t>T('E5') else None
        [duck(c,1500+i*150,1040,1.05,t+i,1) for i in range(3)]; c.restore(); c.restore()
    XH.clear(); iris(c,t,S.dur)
FLY=[(500,260,.42),(900,170,.36),(1250,300,.46),(1900,210,.4),(2300,150,.34),(2650,280,.44)]
def minik(c,x,y,s,t,i):
    c.save(); c.translate(x+sin(t*1.1+i)*24,y+sin(t*1.6+i*2)*18); c.rotate(14+sin(t*1.4+i)*12); c.scale(s,s); D=[(0,-150),(112,-22),(0,150),(-112,-22)]
    for a in range(4): c.drawPath(poly([D[a],D[(a+1)%4],(0,-22)]),F(PC[(i+a*(1+i%3))%8]))
    c.drawPath(poly(D),K(OL,9)); p=path(('M',0,150),('C',-60+sin(t*3+i)*30,220,60,280,-30+sin(t*3+i)*50,360)); c.drawPath(p,K(OL,9)); bow(c,-10,260,1.1,PC[(i+3)%8]); c.restore()
def s10(c,S,t):
    T=S.T; hi,sp,cl=T('hill'),T('splash'),T('close')
    if t<hi:
        cam(c,S.tr(t,[(0,(1700,430,1.25)),(0,(1500,600,1.25),4)]),ww=CW); wld(c); c.drawImage(IM('attic'),0,0,LIN); trunk(c,1440,945,1,t,0,False); trunk(c,1440,945,1,t,0,True); [spider(c,x,y,1.,t,60,True,col=(0x6A5A9A,0x8A5A7A,0x5A7A9A)[i%3]) for i,(x,y) in enumerate(((1300,520),(1440,640),(1580,540),(1180,680),(1720,690)))]; notes(c,1440,620,t,6); c.restore(); iris(c,t,S.dur); return
    ev=t>cl-.02; cam(c,S.tr(t,[(hi,(1500,460,.98)),(hi,(1500,520,1.),3),('L2-.1',(1130,650,1.5),.5),('L3-.1',(1640,640,1.5),.5),('L4-.1',(2020,380,1.6),.5),('E4+.2',(1760,560,1.2),.8),('L5-.1',(2230,740,1.6),.5),('splash',(2270,680,1.5),.3),('close',(1650,560,1.3),0),('close',(1700,440,1.),7)]),ww=CW); hbase(c,S,t,ev); 
    if ev: c.saveLayer(None,DUSK)
    for i,(x,y,s) in enumerate(FLY): minik(c,x,y,s*1.3,t,i)
    flock(c,t); dn=ease((t-T('L4'))/2.2) if not ev else 0
    if not ev:
        for n,x,f,i in(('mayor',1130,1,0),('bob',880,1,1),('rosa',2890,-1,5),('lee',2720,-1,4)): string(c,(x+60*f,800),(FLY[i][0],FLY[i][1]+40),60); A(c,S,t,n,x,985,1.1,face=f,pose='reach' if n!='mayor' else [(0,'reach'),('L2','pointup'),('E2','reach')],emo=[(0,'laugh'),('L2','happy')] if n!='mayor' else 'happy',look=(.4,-.6))
        kx,ky=lerp(2020,1830,dn)+sin(t*1.2)*30*(1-dn),lerp(300,760,dn); string(c,(1735,790),(kx,ky+50),50*(1-dn)); A(c,S,t,'ann',1640,980,1.12,face=1,pose=[(0,'reach'),('L3','open'),('L4+1.6','hug')],emo=[(0,'happy'),('L4','laugh')],look=(.5,-.5)); kite(c,kx,ky,.85,t,S.st(t,[(0,'laugh'),('L3','happy'),('L4','laugh')]),S.talk('kite',t),rot=12*(1-dn)+6*sin(t*2),big=.35,look=(-.4,.4))
        q=t-sp-.35; di=1 if q>0 else 0; chairgus(c,S,t,2250,990,1.1,S.st(t,[(0,'happy'),('L5','laugh'),('splash+.3','surprised'),('L6+.8','laugh')]),duckin=di)
        if -.35<=q<0: duck(c,2348,lerp(-100,770,(q+.35)/.35),1.,t,1,talk=1)
        if 0<q<1.: [c.drawCircle(2350+cos(i*.52)*q*330,740-abs(sin(i*.52))*q*330+q*q*420,14*(1-q)+3,F(0xF08A3C)) for i in range(13)]
        A(c,S,t,'mina',[(0,1500),('L5-.5',2055,1.6)],1000,1.1,face=1,pose=[(0,'up'),('L5','idle'),('splash+.4','face')],emo=[(0,'laugh'),('splash+.3','surprised'),('L6','laugh')]); A(c,S,t,'toby',[(0,1370),('L5-.5',2545,2.4)],1005,1.1,face=[(0,1),('L5',-1)],pose=[(0,'up'),('L5','idle'),('splash+.4','face')],emo=[(0,'laugh'),('splash+.3','surprised'),('L6','laugh')])
        puffat(c,S,t,1580,430,.7,'laugh',arms='up')
    else:
        q=t-cl; kite(c,1960+sin(t)*20,330+sin(t*1.4)*14,.95,t,'happy' if q<6 else 'laugh',0,rot=10+6*sin(t*1.3),big=.35,look=(-.4,.5)); string(c,(1730,790),(1960+sin(t)*20,380),60); A(c,S,t,'ann',1640,980,1.12,face=1,pose='reach',emo='happy',look=(.5,-.6)); A(c,S,t,'mina',1440,985,1.12,face=1,pose=[(0,'idle'),('close+5','wave')],emo='happy',look=(.5,-.6)); A(c,S,t,'toby',1290,990,1.12,face=1,pose=[(0,'idle'),('close+6','up')],emo='happy',look=(.5,-.6)); puffat(c,S,t,1560,520,.75,'happy'); duck(c,2080,1000,1.2,t,-1); c.restore()
    c.restore(); leaves(c,t); iris(c,t,S.dur)
def s11(c,S,t):
    T=S.T; cr=T('cred'); cam(c,(1500,540,1.),ww=CW); hbase(c,S,t); [minik(c,x,y+(330 if VERT else 260),s*1.1,t,i) for i,(x,y,s) in enumerate(FLY)]; L=[('bob',-800),('lee',-650),('gus',-490),('mina',-330),('toby',-170),('ann',170),('mayor',360),('rosa',560)]
    for i,(n,x) in enumerate(L): k=back(clamp((t-.3-i*.1)/.5)); char(c,n,CAM[0]+x,985+(1-k)*500,1.12,1 if x<100 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0)
    [duck(c,CAM[0]+680+i*90,1000,1.1,t+i,-1,talk=abs(sin(t*7+i))) for i in range(2)]; kite(c,CAM[0]+0,690+sin(t*2)*20,.95,t,'laugh',.4*abs(sin(t*5)),rot=sin(t*1.5)*10,big=.3,tail=(-.3,.6)); c.restore(); puff(c,170,430+sin(t*2)*30,.7,t,'laugh',.4,face=1,arms='up')
    if t<cr: title(c,t-.4,ENDT[0],300,210,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],200,92,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,300,52,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,295,52,0xFFFFFF,1,14)
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
