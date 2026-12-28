from scenes import *
import scenes as _s
FW=2600; PWD=1920; HX=1500
PC=(0xF2668B,0xFFC928,0x5FB0D8,0x7CC36A,0x9A7BE8,0xF08A3C); DG=0x74C49A
KN={'en':'KNOCK KNOCK','hi':'ठक ठक','pa':'ਠੱਕ ਠੱਕ'}[CL]; ACH={'en':'ACHOO!','hi':'आछूँ!','pa':'ਆਛੂੰ!'}[CL]; BAA={'en':'BAA!','hi':'में में!','pa':'ਮੈਂ ਮੈਂ!'}[CL]; BOI={'en':'BOING!','hi':'बोइंग!','pa':'ਬੋਇੰਗ!'}[CL]
# ------------------------------------------------ Dumple the dragon
def flower(c,x,y,r,col): [c.drawCircle(x+r*cos(q*1.257),y+r*sin(q*1.257),r*.75,F(col)) for q in range(5)]; c.drawCircle(x,y,r*.6,F(0xF08A3C if col!=0xF08A3C else 0xFFF3B0))
def tree(c,x,y,s,t=0,snow=0,col=0x4E9A66):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(sin(t*1.3+x)*2); rr(c,-9,-70,18,74,4,0x9A6A48,4); [circ(c,a,b,r,col,4) for a,b,r in((-26,-78,28),(26,-78,28),(0,-108,34))]; [c.drawCircle(a,b,r,F(col)) for a,b,r in((-24,-80,24),(24,-80,24),(0,-92,30))]
    if snow: [c.drawOval(skia.Rect.MakeLTRB(a-24,b-12,a+24,b+8),F(0xFFFFFF)) for a,b in((0,-136),(-32,-98),(32,-98))]
    c.restore()
def dhead(c,t,emo='happy',talk=0.,look=(.4,0),col=DG,cheek=0.,tash=0.,seed=5):
    """origin: middle of the head, facing right"""
    lt=mix(col,0xFFFFFF,.42); dk=mix(col,0x1E5A5A,.35)
    for a,r in((-52,-18),(34,12)): c.save(); c.translate(a,-84); c.rotate(r); shp(c,path(('M',-15,6),('C',-18,-30,-6,-52,8,-60),('C',10,-36,16,-20,15,6),close=True),0xFFF0CC,5); c.restore()
    c.save(); c.translate(-104,-26); c.rotate(-24+sin(t*2.2)*7); shp(c,path(('M',16,-16),('C',-20,-44,-66,-34,-78,-4),('C',-50,6,-20,18,14,18),close=True),dk,5); c.restore()
    ell(c,0,0,124,106,col,6)
    for a,b in((-70,30),(-84,8),(-58,54)): c.drawCircle(a,b,7,F(dk,.6))
    ell(c,54,40,94,(60+14*cheek),lt,5)
    if cheek>0: [ell(c,54+d*72,46,34*cheek,32*cheek,lt,4) for d in(-1,1)]
    for q in(26,84): c.drawOval(skia.Rect.MakeLTRB(q-7,12,q+7,23),F(OL,.75))
    for q in(-22,122): c.drawOval(skia.Rect.MakeLTRB(q-17,22,q+17,42),F(0xFF7FA0,.45))
    eyes(c,24,-40,40,22,27,emo,t,seed,look,ic=0x3A2A5A,brow=dk,bw=9)
    if cheek>.5 and talk<.05: c.drawPath(path(('M',42,56),('Q',54,50,66,56)),K(OL,6))
    else: mouth(c,54,52,27,talk,emo,teeth=False)
    if tash>0:
        c.save(); c.translate(54,34); c.scale(tash,tash); [shp(c,path(('M',0,-8),('C',d*30,-26,d*74,-14,d*96,22),('C',d*110,36,d*134,20,d*122,2),('C',d*150,34,d*110,66,d*78,46),('C',d*50,34,d*20,32,0,12),close=True),0x4A2E5A,5) for d in(-1,1)]; c.restore()
    for i in range(7): a=-40+i*13; c.drawPath(path(('M',a,-98),('Q',a+sin(t*2+i)*5,-122,a+(i-3)*5+sin(t*2+i)*7,-134-8*(i%2))),K(0x4FA65B,9))
    flower(c,-26,-140+sin(t*2)*2,9,0xFFFFFF); flower(c,30,-134+sin(t*2+1)*2,8,0xFFD84A)
def bowtie(c,x,y,s=1.,r=0): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); [shp(c,path(('M',0,0),('L',d*46,-26),('Q',d*56,0,d*46,26),close=True),0xE5484D,5) for d in(-1,1)]; [c.drawCircle(d*30,b,5,F(0xFFFFFF)) for d in(-1,1) for b in(-9,9)]; circ(c,0,0,13,0xC2333C,5); c.restore()
def cupof(c,h): c.save(); c.translate(h[0]+4,h[1]-18); [c.drawCircle(-6+i*10,-30-i*8,6-i,F(0xFFFFFF,.5)) for i in range(3)]; rr(c,-20,-20,40,34,10,0xFFFFFF,4); c.drawPath(path(('M',20,-10),('Q',36,-6,20,6)),K(OL,5)); c.drawCircle(0,-3,6,F(0xF2668B)); c.restore()
def mjar(c,h,s=1.): c.save(); c.translate(h[0]+4,h[1]+6); c.scale(s,s); rr(c,-24,-58,48,56,10,0xF7962E,5); rr(c,-26,-72,52,18,5,0xF2668B,4); rr(c,-16,-44,32,26,3,0xFFF6E0,2); c.drawCircle(0,-31,8,F(0xF08A3C)); c.restore()
DP={'idle':((70,96),(-30,110)),'hold':((112,34),(170,40)),'shy':((62,62),(128,66)),'up':((96,-120),(-90,-110)),'wave':((120,-90),(-30,110)),'knock':((150,-46),(-30,110)),'reach':((160,-10),(210,0)),'point':((168,-20),(-30,110)),'cup':((104,-30),(-20,100)),'hug':((120,20),(190,30)),'dance':((0,0),(0,0))}
def dragon(c,x,y,s,t,emo='happy',talk=0.,face=1,pose='idle',walk=None,sit=0.,fat=1.,col=DG,cheek=0.,look=(.4,0),hold=None,shadow=True,lean=0,bob=0,back=None,tash=0,head=0):
    dk=mix(col,0x1E5A5A,.32); cr=0xFFF2CF
    if shadow: c.drawOval(skia.Rect.MakeLTRB(x-250*s,y-16*s,x+190*s,y+20*s),F(0x1A1030,.22))
    st=walk if walk is not None else 0; up=lambda q:max(0,sin(st+q))*34 if walk is not None else 0
    c.save(); c.translate(x,y-bob); c.scale(s*face,s); c.rotate(lean); D=70*sit; br=sin(t*1.8)*4
    w=sin(t*1.7)*10
    shp(c,path(('M',-70,-210+D),('C',-190,-160+D,-250,-60,-346,-70+w),('Q',-398,-84+w,-404,-150+w),('C',-440,-60+w,-380,6,-260,2),('C',-180,2,-120,-14,-60,-34),close=True),col,6); shp(c,path(('M',-404,-146+w),('C',-450,-170+w,-440,-220+w,-404,-238+w),('C',-376,-210+w,-370,-170+w,-404,-146+w),close=True),0x4FA65B,5)
    [flower(c,a,b,9,cc) for a,b,cc in((-200,-82,0xFFFFFF),(-286,-52,0xF2668B))]
    c.save(); c.translate(-104,-318+D); c.rotate(-14+sin(t*2.6)*8); shp(c,path(('M',10,20),('C',-30,-70,-90,-110,-150,-104),('C',-136,-80,-140,-62,-150,-46),('C',-122,-44,-116,-24,-122,-4),('C',-90,-10,-50,20,0,50),close=True),0xF2B45C,5); c.restore()
    def leg(q,i):
        cc=col if i else dk; u=up(i*pi)
        if sit>.5: ell(c,q+70,-44,84,46,cc,6); ell(c,q+142,-52,34,52,cc,6); [ell(c,q+150,-84+k*30,13,12,0xFFF0CC,4) for k in range(3)]
        else: ell(c,q,-74-u,62,72,cc,6); ell(c,q+22,-24-u,78,28,cc,6); [ell(c,q+58+k*20-10,-18-u+k*3,14,12,0xFFF0CC,4) for k in range(3)]
    def arm(sx,sy,h,far):
        cc=dk if far else col; hx,hy=sx+h[0],sy+h[1]; limbq(c,(sx,sy),((sx+hx)/2-10,(sy+hy)/2+34),(hx,hy),42,cc,12); circ(c,hx,hy,27,cc,6); [c.drawCircle(hx+14*cos(a),hy+14*sin(a),6,F(0xFFF0CC)) for a in(-.6,.1,.8)]; return hx,hy
    hn,hf=DP[pose] if not isinstance(pose,tuple) else pose
    if pose=='wave': hn=(hn[0]+sin(t*9)*20,hn[1])
    if pose=='up': hn,hf=(hn[0],hn[1]+sin(t*8)*10),(hf[0],hf[1]-sin(t*8)*10)
    if pose=='dance': hn,hf=(104,-20+80*sin(t*7)),(-104,-20-80*sin(t*7))
    if pose=='knock': hn=(hn[0]+22*max(0,sin(t*13)),hn[1])
    leg(-58,0); arm(-74*fat,-300+D,hf,True)
    c.save(); c.translate(0,D); 
    for i,(a,b,r) in enumerate(((-96,-372,30),(-138,-322,32),(-160,-262,32),(-166,-200,30))): circ(c,a*fat,b,r,0x5FB565,5)
    tree(c,-128*fat,-372,.92,t)
    ell(c,0,-212,(166+br)*fat,206,col,6); c.save(); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(-(163+br)*fat,-415,(163+br)*fat,-9)); c.clipPath(p,True); ell(c,48*fat,-186,122*fat,176,cr,4); [c.drawPath(path(('M',-60*fat,-300+k*52),('Q',48*fat,-274+k*52,170*fat,-306+k*52)),K(mix(cr,0xC9A060,.45),4)) for k in range(5)]
    for i,(a,b,r) in enumerate(((-126,-352,30),(-154,-300,30),(-168,-240,30),(-168,-180,26))): c.drawCircle(a*fat,b,r-3,F(0x5FB565))
    c.restore(); [flower(c,a*fat,b,8,cc) for a,b,cc in((-112,-386,0xFFFFFF),(-150,-318,0xFFD84A),(-172,-250,0xF2668B),(-160,-196,0xFFFFFF))]
    if back: back(c)
    c.restore(); leg(56,1)
    c.save(); c.translate(34,-476+D+sin(t*2.1)*3); c.rotate(sin(t*1.3)*2+head+sin(t*8)*2*min(1,talk*2)); dhead(c,t,emo,talk,look,col,cheek,tash); c.restore(); bowtie(c,54,-372+D,.9,-4)
    h=arm(74*fat,-304+D,hn,False)
    if hold: hold(c,h)
    c.restore()
def hsurf(x): q=(x+60)/(560 if x<-60 else 545); return -470*math.sqrt(max(0,1-q*q))
TR=((-420,.9),(-300,1.15),(-190,.8),(120,1.1),(230,.85),(330,.7))
def hill(c,x,y,s,t,face=-1,g=1.,snow=0.,emo='closed',talk=0.,look=(.4,0),col=DG,tash=0.,rk=None,sy=1.,zz=False):
    """Dumple curled up as Sleepy Hill. g: how much has grown on him"""
    b=1+.014*sin(t*1.5); gr=mix(col,0x86CC6A,g); c.save(); c.translate(x,y); c.drawOval(skia.Rect.MakeLTRB(-880*s,-22,760*s,34),F(0x1A1030,.16)); c.scale(s*face,s*b*sy)
    shp(c,path(('M',-460,-190),('C',-620,-120,-720,-20,-850,-50),('Q',-900,-64,-906,-120),('C',-960,-40,-900,26,-760,24),('L',-440,20),close=True),mix(col,0x86CC6A,g*.6),7); shp(c,path(('M',-906,-118),('C',-950,-140,-944,-190,-906,-206),('C',-878,-180,-872,-142,-906,-118),close=True),0x4FA65B,5)
    if rk: rk(c)
    if g>0: [tree(c,a,hsurf(a)+12,k*1.15*back(clamp(g*2.2-.9-i*.1)),t,snow) for i,(a,k) in enumerate(TR) if g*2.2-.9-i*.1>.02]
    p=path(('M',-624,16),('C',-590,-280,-330,-472,-50,-472),('C',240,-472,440,-320,500,16),close=True); shp(c,p,gr,7); c.save(); c.clipPath(p,True)
    c.drawPath(path(('M',-640,40),('C',-520,-150,-200,-120,60,-60),('C',240,-30,420,-60,520,40),close=True),F(mix(gr,0x3F8A4A,.22)))
    if g<1: ell(c,150,30,330,150,mix(0xFFF2CF,gr,g),0)
    if g>.5: c.drawPath(path(('M',-60,40),('C',10,-90,-170,-130,-90,-230),('C',-40,-300,40,-330,-10,-480)),K(0xF3DFA8,20,round(min(1,g*2-1),1)))
    for i in range(46):
        a=-560+1010*h01(77,i); d=-(20+h01(78,i)*400); 
        if d<hsurf(a)+26 or h01(79,i)>g: continue
        if i%2: flower(c,a,d,9,(0xFFFFFF,0xFFD84A,0xF2A0C0,0x9A7BE8)[i%4])
        else: [c.drawLine(a,d,a+q,d-20,K(0x5FA84E,5)) for q in(-8,0,8)]
    if snow>0: c.translate(0,120); c.drawPath(path(('M',-660,-60),('L',-660,-700),('L',510,-700),('L',510,-90),('Q',430,-150,360,-110),('Q',280,-190,190,-140),('Q',90,-220,-20,-160),('Q',-120,-210,-230,-150),('Q',-340,-190,-430,-110),('Q',-560,-150,-660,-60),close=True),F(0xFFFFFF,round(snow,2))) 
    c.restore(); c.drawPath(p,K(OL,7)); 
    c.save(); c.translate(-120,-250); c.scale(1.25,1.); shp(c,path(('M',90,40),('C',40,-50,-40,-70,-130,-50),('C',-110,-30,-116,-10,-128,10),('C',-90,8,-80,28,-88,50),('C',-40,40,20,60,80,80),close=True),mix(0xF2B45C,gr,.35*g),5); c.restore()
    ell(c,300,-16,104,42,mix(col,0x86CC6A,g*.35),6); [ell(c,360+k*26,-6+k*3,18,16,0xFFF0CC,4) for k in range(3)]
    bowtie(c,476,-74,1.15,-16)
    c.save(); c.translate(610,-126); c.scale(1.28,1.28/sy); c.rotate(2+sin(t*1.5)*1.2); dhead(c,t,emo,talk,look,mix(col,0x86CC6A,g*.2),0,tash); c.restore(); c.restore()
    if zz: [text(c,'z',x+face*(700+k*70)*s,y-(330+k*190)*s,int(40+k*50),0xFFFFFF,9,0x5A4A8A) for k in((t*.3)%1,(t*.3+.5)%1)]
def rock(c,x,y,r,a,riders=0,t=0):
    c.save(); c.translate(x,y-r); c.save(); c.rotate(a); p=poly([(cos(k*pi/7)*r*(.96+.07*h01(k,8)),sin(k*pi/7)*r*(.96+.07*h01(k,9))) for k in range(14)]); shp(c,p,0xB9AFC4,7); c.save(); c.clipPath(p,True); c.drawCircle(-r*.2,-r*.2,r*.86,F(0xCFC6D8)); [c.drawOval(skia.Rect.MakeLTRB(r*a_-r*q,r*b-r*q*.7,r*a_+r*q,r*b+r*q*.7),F(cc)) for a_,b,q,cc in((-.5,-.3,.2,0xB9AFC4),(.3,.4,.24,0xA79CB4),(.4,-.5,.16,0xA79CB4),(-.2,.6,.18,0xA79CB4),(-.95,.3,.34,0x7CC36A),(.2,-1.,.36,0x7CC36A))]; c.restore(); c.drawPath(p,K(OL,7)); c.restore()
    for i in range(riders): duck(c,(i-(riders-1)/2)*80,-math.sqrt(max(1,r*r-((i-1)*80)**2))+6-abs(sin(t*9+i))*10,1.05,t+i,-1 if riders else 1,walk=t*22+i,talk=abs(sin(t*8+i)))
    c.restore()
def dhat(c,x,y,kind,s=1.,k=1.):
    """the mayor's picture signs: no dragons / dragons welcome"""
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,0,0,-190,K(OL,30)); c.drawLine(0,0,0,-190,K(0xB07A4E,18)); rr(c,-170,-450,340,290,18,0xFFF6E0,8); c.drawRoundRect(skia.Rect.MakeXYWH(-154,-434,308,258),10,10,K(0xE5484D if kind=='no' else 0x4E9A86,8))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-170,-450,340*k,290)); c.save(); c.translate(-14,-286); c.scale(.72,.72); dhead(c,.7,'happy' if kind!='no' else 'angry',.4 if kind=='no' else 0,(.2,0)); c.restore()
    if kind=='no': c.drawCircle(0,-305,112,K(0xE5484D,22)); c.drawLine(-78,-226,78,-384,K(0xE5484D,22))
    else: [heart(c,a,b,z) for a,b,z in((-112,-380,1.6),(116,-390,1.9),(124,-240,1.4),(-122,-220,1.4))]
    c.restore(); c.restore()
def sheep(c,x,y,s,t,face=1,emo='happy',look=(.3,0),seed=0):
    c.save(); c.translate(x,y+2*sin(t*3+seed)); c.scale(s*face,s)
    for q in(-34,-12,16,38): c.drawLine(q,-34,q,-2,K(OL,13))
    for a,b,r in((-46,-66,34),(-14,-88,40),(24,-84,38),(46,-58,30),(0,-52,46)): c.drawCircle(a,b,r+5,F(OL))
    for a,b,r in((-46,-66,34),(-14,-88,40),(24,-84,38),(46,-58,30),(0,-52,46)): c.drawCircle(a,b,r,F(0xFFFDF6))
    ell(c,66,-90,30,35,0x4A3A4F,5); 
    for d in(-1,1): ell(c,66+d*32,-104,14,8,0x4A3A4F,4)
    circ(c,60,-122,15,0xFFFDF6,0); circ(c,76,-120,13,0xFFFDF6,0); eyes(c,70,-92,11,9,11,emo,t,seed+1,look,bw=0); mouth(c,70,-72,8,.0,'happy'); c.restore()
# ------------------------------------------------ new places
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
def field(c,tw=True):
    c.drawRect(skia.Rect.MakeLTRB(0,700,FW,2600),F(0x93D574)); c.drawLine(0,700,FW,700,K(OL,5))
    if tw: c.save(); c.clipRect(skia.Rect.MakeLTRB(0,300,760,703)); c.translate(0,524); c.scale(.22,.22); c.drawImage(_im('tday'),0,0,LIN); c.restore(); c.drawLine(0,700,FW,700,K(OL,5))
    c.drawPath(path(('M',560,702),('C',700,760,520,860,300,900),('C',100,940,60,1000,40,1300),('L',300,1300),('C',330,1010,420,960,560,900),('C',760,820,760,740,620,702),close=True),F(0xE8CD94))
    c.drawPath(path(('M',0,860),('Q',900,830,1700,880),('Q',2200,900,FW,850),('L',FW,2600),('L',0,2600),close=True),F(0x86CC66,.55))
    for i in range(190):
        a,b=h01(61,i)*FW,722+h01(62,i)*350
        for d in(-8,2,12): c.drawLine(a,b,a+d,b-18-6*h01(i),K(0x62AE50,4))
        if i%4==0: flower(c,a,b-24,7,(0xFFFFFF,0xFFD84A,0xF2A0C0)[i%3])
    for x,z in((940,.7),(1010,.5),(2380,.9),(2480,.7),(2300,.55)): tree(c,x,706,z)
def patch(c):
    ell(c,HX,915,700,112,0xD9C489,5,0x9A8A54); c.drawOval(skia.Rect.MakeLTRB(HX-610,836,HX+610,986),F(0xCDB676)); [c.drawPath(path(('M',HX-560+i*76,890+(i*37)%70),("Q",HX-540+i*76,878+(i*37)%70,HX-516+i*76,892+(i*37)%70)),K(0xA89458,4)) for i in range(15)]
_im=_s.IM
def tint(f,w,col):
    def g(c): f(c); mulA(c,w,max(H,1080),col)
    return surf(w,max(H,1080),g,True)
@lc(None)
def IM2(k):
    if k=='tdawn': return townimg(lit=True,tint=0xC8B4DC)
    if k=='porch': return surf(PWD,max(H,1080),porch,True)
    if k=='porchdawn': return tint(porch,PWD,0xD0BCE4)
    if k=='field': return surf(FW,max(H,1080),field,True)
    if k=='fieldold': return surf(FW,max(H,1080),lambda c:field(c,False),True)
    if k=='fieldeve': return tint(field,FW,0xF4C0B8)
    if k=='fieldnight': return tint(field,FW,0x6A74B8)
    if k=='plain': return hills(2400,(0x9BD594,0x7FC47F),3,740,True)
    if k=='pond': return surf(FW,max(H,1080),pond,True)
    return _im(k)
_s.IM=IM2; IM=IM2
def pond(c):
    c.drawRect(skia.Rect.MakeLTRB(0,740,FW,2600),F(0x8CD06F)); c.drawLine(0,740,FW,740,K(OL,5)); [tree(c,x,752,z) for x,z in((160,1.3),(420,1.),(2150,1.2),(2420,1.4),(1880,.8))]; ell(c,1300,960,1000,150,0xD9C489,6); ell(c,1300,955,960,132,0x6FC4EE,5)
    for x in(420,470,520,2060,2110): c.drawLine(x,960,x+10,830,K(0x4FA65B,9)); rr(c,x,800,22,60,11,0x8A5A3A,4)
def puffat(c,S,t,x,y,s=.75,emo='happy',**k): puff(c,x,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('puff',t),**k)
def D_(c,S,t,x,y,s=1.,emo='happy',pose='idle',face=1,**k):
    X=S.tr(t,x) if isinstance(x,list) else x; v=(S.tr(t+.02,x)-X)/.02 if isinstance(x,list) else 0; f=S.st(t,face) if isinstance(face,list) else face; w=k.pop('walk',None)
    if abs(v)>20: f=1 if v>0 else -1; w=X/(46*s)
    dragon(c,X,y,s,t,S.st(t,emo) if isinstance(emo,list) else emo,S.talk('drag',t),f,S.st(t,pose) if isinstance(pose,list) else pose,walk=w,**k); return X
def fbase(c,S,t,im='field',sk='day',pa=True):
    sky(c,sk); 
    if sk!='night': wld(c,.12); sun(c,1500,170 if sk=='day' else 330); c.restore()
    lay(c,'cw' if sk!='night' else 'cn',.25,-60 if sk!='night' else -200,dx=-t*12,a=.9 if sk=='day' else .6); wld(c); c.drawImage(IM(im),0,0,LIN)
    if pa: c.save(); (c.saveLayer(None,DUSK if sk!='night' else NIGHT) if sk!='day' else None); patch(c); c.restore() if sk!='day' else None; c.restore()
def tday(c,S,t,im='tday',sk='day'):
    sky(c,sk); wld(c,.12); sun(c,1380,150); c.restore(); lay(c,'cw',.25,-40,dx=-t*12,a=.9 if sk=='day' else .5); lay(c,'plain',.4,20); wld(c); c.drawImage(IM(im),0,0,LIN)
def pbase(c,S,t,wall,door,op,inside=None,dawn=False):
    sky(c,'dawn' if dawn else 'day'); lay(c,'cw',.25,-40,dx=-t*12,a=.7); wld(c); c.drawImage(IM('porchdawn' if dawn else 'porch'),0,0,LIN); c.saveLayer(None,DAWN) if dawn else c.save(); housefront(c,wall,door,t,op,inside)
DAWN=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffE6D6F0,skia.BlendMode.kModulate))
def knk(c,x,y,q):
    if 0<q<1.9: ltitle(c,KN,x,y,84,0xFFE066,back(q/.3),22,-7+3*sin(q*22)*(q<1.2))
def indoor(fn):
    def f(c): c.save(); c.clipRect(skia.Rect.MakeLTRB(499,361,741,1000)); fn(); c.restore()
    return f
WA=(0xBFE0D8,0xE0563C); WM=(0xD9C8EE,0x7A3FA0); WR=(0xF7DDB4,0x4E9A86)
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; kn,do,ti=map(T,('knock','door','title')); hj=lambda c,h:mjar(c,h,1.25)
    if t<kn-.5:
        q=T('L1')-.3; x=S.tr(t,[(0,300),(0,1200,kn)],lin=True); cam(c,S.tr(t,[(0,(1000,520,1.)),(0,(1000,560,1.12),5)]) if t<q else (x+40,870,2.),4*max(0,sin(t*5.2))*(t>1),t,ww=TW); tday(c,S,t,'tdawn','dawn'); c.saveLayer(None,DAWN)
        x=S.tr(t,[(0,300),(0,1200,kn)],lin=True); dragon(c,x,1000 if t<q else 985,1.02,t,'shy',0,1,'shy',walk=t*5.2,cheek=1,bob=6*abs(sin(t*5.2)),look=(.6,.2)); 
        for i in range(3): sheep(c,x-520-i*150,1010+(i%2)*14,.95,t,1,'happy',(.6,0),i)
        c.restore(); c.restore()
    elif t<ti:
        op=ease((t-do)/.6)*(1-ease((t-T('E6')-.2)/.8)); an=lambda:char(c,'ann',620,900,1.12,1,t,pose=S.st(t,[(0,'idle'),('L4','shrug'),('E4','idle'),('L6+1.6','hold')]),emo=S.st(t,[(0,'surprised'),('L4','surprised'),('L6+2','happy')]),talk=S.talk('ann',t),look=(.6,-.6),shadow=False,hold=(lambda c,h:mjar(c,h)) if t>T('L6')+1.9 else None)
        cam(c,S.tr(t,[(0,(620,620,1.7)),('L2-.1',(700,560,1.3),1),('door',(1000,560,1.05),1.4),('L3-.1',(1190,430,1.5),.5),('L4-.1',(640,600,1.7),0),('L5-.1',(1190,420,1.7),0),('L6-.1',(980,560,1.15),.6),('L7-.1',(1050,540,1.),1)]),ww=PWD); pbase(c,S,t,*WA,op,indoor(an) if op>0 else None,True)
        D_(c,S,t,[(0,1210),('L7+.4',2300,4)],1010,1.0,face=-1,pose=[(0,'knock'),('door-.8','shy'),('L6','hold'),('L6+1.8','shy')],emo=[(0,'shy'),('L3','sad'),('L5','surprised'),('L6','happy')],cheek=1 if not S.speaking('drag',t) else .3,look=(.5,.3),hold=hj if T('L6')<=t<T('L6')+1.9 else None,bob=5*abs(sin(t*5))*(t>T('L7')+.4))
        [sheep(c,1640+i*120+(max(0,t-T('L7')-.6)*150),1030,1.,t,-1 if t<T('L7')+.5 else 1,'happy',(.3,-.2),i) for i in range(2)]; knk(c,760,425,t-kn-.1); c.restore(); c.restore()
    else:
        q=t-ti; cam(c,(960,540,1.)); sky(c,'dawn'); lay(c,'cw',.3,60,dx=q*40,a=.8); lay(c,'plain',.5,130); wld(c); c.restore(); by=H*.93 if VERT else 1060; k=max(0,1-q/.7)
        dragon(c,W/2+20,by+k*600,1.06,t,'happy' if q<4 else 'shy',0,1,'hold',cheek=.0,hold=hj,look=(.1,.2)); char(c,'mina',W/2-560 if not VERT else 170,by-10+k*600,1.25,1,t,pose='wave',emo='surprised' if q<3 else 'happy',look=(.6,-.5)); char(c,'toby',W/2+560 if not VERT else W-170,by-5+k*600,1.25,-1,t,pose='face' if q<3 else 'up',emo='surprised' if q<3 else 'happy',look=(.6,-.5))
        title(c,q-.5,TITLE[0],170,150,0xFFFFFF,.09,30); title(c,q-1.,TITLE[1],345,185,0xFFD23F,.05,36)
    iris(c,t,S.dur)
def flame(c,x,y,q,d=-1,up=0):
    """a sneeze: a warm puff with sparks"""
    if 0<q<1.3:
        for i in range(18): k=clamp(q*1.5-i*.035); r=(24+64*k)*(1-k*.4)*(1-ease((q-.7)/.6)); c.drawCircle(x+d*k*(380+60*h01(i,1)),y-up*k+(h01(i,2)-.5)*230*k,max(.1,r),F((0xFFB03A,0xFFD84A,0xFF8A4A,0xFFF0B0)[i%4],.85))
def loaf(c,x,y,br,s=1.): cc=mix(0xFFF0D2,0xD9924A,br); c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',-36,0),('L',-36,-38),('C',-58,-66,-20,-84,0,-74),('C',20,-84,58,-66,36,-38),('L',36,0),close=True),mix(cc,0x9A5A2A,.35),5); shp(c,path(('M',-28,-5),('L',-28,-38),('C',-44,-58,-16,-72,0,-64),('C',16,-72,44,-58,28,-38),('L',28,-5),close=True),cc,0); c.restore()
def s02(c,S,t):
    T=S.T; ma,ro,it,sn,bo=map(T,('mayor','rosa','itch','sneeze','bob')); hj=lambda c,h:mjar(c,h,1.25)
    if t<ma:
        cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1800,560,1.15),6)]),ww=TW); tday(c,S,t); D_(c,S,t,[(0,900),(0,2000,ma+1)],1005,1.,pose='hold',cheek=1,emo='shy',hold=lambda c,h:[mjar(c,(h[0]+a,h[1]+b),1.) for a,b in((-30,20),(24,24),(-4,-44))],bob=5*abs(sin(t*5))); [sheep(c,S.tr(t,[(0,430-i*130),(0,1530-i*130,ma+1)]),1010+(i%2)*16,1.,t,1,'happy',(.5,0),i) for i in range(4)]; c.restore()
    elif t<ro:
        op=ease((t-ma-.7)/.5); m=lambda:char(c,'mayor',618,905,1.1,1,t,cap=True,pose=S.st(t,[(0,'idle'),('L2','hips'),('E2','hips'),('L3+1','shrug')]),emo=S.st(t,[(0,'sleepy'),('L1+1','surprised'),('L2','angry'),('L3','surprised')]),talk=S.talk('mayor',t),look=(.6,-.6),shadow=False)
        cam(c,S.tr(t,[(ma,(900,560,1.05)),('L1-.1',(1160,440,1.45),.5),('L2-.1',(640,600,1.6),0),('L3-.1',(1190,430,1.6),0),('L3+3',(940,560,1.1),1.4)]),ww=PWD); pbase(c,S,t,*WM,op,indoor(m)); D_(c,S,t,1210,1010,1.,face=-1,pose=[(0,'knock'),('mayor+.9','shy'),('L3+2','hold')],emo=[(0,'shy'),('L1','sad'),('L3','shy')],cheek=0 if S.speaking('drag',t) else 1,look=(.5,.3),hold=hj if t>T('L3')+2 else None); knk(c,770,300,t-ma-.05); c.restore(); c.restore()
    elif t<bo:
        op=1; cam(c,S.tr(t,[(ro,(960,560,1.05)),('L4-.1',(1160,470,1.35),.5),('L5-.1',(700,640,1.6),0),('L6-.1',(1190,430,1.6),0),('L7-.1',(1190,410,1.9),.4),('itch',(1150,430,1.7),.4),('sneeze',(900,560,1.1),.15),('L9-.1',(740,680,1.8),.3),('L11-.1',(1180,440,1.6),0)]),14*max(0,1-abs(t-sn-.3)/.4),t,ww=PWD); pbase(c,S,t,*WR,op,None); br=ease((t-sn-.25)/.3)
        A(c,S,t,'rosa',640,985,1.14,face=1,pose=[(0,'hips'),('L5','open'),('E5','hips'),('sneeze','face'),('L10','up')],emo=[(0,'surprised'),('sneeze','scared'),('L9','sad'),('L10','laugh')],look=[(0,(.6,-.6)),('L9',(.5,.3))])
        rr(c,760,830,280,24,8,0xC9905C,6); [c.drawLine(q,854,q,1000,K(OL,20)) or c.drawLine(q,854,q,1000,K(0x8A5A3A,11)) for q in(790,1010)]; [loaf(c,812+i*58,830-70*sin(clamp((t-sn-.35-i*.08)/.6)*pi),br,.95) for i in range(4)]
        q=t-it; D_(c,S,t,1300,1010,1.,face=-1,pose=[(0,'shy'),('L6','tum' if 0 else 'idle'),('itch','up'),('sneeze','shy')],emo=[(0,'shy'),('L6','happy'),('L7','shy'),('itch','surprised'),('sneeze-.4','closed'),('sneeze+.8','surprised'),('L11','sad')],cheek=1 if not S.speaking('drag',t) and t<sn else 0,look=(.5,.3),head=(-16*ease((t-it-.6)/1.4) if t<sn else 18*(1-ease((t-sn-.3)/.5))),fat=1.06 if t<sn else 1.); flame(c,1140,540,t-sn-.05)
        if sn<t<sn+1.7: ltitle(c,ACH,1010,330,120,0xFFE066,back((t-sn)/.25),26,-8)
        c.restore(); c.restore()
    else:
        cam(c,S.tr(t,[(bo,(1500,560,1.05)),('L12-.1',(1360,680,1.5),.5),('L13-.1',(1800,520,1.35),.4)]),ww=TW); tday(c,S,t); bus(c,1300,985,t,True,.4); A(c,S,t,'bob',1500,990,1.1,face=1,pose=[(0,'wave'),('L13','shrug')],emo=[(0,'happy'),('L13+2','laugh')],look=(.6,-.6)); D_(c,S,t,1850,1008,1.,face=-1,pose='shy',emo=[(0,'shy'),('L13+2','sad')],cheek=0 if S.speaking('drag',t) else 1,look=(.5,.3)); [sheep(c,2200+i*120,1010,1.,t,-1,'happy',(.5,0),i) for i in range(3)]; c.restore()
    iris(c,t,S.dur)
def stop(c,x,y): c.drawLine(x,y,x,y-330,K(OL,20)); c.drawLine(x,y,x,y-330,K(0x4E5A6E,11)); rr(c,x-56,y-420,112,96,16,0x3F6FB5,6); rr(c,x-34,y-396,68,42,8,0xFFFFFF,4); [circ(c,x+q,y-350,8,OL,0) for q in(-18,18)]
CROWD=(('ann',1960,1),('mayor',2180,-1),('lee',2700,-1),('bob',2540,-1),('rosa',1790,1))
def s03(c,S,t):
    T=S.T; co,sh,sp,ha=map(T,('count','sheep','stop','hat')); hj=lambda c,h:mjar(c,h)
    cam(c,S.tr(t,[(0,(2100,520,1.)),(0,(2200,580,1.15),6),('L1-.1',(1960,620,1.7),.4),('L2-.1',(2180,600,1.6),.4),('count',(2250,560,1.05),.5),('L3-.1',(2620,620,1.6),.4),('L4-.1',(2790,620,1.7),.4),('L5-.1',(2350,400,1.7),.4),('sheep',(1640,760,1.4),.5),('L7-.1',(2180,600,1.6),0),('L8-.1',(2380,660,1.6),.4),('L9-.1',(1960,620,1.7),.4),('stop',(3000,740,1.35),.7),('L11-.1',(2180,590,1.8),0),('hat',(2160,740,1.25),.5)]),ww=TW); tday(c,S,t)
    fountain(c,1560,900,water=1.,t=t,front=False); sheep(c,1470,905,1.05,t,1,'happy',(.3,-.3),2) if t>sh-1 else None; fountain(c,1560,900,water=1.,t=t,back=False)
    stop(c,3230,985); [sheep(c,3110-i*120,1000,1.05,t,1,'happy',(.6,-.2),i) for i in range(3)] if t>sp-1 else None
    cnt=co<t<sh
    A(c,S,t,'ann',1960,985,1.12,face=1,pose=[(0,'hold'),('L1','open'),('count','face'),('sheep','hold'),('L9','shrug')],emo=[(0,'sad'),('count','surprised'),('L9','happy')],hold=hj if not cnt and not T('L1')<t<T('E1') and t<T('L9') else None)
    A(c,S,t,'mayor',2180,985,1.18,face=[(0,-1),('L2',1),('L7',1),('hat',-1)],pose=[(0,'hold'),('L2','pointup'),('count','think'),('sheep','hips'),('L7','point'),('L11','up'),('hat','hips')],emo=[(0,'sad'),('L2','scared'),('count','surprised'),('L7','angry'),('L9','surprised'),('L11','angry')],hold=hj if t<T('L2') else None)
    A(c,S,t,'mina',2325,990,1.12,face=1,pose=[(0,'think'),('L8','open'),('E8','think')],emo=[(0,'happy'),('L8','surprised')]); A(c,S,t,'toby',2460,994,1.12,face=[(0,1),('sheep',-1),('stop',1)],pose=[(0,'hold'),('count','face'),('sheep','point'),('L7','shrug'),('L10','point'),('hat','face')],emo=[(0,'happy'),('sheep','surprised'),('L7','sad'),('L10','surprised'),('hat','laugh')])
    A(c,S,t,'bob',2630,985,1.12,face=1 if T('L3')-.2<t<T('L4') else -1,pose=[(0,'think'),('count','pointup'),('L4','idle')],emo='happy'); A(c,S,t,'lee',2795,985,1.12,face=-1,pose=[(0,'hold'),('L4','face'),('E4','up'),('L5','idle')],emo=[(0,'happy'),('L4','surprised'),('E4','laugh')],hold=hj if t<co else None); A(c,S,t,'rosa',1790,985,1.1,face=1,pose=[(0,'hold')],emo='happy',hold=hj)
    puffat(c,S,t,2350,480,.72,[(0,'happy'),('L5','happy'),('sheep','surprised')],look=[(.2,0),(.4,-.7)][T('L5')-1<t<T('E5')] if t<sh else (-.4,.4))
    if t>ha-.6:
        x=S.tr(t,[('hat-.6',1700),('hat-.6',2700,4.2)],lin=True); sheep(c,x,1050,1.2,t*2,1,'happy',(.4,0),7); mjar(c,(x+72,908),1.1)
        if t>ha+.6: ltitle(c,BAA,x+250,960,80,0xFFFFFF,back((t-ha-.6)/.3),22,-5)
    c.restore(); iris(c,t,S.dur)
def bakery(c,x,y,s,seed=0): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-60,-90,120,90,5,WALL[seed%6],5); shp(c,poly([(-74,-88),(0,-140),(74,-88)]),ROOF[seed%6],5); rr(c,-18,-46,36,46,8,0x8A5A3A,4); loaf(c,0,-92,.6,.55); c.restore()
def bubble(c,x,y,k,w=330,h=220):
    c.save(); c.translate(x,y); z=max(.01,back(k)); c.scale(z,z); [circ(c,a,b,r,0xFFFFFF,5) for a,b,r in((-60,h*.5+50,16),(-84,h*.5+86,10))]; P=[(cos(i*pi/5)*w*.42,sin(i*pi/5)*h*.38) for i in range(10)]; [c.drawCircle(a,b,h*.26+5,F(OL)) for a,b in P]; [c.drawCircle(a,b,h*.26,F(0xFFFFFF)) for a,b in P]; c.drawOval(skia.Rect.MakeLTRB(-w*.45,-h*.42,w*.45,h*.42),F(0xFFFFFF))
def s04(c,S,t):
    T=S.T; g1,g2,g3,sg,rd,lv=map(T,('g1','g2','g3','sign','read','leave')); 
    cam(c,S.tr(t,[(0,(2250,540,1.05)),(0,(2250,560,1.15),5),('g1',(2060,460,1.35),.4),('g2',(2330,440,1.35),.4),('g3',(2560,440,1.35),.4),('L4-.1',(2480,440,1.5),.4),('L5-.1',(2180,600,1.7),.4),('L6-.1',(1900,620,1.7),.4),('L7-.1',(2180,600,1.7),.3),('sign',(2150,620,1.3),.5),('read',(1700,560,1.05),0),('L8+3',(1560,440,1.4),1),('L9-.1',(1420,440,1.9),.4),('L10-.1',(1560,500,1.4),.8),('leave',(1300,560,1.05),1.4),('L11+3',(1100,760,1.3),2.5),('L12-.1',(2340,660,1.7),0),('L13-.1',(2160,600,1.7),0),('L14-.1',(2340,650,1.8),0),('L15-.1',(2200,540,1.1),1)]),ww=TW); tday(c,S,t); k=1 if t>sg+3 else ease((t-sg-.4)/2.4); late=t>rd-.2
    if late: dhat(c,1860,985,'no',1.,1)
    mx=2180
    A(c,S,t,'gus',1900 if not late else 2060,985,1.12,face=1 if not late else -1,pose=[(0,'think'),('L6','point'),('E6','hips'),('read','idle')],emo=[(0,'happy'),('read','sad')]); A(c,S,t,'rosa',2030 if not late else 2640,985,1.1,face=1 if not late else -1,pose=[(0,'idle'),('L1','up'),('E1','idle')],emo=[(0,'surprised'),('read','sad')]); 
    A(c,S,t,'mayor',mx,985,1.18,face=[(0,1),('L6',-1),('L7',1),('read',-1),('L13',1)],pose=[(0,'hips'),('L5','up'),('E5','hips'),('L6+1.5','face'),('L7','pointup'),('sign','reach'),('read','hips'),('L13','shrug'),('L15','shy')],emo=[(0,'surprised'),('L5','angry'),('L6+1.5','shy'),('L7','angry'),('L9','surprised'),('leave','sad')])
    if T('L5')-1<t<T('L7'): [c.drawCircle(mx+a*(1 if t<T('L6') else -1),985-b,q,F(cc)) for a,b,q,cc in((26,292,8,0xF7962E),(52,298,7,0xFFF0C0),(-8,290,6,0xF7962E))]
    if sg<=t<rd-.2: dhat(c,2400,1000,'no',1.05,k); [c.drawCircle(2400-170+357*k+sin(t*20)*8,640+cos(t*17)*90,9,F(0xE5484D))] if k<1 else None
    A(c,S,t,'lee',2330 if not late else 2760,985,1.12,face=1 if t<g2 else -1,pose=[(0,'idle'),('L2','open'),('E2','idle')],emo=[(0,'surprised'),('read','sad')]) if not sg<=t<rd-.2 else None; A(c,S,t,'bob',2570 if not late else 2880,985,1.12,face=-1,pose=[(0,'idle'),('L3','up'),('E3','idle')],emo=[(0,'surprised'),('read','sad')])
    A(c,S,t,'mina',2440 if not late else 2340,990,1.12,face=-1,pose=[(0,'idle'),('L12','open'),('E12','hips'),('L14','open')],emo=[(0,'happy'),('sign','sad')]) if not sg<=t<rd-.2 or 1 and t>rd-.3 else None; A(c,S,t,'toby',2700 if not late else 2470,994,1.12,face=-1,pose=[(0,'shy')],emo=[(0,'surprised'),('sign','sad')]); puffat(c,S,t,2300,440,.72,[(0,'happy'),('sign','sad')],face=-1 if late else 1)
    if g1<t<g2: bubble(c,2230,400,(t-g1)/.4); bakery(c,-6,84,1.05,0); dragon(c,8,6,.27,t,'happy',0,1,'shy',shadow=False); c.restore()
    if g2<t<g3: bubble(c,2500,360,(t-g2)/.4,400,280); [bakery(c,-125+i*50+(j%2)*24,112-j*36,.5,i+j) for j in range(3) for i in range(6-j)]; dragon(c,8,14,.27,t,'happy',0,1,'shy',shadow=False); c.restore()
    if g3<t<T('E4'): bubble(c,2760 if not VERT else 2660,390,(t-g3)/.4); glow(c,0,0,110,0xFFF3C4,.8); circ(c,0,0,74,0xFFF3C4,5); [circ(c,a,b,r,0xFFFFFF,0) for a,b,r in((62,-44,28),(78,-12,26),(76,20,22))]; eyes(c,-14,-6,20,9,11,'surprised' if t<T('L4') else 'closed',t,1,(0,0),bw=0); mouth(c,-14,22,10,0 if t>T('L4') else .5,'happy'); c.restore()
    if late:
        dx=S.tr(t,[('read',700),('read',1480,2.2),('leave+.4',300,7)]); D_(c,S,t,[('read',700),('read',1480,2.2),('leave+.4',300,7)],1008,1.,face=1,pose=[(0,'wave'),('L8+3','point'),('L9','shy')],emo=[(0,'happy'),('L9-.9','surprised'),('L9','sad')],cheek=0 if S.speaking('drag',t) else .8,look=(.6,.1),bob=5*abs(sin(t*5))*(t>lv+.4))
        if t>lv+.6: [ (ell(c,a,b,46,15,0xC79F66,0),[flower(c,a-26+j*17,b-6-(j%2)*8,8*back(clamp((t-lv-1.3-i*.45)/.6)),PC[(i+j)%6]) for j in range(4)]) for i,(a,b) in enumerate((1440-i*150,1010+(i%2)*28) for i in range(8)) if a>dx+90]
        if t>lv: sheep(c,S.tr(t,[('leave',1130),('leave+1',60,6)]),1015,1.,t*2,-1,'sad' if t<lv+1 else 'happy',(.4,0),3)
    c.restore(); iris(c,t,S.dur)
def sitk(c,S,t,n,x,y,s=1.05,**k):
    """sitting on the grass"""
    f=k.get('face',1); C=CH[n]; pose=k.get('pose'); emo=k.get('emo'); L=C['leg_c']
    for d in(0,1): X=x+f*(30+d*22)*s; c.drawPath(path(('M',x,y-20*s),('Q',X+f*20*s,y-40*s,X+f*52*s,y-6*s)),K(OL,30*s)); c.drawPath(path(('M',x,y-20*s),('Q',X+f*20*s,y-40*s,X+f*52*s,y-6*s)),K(L,20*s)); ell(c,X+f*62*s,y-10*s,22*s,15*s,C['shoe'],5)
    char(c,n,x,y-16*s,s,f,t,sit=True,shadow=False,pose=S.st(t,pose) if isinstance(pose,list) else pose or 'idle',emo=S.st(t,emo) if isinstance(emo,list) else emo or 'happy',talk=S.talk(n,t),look=k.get('look',(.5,-.4)),hold=k.get('hold'))
def pot(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(path(('M',-44,-60),('C',-92,-70,-92,-14,-44,-20)),K(OL,15)); c.drawPath(path(('M',-44,-60),('C',-92,-70,-92,-14,-44,-20)),K(0x5FB0D8,7)); shp(c,path(('M',46,-50),('Q',74,-52,88,-86),('L',104,-82),('Q',90,-20,44,-18),close=True),0x5FB0D8,5); ell(c,0,-40,58,42,0x5FB0D8,6); [c.drawCircle(q,-40+abs(q)*.1,7,F(0xFFFFFF)) for q in(-34,-12,12,34)]; ell(c,0,-82,30,9,0x3F88B0,5); circ(c,0,-96,9,0xF2C230,4); [c.drawCircle(100+i*6,-104-i*16,7+i,F(0xFFFFFF,.5)) for i in range(3)]; c.restore()
def picnic(c,x,y,w=300): 
    p=poly([(x-w,y+34),(x-w*.8,y-34),(x+w*.8,y-34),(x+w,y+34)]); c.drawPath(p,F(0xFFFFFF)); c.save(); c.clipPath(p,True); [c.drawRect(skia.Rect.MakeXYWH(x-w+i*50,y-34+j*24,50,24),F(0xF2668B,.75)) for i in range(int(w/25)) for j in range(3) if (i+j)%2]; c.restore(); c.drawPath(p,K(OL,5))
def flockat(c,t,P,look=(.3,-.2),emo='happy'): [sheep(c,x,y,s,t,f,emo,look,i) for i,(x,y,s,f) in enumerate(P)]
SF=((2050,900,.9,-1),(2170,950,1.,-1),(2300,900,.85,-1),(1960,1010,1.05,-1),(2380,1000,1.05,-1),(980,860,.8,1))
def s05(c,S,t):
    T=S.T; te,su=T('tea'),T('sugar'); cam(c,S.tr(t,[(0,(700,560,1.05)),(0,(760,560,1.1),T('L1')),('L1',(1500,560,1.),2.5),('L2-.1',(1080,640,1.5),.6),('L3-.1',(1530,520,1.5),.4),('L4-.1',(1090,680,1.8),0),('L5-.1',(1540,520,1.7),0),('tea',(1280,620,1.15),.8),('L6-.1',(1180,740,1.8),.4),('L7-.1',(1530,540,1.7),0),('sugar',(1400,620,1.3),.4),('L8-.1',(1090,690,1.7),0),('L9-.1',(1530,500,1.8),0),('L10-.1',(1200,480,1.8),0),('L11-.1',(1530,500,1.5),.5),('L11+1.5',(1530,500,1.8),2)]),ww=FW); fbase(c,S,t); flockat(c,t,SF)
    sit=t>=te; dhold=(lambda c,h:cupof(c,h)) if sit else None
    if sit: picnic(c,1230,985,280); pot(c,1130,990,.95)
    D_(c,S,t,1570,985,1.,face=-1,sit=1.,pose=[(0,'shy'),('L3','idle'),('L5','shy'),('tea','cup'),('L9','cup'),('L11','cup')],emo=[(0,'sad'),('L2','surprised'),('L5','shy'),('tea','happy'),('L9','sad'),('L11','shy')],look=[(.4,.4),(.6,.3)][t>T('L2')],hold=dhold,shadow=False)
    if sit and su<t<T('L8'):
        for i in range(11):
            q=(t-su-i*.26)/.5
            if 0<q<1: x=lerp(1235,1470,q); y=lerp(860,650,q)-sin(q*pi)*160; c.save(); c.translate(x,y); c.rotate(q*300); rr(c,-11,-11,22,22,3,0xFFFFFF,4); c.restore()
        n=min(11,int((t-su)/.26)+1); ltitle(c,str(n),1460,440,110,0xFFE066,1+.2*max(0,1-((t-su)%.26)/.15)*(n<11),24)
    if not sit:
        A(c,S,t,'gus',[(0,180),(0,1230,T('L2')-.6)],985,1.12,face=1,pose=[(0,'idle'),('L2','open'),('E2','hips')],emo='happy',look=(.6,-.4)); A(c,S,t,'mina',[(0,30),(0,1060,T('L2')-.4)],995,1.12,face=1,pose=[(0,'idle'),('L4','open')],emo='happy',look=(.6,-.4)); A(c,S,t,'toby',[(0,-120),(0,910,T('L2')-.2)],990,1.12,face=1,pose='hold',emo=[(0,'happy'),('L2-1','surprised'),('L4','happy')],hold=lambda c,h:pot(c,h[0]+10,h[1]+10,.7),look=(.6,-.4))
    else: sitk(c,S,t,'gus',890,1010,1.08,emo=[(0,'happy')],pose='hold',hold=cupof); sitk(c,S,t,'mina',1020,1035,1.08,pose=[(0,'hold'),('L8','open'),('E8','hold')],hold=cupof if not T('L8')-.1<t<T('E8') else None); sitk(c,S,t,'toby',1210,1050,1.08,pose=[(0,'reach'),('sugar','reach'),('L8','idle')],emo=[(0,'happy'),('L7','surprised'),('L8','happy')])
    puffat(c,S,t,S.tr(t,[(0,-100),(0,1150,T('L2')-.4)]),S.tr(t,[(0,480),('tea',560,.8)]),.72,[(0,'happy'),('L10','shy'),('L10+3','laugh')],look=(.6,.1)); c.restore(); iris(c,t,S.dur)
def mem(c,t,col=0xFFF0C8):
    """soft edges for a memory"""
    c.drawRect(skia.Rect.MakeWH(W,H),F(0xFFD98A,.10)); [c.drawRect(skia.Rect.MakeXYWH(q,q,W-2*q,H-2*q),K(col,30,round(.6-.17*(q/30),2))) for q in(0,30,60)]
def slide_pos(k): # along the hill, down to the tail (face=-1)
    if k<.7: X=lerp(-170,-590,k/.7); return X,hsurf(X)-4
    q=(k-.7)/.3; return lerp(-590,-850,q),lerp(hsurf(-590)-4,-34,1-(1-q)**2)
def s06(c,S,t):
    T=S.T; gr,pe,wi,su,ti,lo=map(T,('grass','people','winter','summer','tickle','look')); hx=HX; up=T('L6')+.62*(T('E6')-T('L6'))
    if t<lo:
        win=wi<=t<su; cam(c,S.tr(t,[(0,(1500,600,1.05)),(0,(1500,600,1.15),5),('grass',(1440,560,1.1),1),('people',(1200,600,1.),1),('L3-.1',(1050,680,1.3),1.5),('winter',(1700,600,1.05),0),('winter',(1800,620,1.2),4),('summer',(1500,540,1.1),0),('summer',(1500,500,1.2),6),('tickle',(960,780,1.6),0),('L6+2.4',(1300,560,1.05),1)]),8*max(0,1-abs(t-up-.8)/.6),t,ww=FW)
        sky(c,'gold' if not win else 'grey'); lay(c,'cw',.25,-40,dx=-t*30,a=.8); wld(c); c.drawImage(IM('fieldold'),0,0,LIN); k=ease((t-pe-.3)/1.2); (c.drawImage(IM('field'),0,0,LIN,skia.Paint(Alphaf=k)) if k>0 else None)
        if win: c.drawRect(skia.Rect.MakeLTRB(0,702,FW,2600),F(0xF2F7FF,.86)); c.drawLine(0,700,FW,700,K(OL,5))
        g=0 if t<gr else clamp((t-gr-.3)/(T('E1')-gr)); 
        if t<up:
            lie=ease((t-T('L0')-.62*(T('E0')-T('L0')))/1.); 
            if lie<1 and t<gr: dragon(c,hx,985,1.15,t,'sleepy',S.talk('drag',t)*0,-1,'shy',sit=0 if lie<.4 else 1.,shadow=False)
            else: hill(c,hx,985,1.,t,-1,g,1. if win else 0,'closed' if t<ti else S.st(t,[(0,'closed'),('L6+1.6','surprised')]),0,sy=.9+.1*g,zz=t<ti)
        else: k=back((t-up)/.7); dragon(c,hx-60,985,1.15*max(.5,k),t,'surprised' if t<up+2 else 'shy',0,-1,'up' if t<up+1.4 else 'shy',look=(.4,.4),shadow=False)
        if pe<t<wi:
            for i in range(9): k=back(clamp((t-pe-.3-i*.35)/.5)); (char(c,('rosa','bob','ann','lee','gus','mina','toby','ann','bob')[i],300+i*46+(i%2)*10,800+(i%3)*46,.42*k+.01,1,t+i,pose=('up','wave','idle')[i%3],emo='happy',shadow=False) if k>0 else None)
            if t>T('L3'): c.save(); c.translate(690,985); k=back((t-T('L3'))/.4); c.scale(k,k); c.drawLine(0,0,0,-120,K(OL,14)); c.drawLine(0,0,0,-120,K(0xB07A4E,7)); rr(c,-90,-190,180,80,10,0xFFF6E0,5); [text(c,'z',-50+i*44,-134-i*12,40+i*10,0x5A4A8A) for i in range(3)]; c.restore()
        if win:
            for i,n in enumerate(('mina','toby','lee')):
                k=((t-wi)*.3+i*.33)%1; X,Y=slide_pos(ease(k)); c.save(); c.translate(hx-X,985+Y); c.rotate(26 if k<.8 else 6); c.drawPath(path(('M',-60,6),('L',56,6),('Q',76,2,72,-18)),K(0xB07A4E,10)); char(c,n,0,0,.62,1,t,sit=True,shadow=False,pose='up',emo='laugh',talk=.5); c.restore()
            for i in range(90): k=(t*.12*(1+h01(i,4))+h01(i,1))%1; c.drawCircle(h01(i,2)*FW+sin(t+i)*30,k*1100,5+4*h01(i,3),F(0xFFFFFF,.9))
        if su<t<ti:
            y0=985+hsurf(-40)+4; c.save(); c.translate(hx+40,y0+30); c.scale(.7,.7); picnic(c,0,0,230); pot(c,-60,8,.8); [mjar(c,(60+i*50,8),.8) for i in range(2)]; c.restore()
            for i,(n,x,f) in enumerate((('rosa',-250,1),('gus',-170,1),('mina',210,-1),('toby',290,-1))): char(c,n,hx+40+x,985+hsurf(-(40+x))+22,.62,f,t+i,pose=('idle','hold','wave','up')[i],emo='laugh' if (t+i)%3<1.5 else 'happy',talk=.4*abs(sin(t*4+i)),shadow=False)
        if ti<t<up+3:
            q=t-ti; x=S.tr(t,[('tickle',420),('tickle',760,1.6)]) if t<up else 640; sheep(c,x,1000-(abs(sin(t*9))*10 if t<up else 0),.62,t*2,1,'happy' if t<up else 'surprised',(.6,-.3),4)
            if t<up: [c.drawLine(800+cos(a)*36,880+sin(a)*36,800+cos(a)*62,880+sin(a)*62,K(0xFFE066,7)) for a in(-2.4,-1.8,-1.2) if int(t*6)%2]
        c.restore(); mem(c,t); flash(c,1-ease(t/1.2),0xFFF3C4); [flash(c,max(0,1-abs(t-m)/.25)*.9,0xFFF3C4) for m in(wi,su,ti,lo)]
    else:
        cam(c,S.tr(t,[(lo,(1160,600,1.3)),('L7+.3',(1500,470,1.),1.),('L8-.6',(1060,640,1.5),.5),('L9-.1',(890,620,1.6),.4),('L10-.1',(1560,520,1.6),.5)]),ww=FW); fbase(c,S,t); flockat(c,t,SF)
        k=ease((t-T('L7')-.3)/1.)*(1-ease((t-T('L8')+.6)/.5)*.75)
        if k>0: c.save(); c.translate(HX,960); c.scale(-1.15,1.15); p=path(('M',-624,16),('C',-590,-280,-330,-472,-50,-472),('C',240,-472,440,-320,500,16),close=True); c.drawPath(p,F(0xFFFFFF,round(.18*k,2))); c.drawPath(p,skia.Paint(AntiAlias=True,Color=(int(230*k)<<24)|0xFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap,PathEffect=skia.DashPathEffect.Make([34,30],t*30))); c.restore(); ltitle(c,'?',HX,640,220,0xFFD23F,k*(1+.05*sin(t*4)),30) if t<T('L8')-.6 else None
        D_(c,S,t,1570,985,1.,face=-1,sit=1.,pose='shy',emo=[(0,'shy'),('L8','sad'),('L10','happy')],look=(.6,.3),shadow=False)
        A(c,S,t,'gus',880,985,1.12,face=1,pose=[(0,'face'),('L9','open'),('E9','shy')],emo=[(0,'surprised'),('L9','sad')],look=(.5,-.5)); A(c,S,t,'mina',1040,995,1.12,face=1,pose=[(0,'face'),('L8','shrug')],emo=[(0,'surprised'),('L9','sad')],look=(.5,-.6)); A(c,S,t,'toby',1190,1000,1.12,face=1,pose=[(0,'point'),('L8','face'),('L9','shy')],emo=[(0,'surprised'),('L9','sad')],look=(.5,-.6)); puffat(c,S,t,1130,520,.72,[(0,'surprised'),('L9','sad')],look=(.6,-.1)); c.restore()
    iris(c,t,S.dur)
def folk7(c,S,t,emo,pose,x0=130,dx=112,look=(.6,-.3),names=('bob','lee','rosa','ann','mayor'),y=990,f=1): [A(c,S,t,n,x0+i*dx,y+(i%2)*16,1.08,face=f,emo=emo,pose=pose,look=look) for i,n in enumerate(names)]
def dust(c,x,y,q,n=16,w=700):
    if 0<q<1.6: [c.drawCircle(x+(h01(i,3)-.5)*w*(1+q),y-h01(i,4)*90*q,(40+50*h01(i,5))*sin(clamp(q/1.6)*pi)+.1,F(0xF3E3C0,.8)) for i in range(n)]
def s07(c,S,t):
    T=S.T; ru,ro,ch,so,fl_,dr,br,bo=map(T,('rumble','roll','chase','stopit','flat','drag','breathe','boing')); R=150
    rx=S.tr(t,[(0,2900),('roll',2900),('roll',2250,5.4)],lin=True) if t<T('L3')-.2 else None
    sh=5*(ru<t<ru+2)+4*(ro<t<br)+(20*max(0,1-abs(t-bo-.75)/.5))
    if t<ch:
        cam(c,S.tr(t,[(0,(1300,560,1.1)),('rumble',(1300,580,1.2),1),('L0-.1',(1130,500,1.7),.4),('L1-.1',(1560,520,1.5),.4),('roll',(2050,620,1.),.8),('L3-.1',(1000,640,1.6),.3)]),sh,t,ww=FW); fbase(c,S,t); flockat(c,t,SF[:2]+SF[3:4]+SF[5:],(.3,-.2),'surprised'); 
        if rx: rock(c,rx,985,R,rx/R*57.3,3,t)
        D_(c,S,t,1570,985,1.,face=[(0,-1),('roll',1)],sit=1. if t<ro else 0.,pose=[(0,'shy'),('L1','up'),('L1+1.5','shy'),('roll','up')],emo=[(0,'surprised'),('L1','sad'),('roll','surprised')],shadow=False); A(c,S,t,'gus',880,985,1.12,face=1,pose=[(0,'idle'),('L3','point')],emo='surprised'); A(c,S,t,'mina',1040,995,1.12,face=1,pose='face',emo='surprised'); A(c,S,t,'toby',1190,1000,1.12,face=1,pose='shy',emo='scared'); puffat(c,S,t,1130,520,.72,'surprised',look=(.6,.1)); c.restore()
    elif t<so:
        q=(t-ch)/(so-ch); X=lerp(2250,900,q); cam(c,(X-330,600,1.12),sh,t,ww=FW); fbase(c,S,t,pa=False); dust(c,X+170,980,.8,8,260); rock(c,X,990,R*1.1,X/R*57.3,3,t)
        for i,(n,d) in enumerate((('toby',250),('mina',380),('gus',540))): A(c,S,t,n,X-d-10*sin(t*3+i),995+(i%2)*10,1.12,face=-1,walk=-t*13+i,run=1,pose='idle' if i else 'up',emo=('scared','surprised','surprised')[i],look=(-.7,0))
        puffat(c,S,t,X-460,520,.72,'scared',face=-1,arms='up'); c.restore()
    else:
        # everything happens in front of the town; the rock comes from the right
        rx=S.tr(t,[('stopit',1900),('stopit',1000,T('flat')-so+.35),('flat+.35',1000),('drag',1900)],lin=True); hit=bo+.75; f=t-hit; grow=ease((t-br-.4)/1.8)
        cam(c,S.tr(t,[(so,(2000,600,1.2)),('flat',(2020,680,1.4),.4),('L5-.1',(1900,640,1.6),.3),('L6-.1',(1660,620,1.7),.3),('drag',(1250,560,1.0),0),('L8-.1',(420,640,1.6),0),('breathe',(1400,540,1.),.3),('boing',(1500,500,1.),.5),('boing+1.0',(1500,430,.98),.3),('boing+2.6',(1500,520,1.),.8),('L10-.1',(1250,420,1.5),.6),('L11-.1',(930,740,1.6),.5)]),sh,t,ww=FW); fbase(c,S,t,pa=t<br+1.1)
        rf=T('flat')+.1; 
        if t<dr:
            c.save(); c.translate(1300,0)
            if t<rf: dhat(c,830,990,'no',.62)
            else: k=ease((t-rf)/.15); c.save(); c.translate(830,1000); c.scale(1,1-.93*k); dhat(c,0,0,'no',.62); c.restore()
            X=rx if t<rf+.25 else lerp(1000,560,clamp((t-rf-.25)/6)); rock(c,max(X,740),985,R,X/R*57.3,3,t) if t<dr else None
            mx=S.tr(t,[('stopit',720),('flat-.3',470,.4)]); A(c,S,t,'mayor',mx,985,1.16,face=1,pose=[(0,'reach'),('flat','face'),('L5','reach')],emo=[(0,'angry'),('flat-.4','scared'),('L5','sad')])
            A(c,S,t,'rosa',340,1000,1.12,face=1,pose=[(0,'face'),('L6','hold')],emo='scared',hold=(lambda c,h:loaf(c,h[0]-10,h[1]+20,1,.9)) if t>T('L6')-.1 else None); A(c,S,t,'ann',220,985,1.12,face=1,pose='face',emo='scared'); A(c,S,t,'bob',100,990,1.12,face=1,pose='face',emo='scared'); c.restore()
        else:
            folk7(c,S,t,'surprised' if t<bo+4 else 'happy','face' if t<bo+2 else 'idle',40,82); 
            # rock
            if t<br+.2: X=lerp(1650,1500,clamp((t-dr)/(br-dr))) if 0 else S.tr(t,[('drag',2500),('drag',2150,T('breathe')-dr)],lin=True); ra=X/R*57.3; rp=(X,985)
            if t<br+.2: rock(c,X,985,R,ra,3,t)
            elif t<hit: X=lerp(2150,1960,clamp((t-br-.2)/(hit-br-.2))); pk=max(0,1-(hit-t)/.3); rock(c,X-60*pk,985-90*pk,R,X/R*57.3,3 if t<hit-.1 else 0,t)
            sq=1-.16*max(0,1-abs(f-.1)/.25)+.08*sin(max(0,f-.3)*14)*math.exp(-max(0,f-.3)*2.4)*(f>.3)
            if t<br+.4: D_(c,S,t,[('drag',2450),('drag',1500,1.6)],985,1.,face=1,pose=[(0,'reach'),('L8','up')],emo=[(0,'surprised'),('L8','surprised'),('breathe','closed')],cheek=1 if not S.speaking('drag',t) else 0,shadow=False)
            else:
                rk=None
                if f>2.0:
                    def rk(c): w=sin((f-2.)*7)*10*math.exp(-(f-2.)*1.1); rock(c,-50,-452,R*.8,w*2,0,t)
                if grow<.35: dragon(c,1500,985,1.+grow,t,'closed',.8,1,'up',fat=1+grow*1.4,shadow=False)
                else: hill(c,HX,985,(.45+.55*ease((grow-.35)/.65)),t,-1,1,0,S.st(t,[(0,'closed'),('boing+.9','surprised'),('L10','happy'),('L11','shy')]),S.talk('drag',t) if t>hit else .5*(t<bo),(.3,-.7) if hit<t<bo+3 else (.4,.2),sy=sq,rk=rk)
                [c.drawPath(path(('M',800-i*30-((t*300+i*90)%300),900-i*40),("Q",740-i*30-((t*300+i*90)%300),880-i*40,690-i*30-((t*300+i*90)%300),900-i*40)),K(0xFFFFFF,9,.8)) for i in range(4)] if t<bo else None
            if 0<=f<2.0: k=f/2.; x=lerp(1900,1550,k); y=lerp(880,535,k)-math.sin(k*pi)*620; rock(c,x,y,R*(1-.2*k),-k*500,0,t); [duck(c,x-190+i*170,y-250-i%2*80+40*sin(t*5+i),1.05,t+i,-1,talk=.8,walk=t*20) for i in range(3)]
            if f>=2.: [duck(c,1420+i*95,lerp(200,985+hsurf(-(1420+i*95-HX))+14,ease((f-2.)/1.2)) if i!=1 else lerp(140,985-470-R*1.5,ease((f-2.)/1.)),1.,t+i,-1,talk=.5*abs(sin(t*6+i))) for i in range(3)]
            if 0<f<1.6: ltitle(c,BOI,1760 if not VERT else 1500,330,150,0xFFE066,back(f/.25),30,-8+5*sin(f*20)*math.exp(-f*3))
            dust(c,HX,985,t-br-1.,18,1500)
            if t>br: A(c,S,t,'mina',480,1022,1.1,face=1,pose=[(0,'face'),('boing+2','up')],emo=[(0,'surprised'),('boing+2','laugh')],look=(.6,-.4)); A(c,S,t,'toby',572,1030,1.1,face=1,pose=[(0,'face'),('boing+2','up')],emo=[(0,'surprised'),('boing+2','laugh')],look=(.6,-.4))
            else: A(c,S,t,'mina',[('drag',900),('drag',560,1.2)],1000,1.12,face=1,pose=[(0,'idle'),('L8','up')],emo='surprised'); A(c,S,t,'toby',[('drag',760),('drag',640,.8)],1010,1.12,face=1,pose='face',emo='scared')
            puffat(c,S,t,1080 if t>br else 700,400,.72,[(0,'surprised'),('boing+2.6','happy')],look=(.6,.2))
        c.restore()
    iris(c,t,S.dur)
def hbase(c,S,t,im='field',sk='day',**k):
    fbase(c,S,t,im,sk,False); c.save() if sk=='day' else c.saveLayer(None,DUSK if sk!='night' else NIGHT); r=lambda c:rock(c,-50,-452,120,0,0,t); hill(c,HX,985,1.,t,-1,1,0,rk=r,**k); flockat(c,t,((1500,700,.62,-1),(1660,640,.55,1),(1840,760,.62,-1),(1960,860,.7,-1))) if k.get('sh',1) else None
def s08(c,S,t):
    T=S.T; so,bl=T('sorry'),T('blush'); pk=ease((t-bl)/1.2)*(1-ease((t-T('L9'))/1.5)); sn=bl+1.7
    cam(c,S.tr(t,[(0,(1350,520,1.)),('L1-1',(1300,500,1.05),3),('L1-.1',(500,640,1.6),.5),('L2-.1',(230,640,1.7),.4),('L3-.1',(380,640,1.7),.4),('L4-.1',(960,740,1.5),.5),('L5-.1',(680,700,1.7),.4),('sorry',(600,620,1.3),.6),('L7-.1',(940,740,1.35),.7),('blush',(900,740,1.6),.6),(f'blush+1.6',(640,640,1.05),.2),('L8-.1',(960,740,1.7),.5),('L9-.1',(1000,700,1.4),.6),('L10-.1',(700,660,1.5),.5),('E10+.4',(1200,540,1.),1.2)]),14*max(0,1-abs(t-sn-.2)/.4),t,ww=FW)
    hbase(c,S,t,emo=S.st(t,[(0,'shy'),('L4','sad'),('L6','surprised'),('L7','surprised'),('blush+.8','closed'),('blush+2.1','shy'),('L8+2','happy'),('L10+1','laugh')]),talk=S.talk('drag',t),look=(.6,.1),col=mix(DG,0xFF96B4,pk)); c.restore(); dust(c,HX-300,985,t+.3,18,1700)
    P=[(0,'idle'),('sorry','shy'),('blush+1.7','face'),('L8','idle'),('L10+1','up')]; E=[(0,'surprised'),('L1','happy'),('L3','sad'),('sorry','sad'),('L6+2','happy'),('blush+1.7','surprised'),('blush+2.6','laugh'),('L8','happy')]
    A(c,S,t,'lee',190,985,1.1,face=1,pose=[(0,'idle'),('L2','open'),('E2','idle')]+P[1:],emo=E,look=(.6,-.3)); A(c,S,t,'bob',90,1000,1.1,face=1,pose=P,emo=E,look=(.6,-.3)); A(c,S,t,'ann',282,1004,1.1,face=1,pose=P,emo=E,look=(.6,-.3)); A(c,S,t,'rosa',378,985,1.1,face=1,pose=P,emo=E,look=(.6,-.3)); A(c,S,t,'mayor',478,1004,1.16,face=1,pose=[(0,'idle'),('L1','point'),('E1','idle'),('sorry','shy'),('L6','open'),('E6','shy')]+P[2:],emo=E,look=(.6,-.3)); A(c,S,t,'gus',1190,1040,1.06,face=-1,pose=P,emo=E,look=(.5,-.2)); 
    A(c,S,t,'mina',585,1030,1.1,face=1,pose=[(0,'idle'),('L5','reach'),('E5','idle'),('blush+1.7','face'),('L10','up')],emo=E,look=(.6,-.3)); A(c,S,t,'toby',1290,1040,1.08,face=-1,pose=P,emo=E,look=(.5,-.3)); puffat(c,S,t,740,470,.72,E,look=(.6,.3))
    q=t-sn; flame(c,760,820,q,-.8,520)
    if 0<q<1.6: ltitle(c,ACH,560,420,120,0xFFE066,back(q/.25),26,-8)
    if .3<q<3.4: [loaf(c,130+i*104,700-260*sin(clamp((q-.3-i*.04)/1.5)*pi)+60*0,1,.9) for i in range(6)]
    c.restore(); iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; so,en,ns=map(T,('song','end','nsign')); n=6; A6=(en-so)/n; ph=int((t-so)/A6) if so<=t<en else -1; u=t-so-max(0,ph)*A6; B=lambda i:26*abs(sin(t*7+i)); hj=lambda c,h:mjar(c,h)
    if t<so or ph==0:
        cam(c,S.tr(t,[(0,(1300,520,1.)),('song',(1750,560,1.15),1.5)]),ww=FW); 
        if t<so: hbase(c,S,t,emo='happy',look=(.4,-.2)); c.restore()
        else: hbase(c,S,t,emo='laugh',look=(.4,-.2)); c.restore()
        for i,m in enumerate(('mina','toby','lee','mayor')):
            k=((t)*.24+i*.25)%1; X,Y=slide_pos(ease(k)); char(c,m,HX-X,985+Y+10,.78,1,t,sit=True,shadow=False,pose='up',emo='laugh',talk=.5,lean=22 if k<.8 else 4)
        A(c,S,t,'gus',640,1000,1.1,face=1,pose='up',emo='laugh',bob=B(1)*.6); A(c,S,t,'ann',500,1000,1.1,face=1,pose='wave',emo='happy'); notes(c,1500,420,t,6); c.restore()
    elif ph==1:
        cam(c,(1000+u*200,540,1.05),ww=TW); tday(c,S,t); fountain(c,1560,870,water=1.,t=t); x=1000+u*200
        def bk(c): [sheep(c,-150-i*46,-400-i*0+i*70,.62,t+i,-1 if i%2 else 1,'happy',(.3,0),i) for i in range(3)]
        dragon(c,x,1000,1.12,t,'laugh',0,1,'wave',walk=t*7,back=bk,bob=8*abs(sin(t*7))); char(c,'mina',x+10,1000-612*1.12-B(0)*.3,.8,1,t,sit=True,pose='up',emo='laugh',shadow=False); [A(c,S,t,m,x+d,1010+(i%2)*14,1.1,face=1,walk=t*7+i,pose='up' if i%2 else 'idle',emo='laugh') for i,(m,d) in enumerate((('toby',290),('rosa',430),('bob',-420),('lee',-540)))]; [duck(c,x+560+i*90,1040,1.1,t+i,1,walk=t*16+i,talk=.5) for i in range(3)]; notes(c,x,600,t,8); c.restore()
    elif ph==2:
        cam(c,S.tr(u,[(0,(960,560,1.05)),(0,(1000,560,1.15),A6)]),ww=PWD); pbase(c,S,t,*WR,1,None); D_(c,S,t,1330,1010,1.,face=-1,pose='shy',emo='happy' if (u%2)<1.2 else 'closed',head=14*((u%2)>1.4)-6); rr(c,700,830,360,24,8,0xC9905C,6); [c.drawLine(q,854,q,1000,K(OL,20)) or c.drawLine(q,854,q,1000,K(0x8A5A3A,11)) for q in(730,1030)]; v=(u%2)-1.4; flame(c,1170,560,v*1.6 if v>0 else -1); [loaf(c,750+i*62,830-190*max(0,sin(clamp(((u+.4)%2-i*.05)/.9)*pi))*(u>1.6),1 if u>1.6 else .15,.95) for i in range(5)]
        A(c,S,t,'rosa',600,985,1.14,face=1,pose='up',emo='laugh',bob=B(0)*.5); A(c,S,t,'mayor',300,1000,1.16,face=1,pose='hold',emo='laugh',hold=hj,bob=B(2)*.5); notes(c,900,500,t,6); c.restore(); c.restore()
    elif ph==3:
        cam(c,(1300,600,1.05+.02*u),ww=FW); sky(c,'day'); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'plain',.4,-20); wld(c); c.drawImage(IM('pond'),0,0,LIN); b_=sin(t*3)*12; c.save(); c.clipRect(skia.Rect.MakeLTRB(0,-300,FW,930)); dragon(c,1300,1130+b_,1.15,t,'laugh',.3*abs(sin(t*6)),1,'up',shadow=False); duck(c,1340,392+b_+8,1.1,t,1,talk=.6); c.restore(); [c.drawOval(skia.Rect.MakeLTRB(1300-r,930-r*.13,1300+r,930+r*.13),K(0xFFFFFF,7,.7)) for r in(230+20*sin(t*4),330+30*sin(t*4))]; [duck(c,900+i*110+(520 if i>1 else 0),960+10*sin(t*4+i),1.2,t+i,1 if i<2 else -1,talk=abs(sin(t*7+i))) for i in range(4)]; c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,FW,915)); char(c,'toby',1660,985,1.05,-1,t,pose='up',emo='laugh',shadow=False); c.restore(); ell(c,1660,900,120,34,0xF2668B,7); [c.drawOval(skia.Rect.MakeLTRB(1660+q-16,890,1660+q+16,912),F(0xFFFFFF)) for q in(-80,0,80)]; A(c,S,t,'bob',460,1010,1.12,face=1,pose='wave',emo='laugh',bob=B(1)*.5); notes(c,1300,480,t,8); c.restore()
    elif ph==4:
        cam(c,S.tr(u,[(0,(1300,540,1.)),(0,(1350,540,1.08),A6)]),ww=FW); fbase(c,S,t); D_(c,S,t,1560,985,1.,face=-1,sit=1.,pose='cup',emo='laugh',hold=cupof,shadow=False); picnic(c,1130,1000,380); pot(c,1130,1000,1.); [sitk(c,S,t,m,x,y,1.05,face=f,pose='hold',emo='laugh',hold=cupof) for m,x,y,f in(('gus',800,1010,1),('ann',920,1040,1),('mina',1330,1050,-1))]; flockat(c,t,SF); [ (lambda q:(c.save(),c.translate(lerp(1000,1440,q),lerp(860,640,q)-sin(q*pi)*170),c.rotate(q*300),rr(c,-11,-11,22,22,3,0xFFFFFF,4),c.restore()))(((t*1.3+i/4)%1)) for i in range(4)]; puffat(c,S,t,1130,480,.72,'laugh',arms='up'); notes(c,1250,520,t,8); c.restore()
    elif ph==5 or t<en+.0:
        cam(c,(1300,540,1.04-.01*u),ww=FW); fbase(c,S,t); D_(c,S,t,1300,985,1.02,face=1 if int(t*1.75/2)%2 else -1,pose='dance',emo='laugh',bob=B(0)); [A(c,S,t,m,x,1000+(i%2)*16,1.12,face=1 if x<1300 else -1,pose='dance',emo='laugh',bob=B(i)) for i,(m,x) in enumerate((('lee',500),('rosa',650),('gus',820),('mina',990),('toby',1620),('mayor',1800),('ann',1980),('bob',2130)))]; puffat(c,S,t,960,440,.75,'laugh',arms='up'); [sheep(c,340+i*1960,1010-B(i),1.1,t,1-2*i,'happy',(.3,0),i) for i in(0,1)]; notes(c,1300,560,t,12); c.restore()
        for i in range(50): k=(t*.2+h01(i,1))%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
    else:
        cam(c,S.tr(t,[(en,(1500,560,1.05)),('L1-.1',(1280,680,1.5),.4),('L2-.1',(1900,460,1.4),.5),('L3-.1',(2480,620,1.5),.5),('nsign',(2620,640,1.35),.5),('nsign+1.5',(2300,540,1.),1.2)]),ww=TW); tday(c,S,t); bus(c,1220,985,t,True,1.); A(c,S,t,'bob',1500,990,1.1,face=-1 if t<T('L2') else 1,pose=[(0,'up'),('L2','hips')],emo='happy')
        def bk(c): [sheep(c,-150-i*46,-400+i*70,.62,t+i,-1 if i%2 else 1,'happy',(.3,0),i) for i in range(3)]
        D_(c,S,t,1950,1005,1.05,face=1 if t>T('L3')-.3 else -1,pose=[(0,'shy'),('L3','idle'),('nsign+.6','up')],emo=[(0,'happy'),('nsign+.6','laugh')],back=bk,cheek=0); A(c,S,t,'mayor',2480,985,1.18,face=[(0,-1),('L3+1',1),('nsign+1.4',-1)],pose=[(0,'hips'),('L3','open'),('nsign','up')],emo='laugh'); k=back((t-ns)/.4) if t>ns else 0; (c.save(),c.translate(2760,990),c.scale(k,k),dhat(c,0,0,'yes',1.),c.restore()) if k>0 else None; A(c,S,t,'mina',2250,1000,1.1,face=1,pose=[(0,'idle'),('nsign+.6','up')],emo='happy') if t>T('L3')-.4 else None; A(c,S,t,'toby',2340,1010,1.1,face=1,pose=[(0,'idle'),('nsign+.6','up')],emo='happy') if t>T('L3')-.4 else None; hearts(c,2760,600,t-ns-.4,10) if t>ns+.4 else None; c.restore()
    if so<=t<=en+.3: [flash(c,max(0,1-abs(t-so-i*A6)/.12)*.7,0xFFF3C4) for i in range(1,n+1)]
    iris(c,t,S.dur)
def lantern(c,h): x,y=h; glow(c,x+6,y+44,130,0xFFE27A,.8); c.drawLine(x+6,y,x+6,y+18,K(OL,5)); rr(c,x-14,y+18,40,50,10,0xFFF3B0,5); ell(c,x+6,y+46,7,12,0xF08A3C,0)
def s10(c,S,t):
    T=S.T; kn,ag,rv,cl=map(T,('knock','again','reveal','close')); night=t>kn-1.2
    cam(c,S.tr(t,[(0,(1300,500,1.)),(0,(1300,540,1.08),6),('knock',(720,800,1.7),.8),('L1-.1',(900,780,1.5),.4),('L2-.1',(600,720,1.5),.5),('L3-.1',(900,780,1.6),0),('L4-.1',(620,740,1.6),.4),('L5-.1',(880,770,1.6),.4),('again',(320,735,3.),0),('L8-.1',(890,655,2.7),0),('L9-.1',(320,735,3.),0),('reveal',(880,800,1.9),.5),('reveal+2',(1100,620,1.05),1),('close',(1350,480,1.),2.5)]),ww=FW)
    ev=ease((t-2.5)/3); im,sk=('fieldeve','sunset') if ev<.5 else ('fieldnight','night')
    hbase(c,S,t,im,sk,emo=S.st(t,[(0,'happy'),('E0','closed'),('knock+1.2','sleepy'),('L1','happy'),('L3','surprised'),('L5','happy'),('E6+.8','closed'),('again+1.6','sleepy'),('L8','surprised'),('L9','surprised'),('E9+.4','closed')]),talk=S.talk('drag',t),look=(.6,.1),tash=0 if t<T('L6')+2.6 else 1,zz=T('E0')<t<kn or t>T('E9')+.8); [flash(c,0) for _ in(0,)]
    L=[('bob',60),('lee',150),('rosa',240),('ann',335),('gus',430),('mina',1190),('toby',1300)]
    if kn-1.2<t<T('L6')+2.4 or t>rv+1.6:
        k=ease((t-kn+1.2)/1.) if t<rv else 1; off=(1-k)*-500
        late=t>rv; [A(c,S,t,n,x+(off if i<5 else -off*3),990+(i%2)*26+(24 if i>4 else 0),1.06,face=1 if i<5 else -1,pose=('hold' if i in(1,3) else 'idle') if not late else ('face' if i%2 else 'tum'),emo='happy' if not late else 'laugh',look=(.6,-.1),hold=lantern if i in(1,3) and not late else None) for i,(n,x) in enumerate(L)]
        puffat(c,S,t,520+off,520,.72,'happy' if not late else 'laugh',look=(.6,.3))
    if t>=ag-.3 or kn<t<T('L6')+2.4:
        mx=S.tr(t,[(0,760),('again-.3',-100),('again-.3',340,2.),('reveal',560,.1)]) if t>=ag-.3 else 565
        br=lambda c,h:(c.drawLine(h[0],h[1],h[0]+30,h[1]-60,K(OL,15)),c.drawLine(h[0],h[1],h[0]+30,h[1]-60,K(0xB07A4E,8)),circ(c,h[0]+36,h[1]-70,13,0x4A2E5A,4))
        A(c,S,t,'mayor',mx,1012,1.12,face=1,pose=[(0,'reach'),('knock+1.4','idle'),('again','hold'),('L7','hold'),('reveal','face')],emo=[(0,'happy'),('again','shy'),('L9','surprised'),('reveal','laugh')],look=(.6,-.1),hold=br if t>=ag-.3 and t<rv else None)
    knk(c,760,600,t-kn-.1); c.restore(); c.restore()
    if t>cl:
        for i in range(14): k=clamp((t-cl-i*.2)/1.); x,y=h01(i,31)*W,h01(i,32)*H*.4; z=8*k*(1+.4*sin(t*4+i)); c.drawPath(poly([(x,y-z*1.6),(x+z*.4,y-z*.4),(x+z*1.6,y),(x+z*.4,y+z*.4),(x,y+z*1.6),(x-z*.4,y+z*.4),(x-z*1.6,y),(x-z*.4,y-z*.4)]),F(0xFFF3B0)) if k>0 else None
    iris(c,t,S.dur)
def s11(c,S,t):
    T=S.T; cr=T('cred'); cam(c,(1300,540,1.),ww=FW); fbase(c,S,t); L=[('bob',-840),('ann',-700),('gus',-560),('mina',-410),('toby',420),('mayor',580),('rosa',740),('lee',870)]
    if VERT: L=[('mina',-300),('toby',300)]
    dragon(c,CAM[0],985,1.05,t,'laugh',.4*abs(sin(t*5)),1 if int(t/2)%2 else -1,'dance',bob=26*abs(sin(t*5)))
    for i,(n,x) in enumerate(L): k=back(clamp((t-.3-i*.1)/.5)); char(c,n,CAM[0]+x,1000+(1-k)*500,1.12,1 if x<80 else -1,t+i,pose=('dance','up','wave')[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0)
    [sheep(c,CAM[0]+x,1050,.95,t,f,'happy',(.3,0),i) for i,(x,f) in enumerate(((-250,1),(270,-1)))]; c.restore(); puff(c,190,470+sin(t*2)*30,.7,t,'laugh',.4,arms='up')
    if t<cr: title(c,t-.4,ENDT[0],250,190,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],150,88,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,245,50,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,245,50,0xFFFFFF,1,14)
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
from scenes import sub
FN={n:globals()[n] for n in SC}
