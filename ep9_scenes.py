from kit import *
LW=2600; INK=0x2E2658
SHH={'en':'SHHH!','hi':'श्श्श!','pa':'ਸ਼ਸ਼ਸ਼!'}[CL]; ACH={'en':'ACHOOO!','hi':'आक छूँ!','pa':'ਆਛੀਂ!'}[CL]; QK={'en':'QUACK!','hi':'क्वैक!','pa':'ਕੁਐਕ!'}[CL]; CR={'en':'CRASH!','hi':'धड़ाम!','pa':'ਧੜੱਮ!'}[CL]; LIB={'en':'LIBRARY','hi':'लाइब्रेरी','pa':'ਲਾਇਬ੍ਰੇਰੀ'}[CL]; BY={'en':('by Hetty Hush','aged 7'),'hi':('नन्ही शांति','उम्र सात साल'),'pa':('ਨਿੱਕੀ ਸ਼ਾਂਤੀ','ਉਮਰ ਸੱਤ ਸਾਲ')}[CL]
CH['hush']=dict(leg=98,tor=120,ws=42,wh=66,belly=0,skin=0xC99672,hr=58,hy=62,shirt=0x7A4A8E,sl=0x7A4A8E,leg_c=0xC99672,shoe=0x3E2A4E,arm=98,dress=1,hair=0xB9AEC8,bun=1)
def lt(c,s,x,y,z,col=INK): text(c,s,x,y,z,col) if CL=='en' else ltitle(c,s,x,y-z*.3,int(z*1.05),col,1,0)
def specs(c,C,t,talk,emo):
    for q in(-1,1): c.drawCircle(8+q*24,0,24,F(0xFFFFFF,.16)); c.drawCircle(8+q*24,0,24,K(0xC9973A,5))
    c.drawLine(4,-2,12,-2,K(0xC9973A,5)); c.drawPath(path(('M',-58,-10),('Q',-50,60,-20,92)),K(0xC9973A,3))
    if nightcap[0]: shp(c,path(('M',-60,-34),('C',-50,-120,40,-120,62,-34),('Q',0,-56,-60,-34),close=True),0xBFD7F5,5); circ(c,-52,-96,14,0xFFFFFF,5)
nightcap=[0]; XH['hush']=specs
def H_(c,S,t,x,y=985,s=1.14,pose=None,emo=None,face=None,look=None,night=False,**kw):
    """Miss Hush"""
    XH['hush']=specs; nightcap[0]=night; old=dict(CH['hush'])
    if night: CH['hush'].update(shirt=0xDCE8F8,sl=0xDCE8F8,shoe=0xF2A0C0)
    tk=max(S.talk('hush',t),S.talk('hushl',t)); X=S.tr(t,x) if isinstance(x,list) else x; X2=S.tr(t+.02,x) if isinstance(x,list) else x; v=(X2-X)/.02; w=None; f=S.st(t,face) if isinstance(face,list) else (face or 1)
    if abs(v)>25: w=abs(X)/(24*s); f=1 if v>0 else -1
    g=lambda q,d:S.st(t,q) if isinstance(q,list) else (q or d); w=kw.pop('walk',w)
    char(c,'hush',X,y,s,f,t,walk=w,pose=g(pose,'idle'),emo=g(emo,'happy'),talk=tk,look=g(look,(.35,0)),speak=False,**kw); CH['hush'].update(old); nightcap[0]=0; XH.pop('hush',None)
# ------------------------------------------------ books
BK={'cook':(0xE86A4A,124,158),'pir':(0x2F6F8E,120,166),'knt':(0x8A5AA8,122,172),'blue':(0x4A78D8,96,122)}
def icon(c,k,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if k=='cook': [c.drawLine(q*22,-2,q*34,-2,K(OL,9)) for q in(-1,1)]; rr(c,-25,-12,50,34,8,0x5A6D7C,4); rr(c,-29,-20,58,11,5,0x8FA6B8,4); circ(c,0,-25,5,0xF2C230,3)
    elif k=='pir': rr(c,-26,-14,52,34,6,0xB07A4E,4); rr(c,-26,-24,52,16,8,0xC9905C,4); circ(c,0,0,6,0xFFD23F,3)
    elif k=='knt': shp(c,path(('M',-20,-24),('L',20,-24),('Q',22,10,0,28),('Q',-22,10,-20,-24),close=True),0xC9CED8,4); c.drawLine(0,-20,0,20,K(0xE5484D,7)); c.drawLine(-15,-6,15,-6,K(0xE5484D,7))
    elif k=='blue': c.drawPath(path(('M',6,-26),('A' if 0 else 'C',-34,-20,-34,24,6,26),('C',-12,10,-12,-10,6,-26),close=True),F(0xFFE9A0)); c.drawPath(path(('M',6,-26),('C',-34,-20,-34,24,6,26),('C',-12,10,-12,-10,6,-26),close=True),K(OL,4))
    elif k=='duck': duck(c,0,34,.55,t)
    else: heart(c,0,4,1.1)
    c.restore()
def leaf(c,x,y,r=0,s=1.,k=None,t=0,txt=None,col=0xFFFDF2):
    """a loose page: somebody's ending"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-44,-58,88,116,4,col,5)
    if k: icon(c,k,0,-20,.9,t); [c.drawLine(-30,24+i*14,30-(i==1)*22,24+i*14,K(0x9FB0CC,4)) for i in range(2)]
    elif k!='': [c.drawLine(-30,-40+i*16,30-(i==5)*24,-40+i*16,K(0x9FB0CC,4)) for i in range(6)]
    c.restore()
def book(c,k,x,y,s=1.,t=0,emo='happy',talk=0.,look=(.2,0),face=1,walk=None,arms='idle',awake=1.,hold=None,col=None,wh=None,rot=0,seed=0,legs=True,shut=0.,sq=0.,empty=False):
    """a living book, standing on its own two feet. hold: icon name of the page it carries"""
    C,w,h=BK.get(k,(col or PC[seed%6],100+20*h01(seed,1),136+30*h01(seed,2))); C=col or C
    c.save(); c.translate(x,y); hop=abs(sin(walk))*16 if walk is not None else 0
    c.drawOval(skia.Rect.MakeLTRB(-w*.6*s,-8*s,w*.6*s,9*s),F(0x1A1030,.2)); c.scale(s*(1 if face>=0 else -1),s); c.translate(0,-hop); c.rotate(rot+(sin(walk)*7 if walk is not None else sin(t*1.9+seed)*1.5*awake)); L=24 if legs else 0
    if legs:
        for d in(-1,1): a=(sin(walk+(d>0)*pi)*14 if walk is not None else 0); c.drawLine(d*22,-L-6,d*22+a,-4,K(OL,15)); c.drawLine(d*22,-L-6,d*22+a,-4,K(mix(C,0x201030,.35),8)); ell(c,d*22+a+6,-4,14,7,mix(C,0x201030,.35),4)
    c.scale(1+sq,1-sq); y0=-L-h; q=sin(t*3+seed)*6
    A={'idle':((w*.5+26,-L-h*.28+q),(-w*.5-26,-L-h*.28-q)),'up':((w*.5+34,y0-6+sin(t*11)*10),(-w*.5-34,y0-6-sin(t*11)*10)),'hold':((w*.5+44,-L-h*.5),(-w*.5-24,-L-h*.25)),'hips':((w*.5+4,-L-h*.2),(-w*.5-4,-L-h*.2)),'offer':((w*.5+54,-L-h*.62+sin(t*6)*8),(-w*.5-26,-L-h*.3)),'shy':((w*.2,-L-h*.16),(-w*.2,-L-h*.16)),'face':((w*.22,-L-h*.62),(-w*.22,-L-h*.62))}[arms]
    F_=arms in('shy','face')
    def ar(i): S_=((1,-1)[i]*w*.48,-L-h*.42); limbq(c,S_,((S_[0]+A[i][0])/2+(1,-1)[i]*10,max(S_[1],A[i][1])+8),A[i],9,mix(C,0x201030,.2),8); circ(c,*A[i],9,mix(C,0xFFFFFF,.35),4)
    if not F_: [ar(i) for i in(0,1)]
    rr(c,-w/2+8,y0-7,w-2,h+2,5,0xFFF6E0,5); [c.drawLine(-w/2+14,y0-4+i*2.5,w/2+2,y0-4+i*2.5,K(0xE0CFA8,1.5)) for i in range(2)]
    rr(c,-w/2,y0,w,h,8,C,6); c.drawRect(skia.Rect.MakeLTRB(-w/2+3,y0+3,-w/2+18,-L-3),F(mix(C,0x201030,.28))); c.drawRoundRect(skia.Rect.MakeLTRB(-w/2+26,y0+9,w/2-9,-L-9),6,6,K(mix(C,0xFFFFFF,.45),3))
    fx=9; fy=y0+h*.42
    if k in BK: icon(c,k,fx,-L-h*(.17 if k!='blue' else .13),.6 if k!='blue' else .42)
    if awake>.05:
        [c.drawOval(skia.Rect.MakeLTRB(fx+d*32-9,fy+10,fx+d*32+9,fy+22),F(0xFF8FA0,.5)) for d in(-1,1)]
        eyes(c,fx,fy-4,21,12*awake+.1,15*awake+.1,emo if awake>.6 else 'closed',t,seed+len(k),look,brow=mix(C,0x100820,.7),bw=5 if emo in('sad','angry','scared','shy') else 0); mouth(c,fx,fy+22,12,talk,emo,teeth=False)
    if k=='cook': shp(c,path(('M',-24,y0+2),('L',-30,y0-26),('C',-62,y0-40,-40,y0-74,-14,y0-62),('C',-4,y0-86,34,y0-80,32,y0-60),('C',62,y0-66,64,y0-34,40,y0-24),('L',36,y0+2),close=True),0xFFFFFF,5)
    if k=='pir':
        shp(c,path(('M',-60,y0+8),('Q',-40,y0-58,8,y0-50),('Q',54,y0-58,72,y0+8),('Q',8,y0-20,-60,y0+8),close=True),0x2A2438,5); c.drawCircle(6,y0-26,9,F(0xFFFFFF)); [c.drawLine(-8,y0-12+d,20,y0-12-d,K(0xFFFFFF,4)) for d in(-4,4)]
        if awake>.05: c.drawLine(-w/2+10,fy-26,w/2-4,fy-6,K(OL,4)); ell(c,fx+21,fy-4,16,17,0x2A2438,3)
        c.save(); c.translate(-w/2+4,y0-8); c.scale(.8,.8); ell(c,-10,-22,16,22,0x4FBF6A,4); circ(c,-6,-48,14,0x4FBF6A,4); shp(c,poly([(-16,-50),(-34,-44),(-16,-40)]),0xFFC928,3); c.drawCircle(-9,-51,3,F(OL)); ell(c,-2,-20,8,14,0xE5484D,3); c.restore()
    if k=='knt':
        shp(c,path(('M',-w/2-6,y0+16),('C',-w/2-4,y0-52,w/2+8,y0-52,w/2+8,y0+16),close=True),0xC9CED8,5); [c.drawLine(-30+i*16,y0-2,-30+i*16,y0+10,K(OL,5)) for i in range(6)]; z=sin(t*5)*6; shp(c,path(('M',2,y0-34),('C',6,y0-92,-40,y0-104,-70+z,y0-74),('C',-46,y0-76,-30,y0-60,-14,y0-34),close=True),0xE5484D,5)
    if k=='blue': c.drawPath(path(('M',w/2-16,-L),('L',w/2-16,-L+20),('L',w/2-22,-L+30)),K(0xFFD23F,7))
    if F_: [ar(i) for i in(0,1)]
    if hold: leaf(c,A[0][0]+14,A[0][1]-30,8+sin(t*4)*4,.62,hold,t)
    c.restore()
# ------------------------------------------------ places
SHV=(130,250,370,490,610,730)
def shelf(c,x0,x1,seed,gap=None,mess=0):
    rr(c,x0-26,70,x1-x0+52,760,10,0x7A4A34,7); c.drawRect(skia.Rect.MakeLTRB(x0,96,x1,806),F(0x4A2C26))
    for j,y in enumerate(SHV):
        x=x0+6; i=0
        while x<x1-20:
            w=16+16*h01(seed,j,i); h=66+30*h01(seed,j,i,1); g=gap and j==0 and gap[0]<x+w and x<gap[1]
            if not g and h01(seed,j,i,3)>.07: cc=(0xC8553D,0x4E7FA8,0x8A5AA8,0xD98A3A,0x4E9A86,0xB8475F,0xE8C468,0x5B6CC0)[int(h01(seed,j,i,2)*8)%8]; rr(c,x,y+88-h,w,h,3,cc,3); c.drawLine(x+3,y+88-h+16,x+w-3,y+88-h+16,K(mix(cc,0xFFFFFF,.55),4)); c.drawLine(x+3,y+88-16,x+w-3,y+88-16,K(mix(cc,0xFFFFFF,.4),3))
            x+=w+1; i+=1
        rr(c,x0-6,y+88,x1-x0+12,16,3,0x9A6244,5)
def lib(c,day):
    c.drawRect(skia.Rect.MakeLTRB(-10,-400,LW+10,830),grad(0,830,(0x2F6F6A,0x3F8A7E))); [flower(c,40+i*130+(j%2)*65,60+j*110,7,0x4E9C8E) for i in range(21) for j in range(8)]
    c.drawRect(skia.Rect.MakeLTRB(-10,830,LW+10,2600),F(0xB9794C)); c.drawLine(-10,830,LW+10,830,K(OL,7)); [c.drawLine(-10,830+i*i*11,LW+10,830+i*i*11,K(0x96603A,4)) for i in range(1,6)]
    for i in range(60): a=h01(77,i)*LW; j=int(h01(78,i)*5); y=830+j*j*11; c.drawLine(a,y,a,y+(2*j+1)*11,K(0x96603A,4))
    shelf(c,60,820,3); shelf(c,1330,2130,8,gap=(1650,1800))
    # window
    p=path(('M',930,560),('L',930,300),('C',930,150,1220,150,1220,300),('L',1220,560),close=True); c.drawPath(p,F(0x9ADCF5 if day else 0x1C2456)); c.save(); c.clipPath(p,True)
    if day: [c.drawCircle(1000+i*70,520+(i%2)*20,60,F(0x7CC36A)) for i in range(4)]; fluffy(c,1090,330,.7,0xFFFFFF)
    else: glow(c,1120,310,150,0xFFF3C4,.5); c.drawCircle(1120,310,44,F(0xFFF3C4)); [c.drawCircle(940+h01(9,i)*270,190+h01(9,i,1)*360,2.5,F(0xFFFFFF)) for i in range(18)]
    c.restore(); c.drawPath(p,K(0x7A4A34,20)); c.drawLine(1075,196,1075,560,K(0x7A4A34,10)); c.drawLine(930,390,1220,390,K(0x7A4A34,10)); rr(c,900,556,350,26,8,0x9A6244,6)
    rr(c,900,600,350,20,6,0xB8475F,5); rr(c,900,618,350,120,14,0xB8475F,6); rr(c,890,730,370,100,10,0x9A6244,6)   # window seat
    # door, sign, clock
    rr(c,2230,300,290,532,22,0x9A6244,8); rr(c,2256,326,238,506,14,0xC8553D,6); [rr(c,2280,350+k*240,190,210,10,0xD96A50,5) for k in(0,1)]; circ(c,2470,600,13,0xF2C230,4)
    rr(c,2240,206,270,70,10,0xF7E9C8,6); lt(c,LIB,2375,254,44 if CL=='en' else 40)
    # rug
    ell(c,1230,1000,620,96,0xB8475F,6); ell(c,1230,1000,540,78,0xF2C98A,0); ell(c,1230,1000,460,62,0xB8475F,0)
def deskL(c,x,y):
    rr(c,x-190,y-164,380,26,8,0xC9905C,6); rr(c,x-172,y-138,344,138,8,0x9A6244,6); rr(c,x-60,y-110,120,60,6,0xB07A4E,5); circ(c,x,y-80,7,0xF2C230,3)
    c.drawLine(x+130,y-164,x+130,y-230,K(0xC9973A,8)); shp(c,path(('M',x+76,y-226),('Q',x+130,y-290,x+184,y-226),close=True),0x4E9A66,5); [rr(c,x-170+q,y-188-i*24,96-i*12,24,3,cc,4) for i,(q,cc) in enumerate(((0,0xC8553D),(8,0x4E7FA8),(2,0xE8C468)))]
def bedr(c):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,860),F(0x5B6CB8)); [flower(c,60+i*150+(j%2)*75,90+j*120,8,0x7484CC) for i in range(14) for j in range(7)]; c.drawRect(skia.Rect.MakeLTRB(-300,860,2300,2600),F(0x8A5A44)); c.drawLine(-300,860,2300,860,K(OL,7))
    rr(c,1500,180,240,300,14,0x20285C,9); c.drawCircle(1680,265,34,F(0xFFF3C4)); [c.drawCircle(1520+h01(9,i)*200,195+h01(9,i,1)*260,3,F(0xFFFFFF)) for i in range(9)]; c.drawLine(1620,184,1620,476,K(OL,7)); c.drawLine(1504,330,1736,330,K(OL,7))
    rr(c,1420,640,280,20,6,0xB07A4E,5); [rr(c,1440+i*34,570+(i%2)*8,30,70-(i%2)*8,3,PC[i%6],4) for i in range(5)]; circ(c,1660,614,26,0xE5484D,5)
def bed2(c,x,y): rr(c,x-360,y-330,44,330,14,0xB07A4E,7); rr(c,x+340,y-210,40,210,14,0xB07A4E,7); rr(c,x-320,y-130,670,100,12,0xFFFFFF,7); rr(c,x-312,y-206,170,84,30,0xFFFFFF,6)
def quilt(c,x,y,w=440): p=path(('M',x-90,y-176),('Q',x+90,y-226,x+w-90,y-166),('L',x+w-86,y-24),('L',x-90,y-24),close=True); c.drawPath(p,F(0x5FB0D8)); c.save(); c.clipPath(p,True); [c.drawRect(skia.Rect.MakeXYWH(x-90+i*70,y-220+j*66,70,66),F(PC[(i*2+j)%6],.8)) for i in range(8) for j in range(4)]; c.restore(); c.drawPath(p,K(OL,6))
def study(c):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,860),F(0xC98AA0)); [c.drawRect(skia.Rect.MakeXYWH(i*120-300,-300,60,1160),F(0xFFFFFF,.08)) for i in range(22)]; c.drawRect(skia.Rect.MakeLTRB(-300,860,2300,2600),F(0x7A4A44)); c.drawLine(-300,860,2300,860,K(OL,7))
    rr(c,1330,240,230,280,8,0xC9973A,7); rr(c,1354,264,182,232,4,0x7FA08A,5); c.save(); c.clipRect(skia.Rect.MakeXYWH(1357,267,176,226)); char(c,'mayor',1445,640,.85,1,.8,pose='hips',shadow=False); c.restore(); ell(c,960,985,560,80,0xE8C468,6)
def kitch(c):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,860),F(0xF5E3A3)); [c.drawRect(skia.Rect.MakeXYWH(-300+i*100+(j%2)*50,440+j*50,96,46),F(0xFFFFFF if (i+j)%2 else 0x9ED8C8)) for i in range(27) for j in range(8)]; c.drawRect(skia.Rect.MakeLTRB(-300,860,2300,2600),F(0xC98A5A)); c.drawLine(-300,860,2300,860,K(OL,7))
    rr(c,1160,560,420,300,10,0xE9EDF4,7); rr(c,1200,650,340,170,12,0x4A5A78,6); [circ(c,1200+i*80,604,14,0xE5484D,4) for i in range(5)]; rr(c,300,250,420,24,6,0xB07A4E,5); [rr(c,330+i*90,170+(i%2)*16,58,80-(i%2)*16,10,PC[i%6],5) for i in range(4)]
IM=images({'libd':lambda:surf(LW,max(H,1080),lambda c:lib(c,1),True),'libn':lambda:tint(lambda c:lib(c,0),LW,0x7C84CC),'bedr':lambda:surf(1920,max(H,1080),lambda c:(bedr(c)),True),'study':lambda:surf(1920,max(H,1080),study,True),'kitch':lambda:surf(1920,max(H,1080),kitch,True)})
def room(c,k): wld(c); c.drawImage(IM(k),0,0,LIN)
def L_(c,S,t,day=1,ladder=None):
    """the library, inside"""
    wld(c); c.drawRect(skia.Rect.MakeLTRB(-400,-1600,LW+400,4),F(0x2F6F6A if day else 0x173955)); c.drawImage(IM('libd' if day else 'libn'),0,0,LIN)
    if ladder is not None:
        x=ladder
        for q in(0,90): c.drawLine(x+q-30,985,x+q+20,110,K(OL,20)); c.drawLine(x+q-30,985,x+q+20,110,K(0xE9C46A,11))
        [c.drawLine(x-24+i*5.6,930-i*98,x+66+i*5.6,930-i*98,K(OL,15)) or c.drawLine(x-24+i*5.6,930-i*98,x+66+i*5.6,930-i*98,K(0xE9C46A,8)) for i in range(9)]
    if not day: glow(c,1120,760,700,0x9FB4FF,.16)
def lantern(c,x,y,s=1.,t=0): c.save(); c.translate(x,y); c.scale(s,s); glow(c,0,28,230+8*sin(t*9),0xFFD978,.7); c.drawArc(skia.Rect.MakeLTRB(-20,-30,20,20),180,180,False,K(OL,6)); rr(c,-24,-4,48,12,4,0xC8443A,4); rr(c,-20,8,40,44,6,0xFFF0A8,5); rr(c,-26,52,52,12,4,0xC8443A,4); c.restore()
def candle(c,h,t): x,y=h; glow(c,x+4,y-70,240,0xFFD978,.65); ell(c,x+4,y-6,30,9,0xC9973A,4); rr(c,x-6,y-56,20,50,4,0xFFF6E0,4); z=1+.1*sin(t*13); shp(c,path(('M',x+4,y-56),('Q',x+18,y-72*z,x+4,y-92*z),('Q',x-10,y-72*z,x+4,y-56),close=True),0xFFB03A,3)
def openbk(c,h,col=0x8A5AA8,s=1.): c.save(); c.translate(h[0]+10,h[1]-24); c.scale(s,s); shp(c,path(('M',0,34),('L',-66,22),('L',-66,-56),('L',0,-42),('L',66,-56),('L',66,22),close=True),col,5); shp(c,path(('M',0,26),('Q',-30,8,-58,14),('L',-58,-60),('Q',-30,-66,0,-48),('Q',30,-66,58,-60),('L',58,14),('Q',30,8,0,26),close=True),0xFFFDF2,4); c.drawLine(0,-48,0,26,K(OL,3)); c.restore()
def backbk(c,h,col=0x8A5AA8,s=1.): c.save(); c.translate(h[0]-6,h[1]-24); c.scale(s,s); shp(c,path(('M',0,-46),('L',-62,-58),('L',-62,22),('L',0,34),('L',62,22),('L',62,-58),close=True),col,5); c.drawLine(0,-46,0,34,K(OL,6)); c.restore()
# ------------------------------------------------ the story of the fox and the moon
def fox(c,x,y,s,t,face=1,walk=None,emo='happy',look=(.3,-.2),talk=0,sleep=False,hat=0,veil=0):
    O=0xF0843C; c.save(); c.translate(x,y); c.scale(s*face,s)
    if sleep:
        ell(c,0,-34,80,38,O,6); shp(c,path(('M',-70,-24),('C',-90,20,40,26,70,-8),('C',30,4,-20,-4,-40,-34),close=True),0xFFF3E0,5); c.translate(44,-46); hs=1
    else:
        q=sin(t*4)*8; shp(c,path(('M',-44,-50),('C',-110,-40,-130+q,-110,-96+q,-140),('C',-84,-100,-60,-90,-36,-72),close=True),O,6); shp(c,path(('M',-117+q,-100),('Q',-116+q,-128,-96+q,-140),('Q',-90+q,-118,-84+q,-108),close=True),0xFFFFFF,4)
        for i,dx in enumerate((-34,-14,16,34)): a=sin(walk+i*pi*.75)*16 if walk is not None else 0; c.drawLine(dx,-34,dx+a,-4,K(OL,18)); c.drawLine(dx,-34,dx+a,-6,K(0x6A3A2A,10))
        ell(c,0,-54,56,32,O,6); ell(c,14,-46,30,18,0xFFF3E0,0); rr(c,22,-88,44,18,8,0x4FA6A0,4); shp(c,poly([(26,-76),(8+q*.5,-46),(30+q*.5,-42),(42,-74)]),0x4FA6A0,4); c.translate(48,-112)
    for d in(-1,1): shp(c,poly([(d*14-14,-26),(d*30-6,-66),(d*24+14,-20)]),O,5); c.drawPath(poly([(d*20-8,-30),(d*29-4,-52),(d*22+6,-26)]),F(0x6A3A2A))
    shp(c,path(('M',-42,-12),('C',-40,-44,40,-44,46,-12),('C',44,16,20,26,8,32),('C',-6,26,-38,16,-42,-12),close=True),O,6); c.drawPath(path(('M',-34,2),('Q',-8,-4,4,16),('Q',18,-4,42,2),('C',36,18,20,24,8,30),('C',-4,24,-26,18,-34,2),close=True),F(0xFFF3E0)); ell(c,9,24,8,6,0x3A2024,0)
    eyes(c,4,-10,19,9,12,'closed' if sleep else emo,t,4,look,bw=0)
    if talk or emo=='laugh': c.drawPath(path(('M',0,34),('Q',9,42+talk*8,18,34)),K(OL,4))
    if hat: rr(c,-26,-64,60,12,5,0xFFFFFF,4)
    if veil: shp(c,path(('M',-40,-34),('Q',4,-74,50,-34),('Q',4,-46,-40,-34),close=True),0xFFFFFF,5); [flower(c,-24+i*18,-50-(i in(1,2))*8,7,PC[i]) for i in range(4)]
    c.restore()
def moonm(c,x,y,r,t,emo='happy',talk=0.,look=(-.3,.4),ex=None,rot=0):
    glow(c,x,y,r*2.1,0xFFF3C4,.55); c.save(); c.translate(x,y+sin(t*1.2)*6); c.rotate(rot); c.scale(r/100,r/100); circ(c,0,0,100,0xFFF0B8,5); c.save(); p=skia.Path(); p.addCircle(0,0,98); c.clipPath(p,True); [c.drawCircle(a,b,q,F(0xEAD68E)) for a,b,q in((-62,-44,18),(58,-58,12),(70,40,20),(-50,64,13))]; c.restore()
    [c.drawOval(skia.Rect.MakeLTRB(d*52-15,14,d*52+15,32),F(0xFF9A8A,.5)) for d in(-1,1)]; eyes(c,0,-8,32,16,22,emo,t,2,look,bw=0); mouth(c,0,34,20,talk,emo,teeth=False)
    if ex=='bake': shp(c,path(('M',-46,-84),('L',-54,-124),('C',-100,-140,-70,-190,-28,-172),('C',-8,-206,44,-196,44,-168),('C',90,-176,92,-128,56,-120),('L',48,-84),close=True),0xFFFFFF,5)
    if ex=='gold': shp(c,path(('M',-104,-62),('Q',-70,-158,0,-146),('Q',70,-158,104,-62),('Q',0,-104,-104,-62),close=True),0x2A2438,5); c.drawLine(-90,-46,90,-14,K(OL,6)); ell(c,32,-8,26,27,0x2A2438,4); c.drawCircle(0,-118,11,F(0xFFFFFF))
    if ex=='wed': shp(c,poly([(-44,-88),(-52,-168),(52,-168),(44,-88)]),0x2E2440,5); ell(c,0,-86,76,15,0x2E2440,5); shp(c,poly([(0,104),(-40,84),(-40,126)]),0xE5484D,5); shp(c,poly([(0,104),(40,84),(40,126)]),0xE5484D,5)
    c.restore()
def pic(c,t,fn,left=None):
    """an open storybook that fills the screen; fn draws the picture"""
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x3A3270,0x6A4A7A))); m=40; T_,B_=(330,1500) if VERT else (40,1040)
    rr(c,m-14,T_-10,W-2*m+28,B_-T_+26,22,0x4A78D8,8); [rr(c,m+i*4,T_+i*3,W-2*m-i*8,B_-T_-i*2,16,0xFFF6E0,3,0xD8C8A0) for i in range(3)]
    R=skia.Rect.MakeLTRB(m+38,T_+34,W-m-38,B_-34); p=skia.Path(); p.addRoundRect(R,26,26); c.save(); c.clipPath(p,True); c.translate(W/2,(T_+B_)/2); z=1.15 if VERT else 1; c.scale(z,z); c.translate(-960,-540); fn(); c.restore(); c.drawPath(p,K(0xC9B07A,7)); q=skia.Paint(Shader=skia.GradientShader.MakeLinear([(W/2-70,0),(W/2+70,0)],[0x003A2A3F,0x443A2A3F,0x003A2A3F])); c.drawRect(skia.Rect.MakeLTRB(W/2-70,T_,W/2+70,B_),q)
def nsky(c,t,a=0x18204E,b=0x5A62B0): c.drawRect(skia.Rect.MakeLTRB(-200,-300,2200,1500),grad(0,1000,(a,b))); [c.drawPath(poly([(X+cos(j*pi/4)*z*(1 if j%2==0 else .35),Y+sin(j*pi/4)*z*(1 if j%2==0 else .35)) for j in range(8)]),F(0xFFF3C4,.9)) for X,Y,z in((h01(41,i)*1920,h01(42,i)*620,6+7*abs(sin(t*1.5+i))) for i in range(34))]
def phill(c,x,y,w,h,col): shp(c,path(('M',x-w,1500),('C',x-w*.5,y,x-w*.3,y-h*.1,x,y-h*.1),('C',x+w*.3,y-h*.1,x+w*.5,y,x+w,1500),close=True),col,6); [flower(c,x-w*.3+i*w*.15,y+70+(i%2)*60,8,0xC8D4FF) for i in range(5)]
def peak(c): shp(c,path(('M',300,1500),('L',820,560),('Q',900,470,1000,560),('L',1600,1500),close=True),0x6A78C8,7); shp(c,path(('M',700,776),('L',820,560),('Q',900,470,1000,560),('L',1130,778),('Q',1070,720,1020,790),('Q',960,720,900,800),('Q',840,716,790,790),('Q',750,730,700,776),close=True),0xFFFFFF,6)
def story(c,S,t,mode,q=0,**k):
    def f():
        nsky(c,t)
        if mode=='start': moonm(c,1440,250,96,t); phill(c,1500,820,900,60,0x3F6A8E); phill(c,560,860,1000,80,0x4E8A86); fox(c,640,880,1.9,t,look=(.6,-.6)); zq=back(q/.5); c.save(); c.translate(1010,420); c.scale(max(.01,zq*.9),max(.01,zq*.9)); [circ(c,a,b,r,0xFFFFFF,5) for a,b,r in((-210,250,14),(-170,190,24))]; [c.drawCircle(a,b,r+5,F(OL)) for a,b,r in((-90,40,80),(0,-10,96),(100,30,84),(20,70,80))]; [c.drawCircle(a,b,r,F(0xFFFFFF)) for a,b,r in((-90,40,80),(0,-10,96),(100,30,84),(20,70,80))]; rr(c,-70,30,150,46,10,0xB07A4E,5); c.drawCircle(-34,14,28,F(0xFFE27A)); rr(c,-10,10,86,40,10,0x9A7BE8,4); c.restore()
        elif mode=='walk':
            moonm(c,1500,220,80,t); c.save(); c.translate(-q*170,0); [phill(c,200+i*430,760+(i%2)*60,460,60,(0x3F6A8E,0x4E8A86,0x5A78B0)[i%3]) for i in range(7)]; c.restore(); fox(c,900,812-60*abs(sin(q*1.3)),1.6,t,walk=t*9,look=(.6,-.3))
        elif mode=='sea':
            moonm(c,420,220,84,t,look=(.4,.5)); X=700+q*110; Y=760+sin(t*1.8)*18; c.drawLine(420,470,420,500,K(0xFFF3C4,1)); [c.drawPath(path(('M',-200,Y_),*[('Q',-200+j*160+80+sin(t*1.5+i)*30,Y_-34,-200+(j+1)*160+sin(t*1.5+i)*30,Y_) for j in range(16)],('L',2400,1500),('L',-200,1500),close=True),F(cc)) for i,(Y_,cc) in enumerate(((740,0x4A68B8),))]
            c.save(); c.translate(X,Y); c.rotate(sin(t*1.8)*6); fox(c,-6,-20,1.25,t,look=(.5,-.3)); shp(c,path(('M',-150,-70),('L',150,-70),('Q',140,80,0,84),('Q',-140,80,-150,-70),close=True),0xFFFFFF,7); c.drawPath(path(('M',148,-46),('Q',220,-50,206,4),('Q',190,40,124,30)),K(OL,30)); c.drawPath(path(('M',148,-46),('Q',220,-50,206,4),('Q',190,40,124,30)),K(0xFFFFFF,17)); [flower(c,-90+i*60,4,12,PC[i]) for i in range(4)]; c.restore()
            [c.drawPath(path(('M',-200,Y_),*[('Q',-200+j*160+80+sin(t*1.5+i)*30,Y_-34,-200+(j+1)*160+sin(t*1.5+i)*30,Y_) for j in range(16)],('L',2400,1500),('L',-200,1500),close=True),F(cc)) for i,(Y_,cc) in enumerate(((820,0x5A7CCB),(910,0x6A90DA)))]; [(ell(c,1300+i*140,930+30*sin(t*2+i),34,16,(0xF08A3C,0xF2668B,0xFFC928)[i],5),shp(c,poly([(1270+i*140,930+30*sin(t*2+i)),(1244+i*140,912+30*sin(t*2+i)),(1244+i*140,948+30*sin(t*2+i))]),(0xF08A3C,0xF2668B,0xFFC928)[i],5)) for i in range(3)]
        else:
            z=k.get('zm',1.); c.translate(1080,430); c.scale(z,z); c.translate(-1080,-430); low=k.get('low',1.); peak(c); mx,my=lerp(1500,1270,low),lerp(150,330,low); moonm(c,mx,my,lerp(110,205,low),t,k.get('memo','happy'),k.get('talk',0),(-.6,.3),k.get('ex'),rot=-10*low)
            fx,fy=lerp(560,905,k.get('up',1.)),lerp(1080,534,k.get('up',1.)); fox(c,fx,fy,1.35,t,1,walk=t*9 if k.get('up',1.)<1 else None,emo=k.get('femo','happy'),look=(.6,-.3),sleep=k.get('sleep',False),veil=k.get('ex')=='wed')
            if k.get('ex')=='bake': [c.drawPath(path(('M',1130+i*90,90),('Q',1150+i*90,50,1130+i*90,10)),K(0xFFFFFF,9,.7)) for i in range(4)]; rr(c,1020,540,480,60,14,0x4A5A78,7); [shp(c,path(('M',1060+i*70,540),('Q',1080+i*70,500+10*sin(t*9+i),1090+i*70,470+14*sin(t*11+i)),('Q',1106+i*70,510,1110+i*70,540),close=True),0xFF9A3A,4) for i in range(6)]
            if k.get('ex')=='gold': [circ(c,700-i*34+(i%3)*22,640+i*52,17,0xFFD23F,5) for i in range(9)]; fx
            if k.get('ex')=='wed': treat(c,560,760,2.4); hearts(c,1000,420,t%3+1.5,7); [(c.drawCircle((h01(i,3)*1920),((t*160+h01(i,4)*1100)%1100),8,F(PC[i%6]))) for i in range(30)]
    pic(c,t,f)
# ------------------------------------------------ helpers for scenes
def bk(c,S,t,k,x,y=985,s=1.25,emo='happy',arms='idle',look=(.2,0),**kw):
    X=S.tr(t,x) if isinstance(x,list) else x; X2=S.tr(t+.02,x) if isinstance(x,list) else x; v=(X2-X)/.02; w=kw.pop('walk',None)
    if abs(v)>20: w=t*11; kw['face']=1 if v>0 else -1
    g=lambda q:S.st(t,q) if isinstance(q,list) else q; Y=S.tr(t,y) if isinstance(y,list) else y; hd=kw.pop('hold',None); fc=kw.pop('face',1); book(c,k,X,Y,s,t,g(emo),S.talk(k,t),g(look),g(fc),w,g(arms),hold=g(hd),**kw)
def extras(c,t,L,emo='happy',arms='idle',**k): [book(c,'x',x,y,s,t,emo,0,(.2*(1 if i%2 else -1),0),1 if i%2 else -1,t*10+i if k.get('walk') else None,arms if arms!='mix' else('up','hold','offer','hips')[(i+int(t/1.7))%4],hold=(('cook','pir','knt','x')[i%4] if k.get('hold') else None),seed=i+3,sq=k.get('sq',0)*abs(sin(t*7+i))) for i,(x,y,s) in enumerate(L)]
def shh(c,x,y,q,z=110):
    if 0<q<1.1: ltitle(c,SHH,x,y,z,0xFFFFFF,back(q/.18)*(1+.02*sin(q*40)),26,-6)
def kids(c,S,t,mx,tx,y=985,s=1.12,**k):
    for n,x,q in(('toby',tx,k.get('T',{})),('mina',mx,k.get('M',{}))): A(c,S,t,n,x,y,s,**q)
NT=skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xffC4C8EE,skia.BlendMode.kModulate))
def swirl(c,t,n,a=1.,x0=1230,y0=520,R=900,seed=0):
    for i in range(n): an=t*(1.2+h01(i,seed))+i*2.4; r=R*(.2+.8*h01(i,seed,2)); leaf(c,x0+cos(an)*r,y0+sin(an)*r*.42+sin(t*2+i)*40,t*160+i*50,.6+.5*h01(i,7),('cook','pir','knt','x',None)[i%5],t)
FL=[(420+h01(91,i)*1700,900+h01(92,i)*140,h01(93,i)*360,('cook','pir','knt','x',None)[i%5]) for i in range(70)]
def floor(c,t,k=1.,lo=0,hi=70): [leaf(c,x,y,r,.62,ic) for i,(x,y,r,ic) in enumerate(FL) if lo<=i<hi*k]
# ------------------------------------------------ scenes
def s01(c,S,t):
    T=S.T; tu,ch,cr,so,ti=map(T,('turn','chair','crash','soup','title'))
    if t<ch:
        cam(c,S.tr(t,[(0,(960,560,1.)),(0,(860,600,1.3),5),('L1-.1',(800,600,1.55),.6),('L2-.1',(1010,610,1.7),.4),('turn',(800,600,1.75),.4),('E3+.2',(930,600,1.35),.5),('L4-.1',(1010,610,1.8),0)])); room(c,'bedr'); lay_=0; glow(c,560,430,420,0xFFE3A0,.55)
        rr(c,380,700,120,285,8,0xB07A4E,6); c.drawLine(440,700,440,630,K(0xC9973A,10)); shp(c,path(('M',386,630),('L',406,540),('L',474,540),('L',494,630),close=True),0xFFE08A,6); bed2(c,880,985)
        char(c,'toby',760,862,1.2,1,t,sit=True,shadow=False,pose='hold',emo=S.st(t,[(0,'happy'),('L1+1','surprised'),('L1+3.4','scared'),('turn','happy'),('L3','surprised'),('E3','surprised'),('L4','shy')]),talk=S.talk('toby',t),look=S.st(t,[(0,(.5,.6)),('L2',(.8,0)),('turn',(.5,.6)),('E3+.2',(.8,-.1))]),hold=lambda c,h:backbk(c,h,0x8A5AA8,.95))
        if tu<t<tu+.8: k=(t-tu)/.8; leaf(c,850+80*sin(k*pi),770-90*sin(k*pi),k*120,.6,'knt')
        quilt(c,880,985); puffat(c,S,t,1130,700,.95,[(0,'happy'),('L1+2','scared'),('L2','surprised'),('turn','happy'),('L4','surprised')],face=-1,look=(.6,.1),arms=[(0,'idle'),('L1+2','face'),('L2','up'),('turn','idle')]); c.restore()
    elif t<so:
        q=t-cr; cam(c,S.tr(t,[(ch,(960,600,1.2)),('L6-.1',(960,620,1.5),.6),('E6-.6',(960,560,1.9),.2),('crash+.15',(960,680,1.3),.15)]),14*max(0,1-abs(t-cr-.3)/.3),t); room(c,'study'); fell=q>.2; y=985
        c.save(); c.translate(960,985); 
        if not fell: [c.drawLine(d*74,-120,d*84,0,K(OL,22)) or c.drawLine(d*74,-120,d*84,0,K(0xB07A4E,12)) for d in(-1,1)]; rr(c,-100,-136,200,26,8,0xC9905C,6); rr(c,-104,-330,26,200,8,0xB07A4E,6)
        else: [(c.save(),c.translate(a,-16),c.rotate(r),rr(c,-60,-12,120,24,8,0xB07A4E,6),c.restore()) for a,r in((-190,-20),(180,14),(-60,4),(250,-40))]
        c.restore()
        if not fell: seat(c,S,t,'mayor',970,846,1.2,pose=[(0,'hold'),('E6-.5','face')],emo=[(0,'happy'),('E6-.7','surprised')],look=[(0,(.5,.5)),('E6-.6',(0,0))]); openbk(c,(1080,800),0x2F6F8E,.9)
        else: flat(c,S,t,'mayor',930,1000,1.2,pose='shrug',emo='surprised' if q<.8 else 'sad',look=(.1,-.2)); ltitle(c,CR,1010,340,130,0xFFE066,back((q-.2)/.2),28,-7) if q<1.6 else None; poof(c,960,960,q-.2,170,0xE8D8C0)
        c.restore()
    elif t<ti:
        cam(c,S.tr(t,[(so,(1100,600,1.25)),('L7+2',(1040,590,1.5),1.),('L8-.1',(1040,600,1.2),.8)])); room(c,'kitch'); pir=t>T('L7')+rng(S,'L7','E7')*.42
        XH['bob']=phat if pir else None; XH.pop('bob') if not pir else None; A(c,S,t,'bob',960,985,1.22,pose='hold',emo=[(0,'happy'),('E7-.9','laugh'),('E7+.8','surprised')],face=1,look=(.6,.3)); XH.pop('bob',None)
        rr(c,1240,470,260,110,16,0x5A6D7C,7); ell(c,1370,472,130,24,0xF2C04A,6); [c.drawCircle(1290+i*40,470-14*abs(sin(t*5+i)),8,F(0xFFE27A)) for i in range(5)]; a=sin(t*4)*50; c.drawLine(1370+a,466,1330+a*.4,330,K(OL,17)); c.drawLine(1370+a,466,1330+a*.4,330,K(0xE9C46A,9)); [c.drawPath(path(('M',1310+i*60,420-((t*50+i*30)%90)),('Q',1330+i*60,395-((t*50+i*30)%90),1310+i*60,370-((t*50+i*30)%90))),K(0xFFFFFF,9,.6)) for i in range(3)]; openbk(c,(1110,800),0xE86A4A,.8); c.restore()
    else:
        q=t-ti; cam(c,(1200,538,1.)); L_(c,S,t,0); c.restore(); k=max(0,1-q/.7)*600; w=W/2
        [book(c,n,w+x,1050+k,z,t,'laugh' if q>3 else 'happy',.6*abs(sin(t*7+x)) if q>1.5 else 0,(.3,0),f,arms=a) for n,x,z,f,a in(('cook',-640,1.9,1,'up'),('pir',-330,1.9,1,'hips'),('knt',330,1.9,-1,'up'),('blue',0,1.7,1,'idle'))]; char(c,'toby',w+660,1090+k,1.3,-1,t,pose='face',emo='surprised',shadow=False)
        swirl(c,t,9,1,w,300,820,2) if q<2.4 else None; title(c,q-.5,TITLE[0],200,170,0xFFFFFF,.06,34); title(c,q-1.,TITLE[1],385,158,0xFFD23F,.05,34)
    iris(c,t,S.dur)
def rng(S,a,b): return S.T(b)-S.T(a)
def phat(c,C,t,talk,emo): shp(c,path(('M',-86,-34),('Q',-50,-126,8,-116),('Q',66,-126,104,-34),('Q',8,-72,-86,-34),close=True),0x2A2438,5); c.drawCircle(8,-82,10,F(0xFFFFFF)); [c.drawLine(-12,-64+d,28,-64-d,K(0xFFFFFF,4)) for d in(-5,5)]
def s02(c,S,t):
    T=S.T; s1,s2,qk,du=map(T,('shh1','shh2','quack','dust'))
    cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1200,570,1.15),5),('L1-.1',(940,620,1.6),.8),('L2-.1',(1330,610,1.6),0),('shh1',(940,610,1.75),0),('L4-.1',(1330,620,1.75),0),('L5-.1',(1560,610,1.6),.4),('shh2',(940,610,1.75),0),('quack',(1760,800,1.9),0),('L7-.1',(940,630,1.7),0),('E7+.3',(1760,800,1.9),0),('L8-.1',(960,610,1.6),0),('dust',(940,590,1.9),.5),('L11-.1',(560,650,1.6),.4),('L12-.1',(860,610,1.5),.4),('L13-.1',(520,650,1.6),0),('L14-.1',(900,610,1.6),0)]),4*(T('L9')+1.2<t<T('E9')+.8),t,ww=LW); L_(c,S,t,1,ladder=1880)
    wh=lambda a,b:a<t<b
    if t<s2+9: pass
    H_(c,S,t,900,985,1.16,face=[(0,1),('L11-.1',-1)],pose=[(0,'idle'),('L1','think'),('shh1','think'),('E3','hips'),('shh2','think'),('L7','open'),('L8','shrug'),('dust','face'),('L10','hips'),('L12','up'),('L12+1.8','shy'),('L14','think')],emo=[(0,'happy'),('shh1','angry'),('E3','happy'),('shh2','angry'),('L7','happy'),('L8','sad'),('dust','surprised'),('L9+1','closed'),('L10','happy'),('L12','scared'),('L14','happy')],look=(.4,0),lean=(-10*ease((t-T('L9')-1.2)/1.4) if wh(du,T('L10')-.25) else 0))
    deskL(c,1010,1020)
    if wh(du,T('L10')): [c.drawCircle(960+cos(i*1.9+t)*110,560+sin(i*2.3+t*1.3)*90,4+i%3,F(0xFFF3D0,.8)) for i in range(16)]
    A(c,S,t,'mayor',1330,985,1.2,face=-1,pose=[(0,'hold'),('L2','up'),('shh1','shy'),('L4','shrug'),('L5','hips')],emo=[(0,'sad'),('L2','angry'),('shh1','shy'),('L4','shy'),('E4','sad')],look=(.5,0)); rr(c,1236,800,20,70,6,0xB07A4E,4) if t<T('L2') else None
    XH['bob']=phat; A(c,S,t,'bob',1560,985,1.16,face=-1,pose=[(0,'idle'),('L5','up'),('shh2','shy')],emo=[(0,'happy'),('L5','scared'),('shh2','shy'),('L7','happy')],look=(.5,0)); XH.pop('bob')
    duck(c,1770,1000,1.5,t,-1,talk=1 if wh(qk+.1,qk+.4) else 0); [ltitle(c,QK,1780,740,90,0xFFFFFF,back((t-qk-.1)/.15),24,8)] if wh(qk+.1,qk+.9) else None
    A(c,S,t,'mina',440,985,1.13,face=1,pose=[(0,'idle'),('L11','open'),('E11','idle')],emo=[(0,'happy'),('dust','surprised'),('L12','surprised'),('L13','happy')],look=(.6,0)); A(c,S,t,'toby',600,990,1.13,face=1,pose=[(0,'hips'),('L12','face'),('L13','pointup'),('E13','idle')],emo=[(0,'happy'),('L9','surprised'),('L10','happy'),('L12','scared'),('L13','happy'),('L14','laugh')],look=(.6,0)); puffat(c,S,t,300,560,.8,[(0,'happy'),('dust','scared'),('L10','happy'),('L12','scared'),('L13','happy')],look=(.6,.2))
    shh(c,1150,450,t-s1); shh(c,1150,450,t-s2); c.restore(); iris(c,t,S.dur)
def nest(c,S,t,wake=0.,emoT='happy',emoM='happy',look=(.5,0),pT='idle',pM='idle'):
    """the friends on the floor in sleeping bags"""
    for n,x,col,e,p in(('toby',420,0x54B876,emoT,pT),('mina',620,0xFFC928,emoM,pM)):
        char(c,n,x,960,1.08,1,t,sit=True,shadow=False,emo=e,look=look,talk=S.talk(n,t),pose=p); p_=path(('M',x-78,1006),('C',x-90,930,x-50,914,x,912),('C',x+60,908,x+230,936,x+236,976),('Q',x+230,1010,x+180,1010),close=True); shp(c,p_,col,6); [c.drawLine(x-40+i*52,922+i*3,x-46+i*52,1006,K(mix(col,0x201030,.2),5)) for i in range(5)]
def s03(c,S,t):
    T=S.T; wh,ho,ma,gi,fr=map(T,('whisper','hop','market','giggle','freeze'))
    cam(c,S.tr(t,[(0,(1100,560,1.05)),(0,(600,680,1.4),4),('L1-.1',(580,690,1.75),.5),('whisper',(1300,460,1.1),1.2),('L3-.1',(1650,420,1.6),.6),('L3+3',(1500,560,1.05),1.4),('market',(1450,640,1.25),.6),('L4-.1',(1240,730,1.8),.4),('L5-.1',(1560,730,1.8),.3),('L6-.1',(1790,730,1.8),.3),('L7-.1',(1560,730,2.),.25),('L8-.1',(1240,730,1.8),.3),('giggle',(560,680,1.7),0),('freeze',(1450,640,1.2),0)]),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1500,900,700,0xFFD978,.3*clamp(t-ho)) if t>ho else None
    fz=t>fr; tt=fr if fz else t
    # eyes opening on the shelves
    if t>wh:
        for i in range(34):
            x=(100 if i%2 else 1370)+h01(51,i)*680; y=SHV[int(h01(52,i)*6)]+50; d=T('L3')+.6+(0 if i==7 else 1.2 if i==4 else 2.2+h01(53,i)*2.2)
            if t>d and not fz: k=ease((t-d)/.25); bl=0 if (t+i*.7)%3<.12 else 1; [ell(c,x+q*11,y,9,11*k*bl+.1,0xFFFFFF,3) or c.drawCircle(x+q*11+3*sin(t*2+i),y,4.5*k*bl+.01,F(OL)) for q in(-1,1)]
        if t<T('L3')+1: [text(c,'psst',500+i*330,300+(i%3)*110-20*((t*.7+i*.3)%1),int(34+10*(i%2)),0xDDE6FF,10,0x2A2A6F) for i in range(6) if CL=='en' and (t*.7+i*.3)%1<.7]; [ltitle(c,{'hi':'खुसर','pa':'ਘੁਸਰ'}[CL],500+i*330,300+(i%3)*110-20*((t*.7+i*.3)%1),36,0xDDE6FF,1,10) for i in range(6) if CL!='en' and (t*.7+i*.3)%1<.7]
    if t>ho:
        EX=((1000,960,.95),(1110,1030,1.),(1400,940,.9),(1420,1050,1.05),(1680,1050,1.),(1930,950,.95),(2060,1040,1.05),(2200,960,.9))
        for i,(x,y,s) in enumerate(EX): k=clamp((t-ho-i*.22)/.8); yy=lerp(y-560,y,k*k)-(1-abs(2*k-1))*90; book(c,'x',x,yy,s,tt,'surprised' if fz else 'happy',0,(.2,0) if not fz else (-.4,0),1 if i%2 else -1,t*11+i if 0<k<1 else None,('up' if k<1 else 'idle' if fz else ('up','hold','offer','hips')[(i+int(t/1.5))%4]),hold=('cook','pir','knt','x')[i%4] if t>ma and not fz else None,seed=i+3,awake=.001 if fz else 1) if k>0 else None
        for i,(k_,x) in enumerate((('cook',1240),('pir',1560),('knt',1790))):
            k=clamp((t-ho-.4-i*.4)/.8); yy=lerp(400,1000,k*k)-(1-abs(2*k-1))*90
            if k>0: book(c,k_,x,yy,1.3,tt,S.st(t,{'cook':[(0,'happy'),('L4','laugh'),('L5','happy')],'pir':[(0,'happy'),('L6','surprised'),('L7','angry')],'knt':[(0,'happy'),('L6','surprised'),('L7','sad')]}[k_]),0 if fz else S.talk(k_,t),(.3,0),-1 if k_=='knt' else 1,t*11 if k<1 else None,'idle' if fz else S.st(t,{'cook':[(0,'up'),('L4','offer'),('L5','hold'),('L8','offer')],'pir':[(0,'hips'),('L5','offer'),('L6','hold'),('L7','hips')],'knt':[(0,'hold'),('L6','offer'),('E6','hold')]}[k_]),hold=None if fz or t<ma or (k_=='pir' and t>T('L7')) else k_,awake=.001 if fz else 1)
        if t>ma and not fz: rr(c,1130,1010,230,16,4,0xC9905C,4)
    e=S.st(t,[(0,'happy'),('L1','surprised'),('whisper','scared'),('L3','surprised'),('market','happy'),('giggle','laugh'),('freeze','surprised')]); nest(c,S,t,0,S.st(t,[(0,'happy'),('L2','shy'),('whisper','scared'),('L3','surprised'),('giggle','laugh'),('freeze','shy')]),e,(.7,-.2) if t>wh else (.5,0),pM=S.st(t,[(0,'idle'),('L3','face'),('giggle','face')]))
    puffat(c,S,t,250,700,.82,[(0,'happy'),('L1','scared'),('L3','surprised'),('market','laugh'),('L9+1','shy'),('freeze','shy')],look=(.7,.1),col=0xE4E8FF,arms=[(0,'idle'),('L9+1','face')]); c.restore(); iris(c,t,S.dur)
def s04(c,S,t):
    T=S.T; gu,up=map(T,('giveup','up')); aw=t>gu+.1; pk=T('L1')-.1
    if t<up+1.5:
        cam(c,S.tr(t,[(0,(1300,620,1.1)),('L1-.1',(1560,740,1.9),0),('L2-.1',(850,680,1.6),0),('L3-.1',(1560,740,1.9),0),('giveup',(1450,660,1.2),.3),('L4-.1',(1260,740,1.8),.4),('L5-.1',(1560,740,1.8),.3),('L6-.1',(1800,740,1.8),.3),('L7-.1',(830,670,1.6),0),('L8-.1',(1260,740,1.8),0),('L9-.1',(1800,740,1.8),0),('up',(1720,240,1.7),1.4)]),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1500,900,700,0xFFD978,.3)
        [book(c,'x',x,y,s,t if aw else 0,'happy',0,(.2,0),1 if i%2 else -1,None,'idle' if t<T('L6') else 'shy',seed=i+3,awake=clamp((t-gu-.1-i*.08)/.2)+.001) for i,(x,y,s) in enumerate(((1090,960,.95),(1400,940,.9),(1420,1050,1.05),(1680,1050,1.),(1960,950,.95),(2080,1040,1.05),(2220,960,.9)))]
        for k,x,f,p,e in(('cook',1260,1,[(0,'idle'),('L4','up'),('E4','idle'),('L8','offer'),('E8','shy')],[(0,'happy'),('L4','laugh'),('L8','shy')]),('pir',1560,1,[(0,'idle'),('giveup','hips'),('L5','up'),('E5','hips')],[(0,'angry'),('L9','sad')]),('knt',1800,-1,[(0,'idle'),('L6','up'),('E6','hips'),('L9','offer')],[(0,'happy'),('L9','sad')])):
            one=k=='pir' and pk<t<T('E3')+.2; a=1. if aw else (.62 if one else .001); bk(c,S,t,k,x,1000,1.3,e,p,awake=a,face=f,look=(-.5,-.1) if t<T('L10') else (0,-.6))
        A(c,S,t,'mina',860,985,1.13,face=1,pose=[(0,'hips'),('L7','open'),('E7','idle')],emo=[(0,'happy'),('L3','laugh'),('giveup','surprised'),('L7','happy'),('L9','sad')],look=(.6,0)); A(c,S,t,'toby',700,992,1.13,face=1,pose=[(0,'think'),('L2','point'),('E2','think'),('L4','wave'),('L7','idle')],emo=[(0,'surprised'),('L3','shy'),('giveup','laugh'),('L9','sad')],look=(.6,0)); puffat(c,S,t,520,560,.8,[(0,'happy'),('giveup','laugh'),('L9','sad')],col=0xE4E8FF,look=(.6,.3)); 
        if t>T('E3')+.2 and t<gu+.5: [c.drawLine(1500+i*0,600,1500,600,K(OL,1)) for i in range(1)]
        book(c,'blue',1725,222,.62,t,'sad',0,(-.2,.4),arms='shy',legs=False); c.restore()
    else:
        cam(c,S.tr(t,[(up+1.5,(1720,240,1.7)),('L10+2.4',(1740,190,2.6),2),('L11-.1',(1735,180,3.4),.5),('L12-.1',(1600,220,2.6),.4),('L13-.1',(1735,170,3.8),.6)]),ww=LW) if not VERT else cam(c,(1720,300,2.),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1730,170,240,0xFFF3C4,.45)
        book(c,'blue',1725,222,.68,t,S.st(t,[(0,'sad'),('L11','shy'),('E11','happy'),('L13','sad')]),S.talk('blue',t),(-.4,.1) if t>T('L11') else (.3,.5),arms='shy' if t<T('L11') or t>T('L13') else 'idle',legs=False)
        puffat(c,S,t,1560,235,.34,[(0,'happy'),('L12','surprised'),('E12','sad'),('L13+1','sad')],look=(.7,0),col=0xE4E8FF); char(c,'mina',1890,560,.95,-1,t,pose='reach',emo='happy' if t<T('L13') else 'sad',shadow=False,look=(.5,-.4)); c.restore()
    iris(c,t,S.dur)
def shelfcu(c,S,t,v,blue,puf=None): cam(c,v,ww=LW); L_(c,S,t,0); glow(c,1730,170,240,0xFFF3C4,.45); blue(); puf and puf(); c.restore()
def s05(c,S,t):
    T=S.T; pa,wa,se,cl,bl,t1,t2,t3,ba=map(T,('page','walk','sea','climb','blank','try1','try2','try3','back'))
    if t<pa+.6 or bl+.6<t<t1 or t>=ba:
        e=S.st(t,[(0,'shy'),('L1','happy'),('blank','sad'),('back','shy'),('E11+.3','sad')]); g=t>=ba
        shelfcu(c,S,t,S.tr(t,[(0,(1700,200,2.4)),('L0-.1',(1725,180,3.2),.6),('L1-.1',(1650,220,2.5),0),('L6-.1',(1590,215,3.2),0),('L7-.1',(1730,180,3.4),0),('back',(1700,200,2.4),0),('L11+1',(1725,175,3.6),3)]),lambda:book(c,'blue',1725,222,.68,t,e,S.talk('blue',t),(-.4,.1),arms='shy' if e=='sad' else 'offer' if t<pa else 'idle',legs=False),lambda:(puffat(c,S,t,1560,230,.36,[(0,'happy'),('blank','surprised'),('E6','sad')],look=(.7,0),col=0xE4E8FF,arms=[(0,'idle'),('L6','up'),('E6','idle')]),char(c,'toby',1430,560,.95,1,t,pose='up' if t<pa else 'idle',emo=S.st(t,[(0,'happy'),('L7','sad'),('back','happy')]),talk=S.talk('toby',t),shadow=False,look=(.5,-.4)),char(c,'mina',1890,560,.95,-1,t,emo='happy' if t<bl else 'sad',shadow=False,look=(.5,-.4)),[book(c,k,1500+i*70 if i<2 else 1850,222 if i<2 else 222,.5,t,'shy',0,(.3,0),1 if i<2 else -1,legs=False) for i,k in enumerate(('cook','pir','knt'))] if g and 0 else None))
        if pa<t<pa+.6: flash(c,(t-pa)/.6,0xFFF6E0)
    elif t<wa: story(c,S,t,'start',t-pa-.6-1.6)
    elif t<se: story(c,S,t,'walk',t-wa)
    elif t<cl: story(c,S,t,'sea',t-se)
    elif t<t1: story(c,S,t,'peak',0,up=ease((t-cl)/2.2),low=ease((t-T('L5')-rng(S,'L5','E5')*.5)/1.6),femo='surprised' if t>T('E5')-1 else 'happy',talk=0,memo='happy'); flash(c,clamp((t-bl)/.6),0xFFF6E0) if t>bl else None
    else:
        i=0 if t<t2 else 1 if t<t3 else 2; k_=('cook','pir','knt')[i]; L=('L8','L9','L10')[i]; half=T(L)+rng(S,L,'E'+L[1:])*.34; story(c,S,t,'peak',0,ex=('bake','gold','wed')[i],memo=('scared','angry','laugh')[i],femo=('surprised','scared','laugh')[i],talk=S.talk(k_,t) if t>half and i<2 else 0)
        z=1.5; X,Y=(W-250,H-110) if not VERT else (W-250,H-330); book(c,k_,X,Y,z,t,'laugh',S.talk(k_,t),(-.5,-.2),arms='up'); q=t-(t1,t2,t3)[i]; flash(c,1-q/.25,0xFFF6E0) if q<.25 else None
    iris(c,t,S.dur)
SN_=lambda c,t:None
def s06(c,S,t):
    T=S.T; hi,ac,st,la=map(T,('hide','achoo','storm','land')); boom=ac+2.0; bl=t>boom
    pre=t<ac; sh=0 if not bl else 26*max(0,1-(t-boom)/1.6)
    cam(c,S.tr(t,[(0,(2100,560,1.2)),(0,(2050,600,1.45),3),('hide',(1400,560,1.05),.3),('L1-.1',(1900,620,1.5),.5),('L2-.1',(1950,570,1.9),.4),('L3-.1',(700,640,1.6),0),('L4-.1',(1950,570,1.8),0),('achoo',(1950,560,1.7),.2),(ac+1.7,(1950,540,2.3),1.5),(boom,(1300,560,1.),.15),('L5-.1',(1300,560,1.),0),('L6-.1',(1240,560,1.7),.4),('L7-.1',(1540,470,1.7),.4),('land',(1300,620,1.05),.6),('L8-.1',(1950,620,1.7),.5),('L9-.1',(1790,760,2.1),0)]),sh+5*(ac+.4<t<boom),t,ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1950,650,520,0xFFD978,.35)
    fl=bl and t<la; k=clamp((t-boom)/.5); dn=ease((t-la)/1.)
    B_=((1090,960,.95),(1400,940,.9),(1420,1050,1.05),(1680,1050,1.),(2230,960,.9)); hid=hi+.1<t<boom
    floor(c,t,1. if t>la+.4 else 0) if t>la else None
    for i,(x,y,s) in enumerate(B_):
        yy=y-(260+90*sin(t*2.2+i*1.7))*k*(1-dn) if bl else y; xx=x+sin(t*1.7+i*2)*140*k*(1-dn) if bl else x; book(c,'x',xx,yy,s,t,'scared' if t<la+1 else 'surprised',0,(.3,0),1 if i%2 else -1,None,'up' if fl or t<hi+.1 else 'idle',seed=i+3,awake=.001 if hid else 1,rot=(sin(t*3+i)*40)*k*(1-dn) if bl else (90 if hid and i%2 else 0))
    for i,(n,x) in enumerate((('cook',1240),('pir',1540),('knt',1790))):
        y=1000; rot=0; xx=x
        if bl: y-=(330+80*sin(t*2+i*2))*k*(1-dn); xx+=sin(t*1.5+i*2)*70*k*(1-dn); rot=(180 if i==1 else 25*sin(t*3+i))*k*(1-dn)
        c.save(); (c.translate(0,-160) if rot>150 else None); bk(c,S,t,n,xx,y,1.3,[(0,'surprised'),(boom,'scared'),('land','surprised'),('L9','happy')],[(0,'up'),('hide','idle'),(boom,'up'),('land','idle'),('L9','shy' if n!='knt' else 'hips')],awake=.001 if hid else 1,rot=rot,look=(.4,0),face=1); c.restore()
    if bl and t<la+1: swirl(c,t,46,1,1250,480,1150,1) if t>boom+.1 else None
    kx=-60*k*(1-dn); A(c,S,t,'mina',760+kx,985,1.13,face=1,pose=[(0,'up'),('hide','idle'),('L3','up'),('achoo','face'),(boom,'up'),('L6','reach'),('land','idle')],emo=[(0,'surprised'),('L1','shy'),('L3','scared'),('L4','happy'),('achoo','scared'),('storm','surprised'),('land','surprised')],look=(.6,-.1),lean=-14*k*(1-dn)); A(c,S,t,'toby',600+kx,992,1.13,face=1,pose=[(0,'face'),('hide','hips'),('L3','face'),('L4','idle'),('achoo','face'),('storm','reach'),('land','shrug')],emo=[(0,'scared'),('hide','shy'),('L3','scared'),('L4','happy'),('achoo','scared'),('land','surprised')],look=(.6,-.1),lean=-14*k*(1-dn)); puffat(c,S,t,440+kx*3,540,.8,[(0,'surprised'),('hide','shy'),('L3','scared'),('L4','happy'),('achoo','scared'),('land','surprised')],col=0xE4E8FF,look=(.6,.1),rot=(t*260%360) if fl and t<boom+2 else 0,arms='up' if fl else 'idle')
    s8=T('L8'); hx=S.tr(t,[(0,2380),(0,1980,1.8)]); ln=-16*ease((t-ac-.3)/1.5) if ac<t<boom else (24*max(0,1-(t-boom)/.8) if bl else -8*ease((t-T('L2')-1.4)/1.)*(t<T('L4')-.3)); H_(c,S,t,hx if t<2 else 1980,985,1.16,face=-1,night=True,pose=[(0,'hold'),('L1','shrug'),('L2+1','face'),('L4','hold'),('achoo','face'),(boom,'open'),('storm','face'),('L8','face')],emo=[(0,'surprised'),('L1','sad'),('L2+1','closed'),('L4','happy'),('achoo','closed'),('storm','shy'),('land','surprised')],look=(.5,.2),lean=ln,hold=(lambda c,h:candle(c,h,t)) if t<T('L1')-.2 or T('L4')<t<ac else None)
    if ac+.3<t<boom: q=(t-ac-.3)/1.7; ltitle(c,{'en':'AH...','hi':'आ...','pa':'ਆ...'}[CL],1760-60*q,430-60*q,int(60+70*q),0xFFFFFF,1,20,-6)
    c.restore()
    if bl and t<boom+2.0: q=t-boom; [c.drawLine(W/2+cos(a)*(300+q*700),H/2+sin(a)*(200+q*500),W/2+cos(a)*(420+q*1000),H/2+sin(a)*(300+q*800),K(0xFFFFFF,10,round(max(0,.8-q*.6),1))) for a in[i*pi/12+.1 for i in range(24)]] if q<1.2 else None; ltitle(c,ACH,W/2,H*.42,int(230 if not VERT else 150),0xFFE066,back(q/.18)*(1+.03*sin(t*50)),40,-7)
    flash(c,max(0,1-abs(t-boom)/.12)); iris(c,t,S.dur)
def s07(c,S,t):
    T=S.T; q1,q2,so,en=map(T,('q1','q2','song','end')); n=5; A5=(en-so)/n
    KN=[(0,'idle'),('L4','up'),('E4+.6','happy' and 'hips')]
    if t<so or t>=en:
        big=(q1<t<T('L4')+.4) or (q2<t<T('L8')+.4); k_='knt' if t<q2 else 'pir'
        cam(c,S.tr(t,[(0,(1300,540,1.)),(0,(1300,660,1.15),5),('L1-.1',(660,660,1.6),.5),('q1',(800,640,1.4),.5),('L3-.1',(1100,620,1.05),.5),('L4-.1',(1790,740,1.7),.3),('q2',(800,640,1.4),.4),('L6-.1',(1100,620,1.05),.5),('L7-.1',(1540,740,1.8),.4),('L8-.1',(1540,730,2.1),.3),('L9-.1',(1240,730,1.6),.3),('end',(1300,560,1.05),0)]),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1300,800,900,0xFFD978,.35); floor(c,t,1. if t<so else 0)
        extras(c,t,((1090,950,.95),(1400,930,.9),(1680,940,1.),(2060,960,.95),(2220,1000,1.)),S.st(t,[(0,'sad'),('L1','happy'),('L4','laugh'),('q2','happy'),('L9','happy')]),S.st(t,[(0,'shy'),('L1','idle'),('L9','up')]))
        bk(c,S,t,'cook',1240,1000,1.3,[(0,'sad'),('L1','happy'),('L9','laugh')],[(0,'face'),('L1','idle'),('L9','up')],look=(-.4,0)); bk(c,S,t,'pir',1540,1000,1.3,[(0,'angry'),('L4','happy'),('q2','surprised'),('L7','angry'),('E7+.3','shy'),('L8','shy'),('E8+.3','happy')],[(0,'hips'),('L6','shy'),('L7','hips'),('E7+.3','shy'),('L8','hold')],hold=[(0,None),('L8','pir')],look=[(0,(-.4,0)),('L6',(.5,-.4)),('L8',(-.4,0))]); bk(c,S,t,'knt',1790,1000,1.3,[(0,'sad'),('L3','surprised'),('L4','laugh'),('q2','happy')],[(0,'shy'),('L3','face'),('L4','up'),('E4+.3','hold')],hold=[(0,None),('L4','knt')],face=-1,look=(.4,0),sq=.05*abs(sin(t*14))*(T('L4')<t<T('E4')+.5))
        H_(c,S,t,2000,985,1.12,face=-1,night=True,pose=[(0,'face'),('L1','idle'),('L4','up'),('E4','idle'),('L9','up')],emo=[(0,'surprised'),('L1','happy'),('L4','laugh')],look=(.5,.3)); A(c,S,t,'mina',620,985,1.14,face=1,pose=[(0,'think'),('L1','pointup'),('q1','idle'),('L3','open'),('E3','think'),('q2','idle'),('L6','open'),('E6','think'),('L9','up')],emo=[(0,'surprised'),('L1','happy'),('L4','laugh'),('q2','happy'),('L7','laugh')],look=(.4,0)); A(c,S,t,'toby',800,992,1.14,face=1,pose=[(0,'face'),('L1','idle'),('q1','hold'),('E2','shrug'),('L4','up'),('q2','hold'),('E5','shrug'),('L9','up')],emo=[(0,'sad'),('L1','happy'),('L4','laugh'),('q2','happy'),('L8','laugh')],look=(.4,.2),hold=(lambda c,h:leaf(c,h[0]+16,h[1]-34,6,.8,k_)) if q1<t<T('L4') or q2<t<T('L8') else None); puffat(c,S,t,430,540,.8,[(0,'sad'),('L1','happy'),('L4','laugh')],col=0xE4E8FF,look=(.6,.3)); c.restore()
        # a guessing card for the children watching
        for a,b in((T('E3')-.1,T('L4')-.05),(T('E6')-.1,T('L7')-.05)):
            if a<t<b:
                q=t-a; z=back(q/.3); [ (c.save(),c.translate(W/2+(i-1)*(300 if VERT else 420),H*.44),c.scale(max(.01,z),max(.01,z)),circ(c,0,0,140,PC[(i*2)%6],10,0xFFFFFF),book(c,o,0,96,1.05,t,'happy',0,(0,0),arms='idle',legs=False),c.restore()) for i,o in enumerate(('cook','pir','knt'))]; [ltitle(c,'?',W/2+(i-1)*(300 if VERT else 420)+110,H*.44-110,120,0xFFD23F,z*(1+.1*sin(t*8+i)),26,10) for i in range(3)]
    else:
        ph=min(n-1,int((t-so)/A5)); u=t-so-ph*A5; BBx=lambda i:24*abs(sin(t*7+i))
        if ph in(0,4):
            cam(c,(1300+50*sin(t),560,1.05),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1300,800,900,0xFFD978,.45); floor(c,t,1-(u/A5 if ph==0 else 1)*.5)if ph==0 else None
            for i in range(9): k=(t*.9+i/9)%1; x=lerp(560,2060,k); leaf(c,x,820-330*sin(k*pi)*(1-.2*(i%3)),t*220+i*40,.7,('cook','pir','knt','x',None)[i%5],t)
            extras(c,t,((980,950,.95),(1120,1030,1.),(1400,940,.9),(1680,1040,1.),(1960,950,.95),(2200,1020,1.)),'laugh','up',sq=.12); [bk(c,S,t,k,x,1000-BBx(i),1.3,'laugh','up') for i,(k,x) in enumerate((('cook',1240),('pir',1540),('knt',1800)))]; A(c,S,t,'mina',620,985,1.14,pose='dance',emo='laugh',bob=BBx(1)); A(c,S,t,'toby',800,992,1.14,pose='dance',emo='laugh',bob=BBx(2)); H_(c,S,t,2060,985,1.12,face=-1,night=True,pose='dance' if ph else 'up',emo='laugh',bob=BBx(3)); puffat(c,S,t,430,480,.85,'laugh',col=0xE4E8FF,arms='up'); c.restore()
        elif ph==1: # a bucket line up the ladder
            cam(c,(1840,480,1.15),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1840,600,800,0xFFD978,.35)
            for i in range(7): k=(t*.35+i/7)%1; xx=1862+45*k; yy=985-840*k; book(c,('cook','pir','knt','x')[i%4],xx,yy,.72,t,'happy',0,(0,-.5),walk=t*10+i,arms='hold',hold=('cook','pir','knt','x')[i%4],seed=i)
            [book(c,'x',1420+i*120,1010+(i%2)*20,1.,t,'laugh',0,(.4,-.3),1,t*10+i,'hold',hold=('knt','x','cook')[i%3],seed=i+2) for i in range(4)]; H_(c,S,t,2130,985,1.12,face=-1,night=True,pose='up',emo='laugh',bob=BBx(1)); c.restore()
        elif ph==2: # flying with Puff
            cam(c,(1300+sin(t)*80,430,1.25),ww=LW); L_(c,S,t,0); glow(c,1300,500,900,0xFFD978,.3); x=S.tr(t,[(so+2*A5,900),(so+2*A5,1700,A5)]); swirl(c,t,16,1,x-120,520,420,4); puffat(c,S,t,x,500,1.35,'laugh',col=0xE4E8FF,arms='up'); [book(c,k,x-100+i*100,430-(i==1)*20,.8,t,'laugh',0,(.4,0),arms='up',legs=False) for i,k in enumerate(('cook','pir','knt'))]; c.restore()
        else: # every page finds its place
            q=u/A5; c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x2F4F8A,0x8A6AB8))); [c.drawPath(poly([(W/2,H/2),(W/2+cos(a)*1500,H/2+sin(a)*1500),(W/2+cos(a+.2)*1500,H/2+sin(a+.2)*1500)]),F(0xFFF6D8,.12)) for a in[i*pi/8+t*.4 for i in range(16)]]
            j=int(q*3)%3; r=q*3-int(q*3); k_=('cook','pir','knt')[j]; hit=r>.45; z=2.9 if not VERT else 2.4; lx=lerp(-160,W/2,ease(r/.45)); ly=H*.42-160*sin(clamp(r/.45)*pi)
            book(c,k_,W/2,H*.88,z*(1+.08*max(0,1-abs(r-.52)/.08)),t,'laugh' if hit else 'surprised',.4 if hit else 0,(-.5,-.2) if not hit else (0,0),arms='up'); leaf(c,lx,ly,t*200,2.,k_) if not hit else (stars(c,W/2,H*.5,(r-.45)/.55,12,480),hearts(c,W/2,H*.4,(r-.45)*3,8))
        [flash(c,max(0,1-abs(t-so-i*A5)/.12)*.6,0xFFF3C4) for i in range(1,n+1)]; confetti(c,t,24)
    iris(c,t,S.dur)
def s08(c,S,t):
    T=S.T; na,wr,mo,as_,fi=map(T,('name','write','moon','asleep','fits'))
    if mo<=t<fi:
        sl=t>as_+.4; story(c,S,t,'peak',0,up=1.,low=1.,talk=S.talk('hush',t) if t<T('E11') else 0,memo='happy' if t<T('L12') else 'laugh' if sl else 'happy',femo='surprised' if t<T('L11')+2 else 'happy' if t<T('L12')+2.5 else 'sleepy',sleep=sl,zm=1+.42*ease((t-mo)/(as_-mo))-.3*ease((t-T('L13'))/5)); flash(c,1-(t-mo)/.5,0xFFF6E0) if t<mo+.5 else None
        if sl: X,Y=(W*.45,H*.36) if not VERT else (W*.45,H*.38); zzz(c,X,Y,t)
        q=mo; 
    else:
        cam(c,S.tr(t,[(0,(1300,560,1.05)),(0,(1200,640,1.25),5),('L1-.1',(960,690,1.6),.5),('name',(1140,790,2.2),.5),('L3-.1',(1360,610,1.7),.4),('L4-.1',(1140,790,2.3),0),('L5-.1',(1360,620,1.75),0),('L6-.1',(860,640,1.7),0),('L7-.1',(1360,620,1.8),0),('L8-.1',(1760,730,1.9),0),('L9-.1',(900,640,1.6),0),('write',(1260,680,1.4),.6),('L10-.1',(1300,690,1.7),.8),('fits',(1140,770,1.9),0),('L14-.1',(1140,790,2.4),.6),('E14+.4',(1180,640,1.2),1.4)]),ww=LW); L_(c,S,t,1); w=t>wr
        shp(c,poly([(930,560),(1220,560),(1500,1080),(1000,1080)]),0xFFF6D0,0) if 0 else c.drawPath(poly([(930,560),(1220,560),(1500,1080),(1000,1080)]),F(0xFFF6D0,.22))
        bk(c,S,t,'cook',1760,990,1.25,[(0,'happy'),('L4','surprised'),('L8','happy'),('E8+.3','shy'),('fits','laugh')],[(0,'idle'),('L8','offer'),('E8+.3','face'),('fits','up')],face=-1,look=(.5,0)); bk(c,S,t,'pir',1930,1000,1.25,[(0,'happy'),('L8+1','angry'),('L9','happy'),('fits','laugh')],[(0,'hips'),('fits','up')],face=-1,look=(.5,0)); bk(c,S,t,'knt',2100,990,1.25,[(0,'happy'),('fits','laugh')],[(0,'idle'),('fits','up')],face=-1,look=(.5,0))
        op=T('L1')-.1<t<T('L3')
        rr(c,1010,930,270,26,8,0xC9905C,6); [c.drawLine(q,956,q,1010,K(OL,16)) or c.drawLine(q,956,q,1010,K(0x8A5A3A,8)) for q in(1030,1260)]
        A(c,S,t,'mina',760,985,1.13,face=1,pose=[(0,'idle'),('name','point'),('L3','face'),('L4','idle'),('L9','open'),('E9','idle'),('fits','up')],emo=[(0,'happy'),('name','surprised'),('L4','happy'),('fits','laugh')],look=(.6,.3)); A(c,S,t,'toby',910,992,1.13,face=1,pose=[(0,'think'),('L1','point'),('L3','face'),('L4','idle'),('L6','open'),('E6','idle'),('L7','face'),('L8','idle'),('fits','up')],emo=[(0,'sad'),('L1','happy'),('name','surprised'),('L4','happy'),('L7','surprised'),('L8','laugh'),('L9','happy'),('fits','laugh')],look=(.6,.3)); puffat(c,S,t,560,500,.8,[(0,'sad'),('L1','happy'),('name','surprised'),('L4','happy'),('L8','laugh'),('L9','happy'),('fits','laugh')],look=(.6,.4),arms='up' if t>fi else 'idle')
        glow(c,1140,850,300,0xFFF3A0,.8*ease((t-fi)/1.)) if t>fi else None
        book(c,'blue',1140,930,1.25,t,S.st(t,[(0,'sad'),('L1','shy'),('L3','surprised'),('L4','shy'),('L5','happy'),('L7','surprised'),('L9','happy'),('fits','laugh')]),S.talk('blue',t),(.5,-.4) if t>T('L3') else (-.3,-.3),arms=S.st(t,[(0,'shy'),('L4','up'),('E4','idle'),('write','hold'),('fits','up')]),legs=t>fi,sq=.05*abs(sin(t*9))*(t>fi))
        H_(c,S,t,1400,985,1.14,face=-1,night=False,pose=[(0,'idle'),('L3','face'),('L5','shy'),('L7','face'),('E7','shy'),('write','hold'),('fits','hug')],emo=[(0,'happy'),('L1','surprised'),('L4','sad'),('L5','sad'),('L8','happy'),('L9','happy'),('write','happy'),('fits','laugh')],look=(.4,.6),tears=T('E14')<t,hold=(lambda c,h:(c.drawLine(h[0]-4,h[1]-2,h[0]+34+6*sin(t*14),h[1]-60,K(OL,13)),c.drawLine(h[0]-4,h[1]-2,h[0]+34+6*sin(t*14),h[1]-60,K(0xF08A3C,7)))) if w and t<mo else None)
        if T('L1')+.6<t<T('L3')-.05:
            k=back((t-T('L1')-.6)/.4); c.save(); c.translate(1140,640); c.scale(max(.01,k*.72),max(.01,k*.72)); rr(c,-190,-120,380,220,14,0xFFF6E0,7); lt(c,BY[0],0,-24,50 if CL=='en' else 56,0x4A78D8); lt(c,BY[1],0,46,40 if CL=='en' else 42,0xE5484D); icon(c,'blue',150,-84,.7); c.restore()
        if t>fi: hearts(c,1140,640,t-T('L14'),10); stars(c,1140,820,clamp((t-fi)/1.1),12,300)
        c.restore()
    iris(c,t,S.dur)
def s09(c,S,t):
    T=S.T; ni,ga,ya,re_,e1,e2,e3,e4=map(T,('nine','gasp','yay','read','e1','e2','e3','e4'))
    if e1<=t<e4:
        i=0 if t<e2 else 1 if t<e3 else 2; q=t-(e1,e2,e3)[i]
        def f():
            nsky(c,t); peak(c)
            if i==0:
                XB.clear(); moonm(c,960,1000,330,t,'surprised',0,(0,-.6)); XH['mayor']=lambda c,C,t,tk,e:(shp(c,poly([(-52,-150),(-60,-214),(-26,-184),(0,-226),(26,-184),(60,-214),(52,-150)]),0xFFD23F,5)); char(c,'mayor',960,700+sin(t*1.2)*6,1.25,1,t,pose='up',emo='laugh',talk=S.talk('mayor',t),shadow=False); XH.pop('mayor'); [c.drawPath(path(('M',300+j*1320,900),('L',300+j*1320,600)),K(OL,1)) for j in(0,1)]
            elif i==1:
                moonm(c,1270,330,190,t,'laugh',0,(-.4,.5)); fox(c,830,540,1.2,t,emo='laugh'); char(c,'bob',620,900,1.1,1,t,pose='hold',emo='laugh',talk=S.talk('bob',t),shadow=False,hold=lambda c,h:icon(c,'cook',h[0]+20,h[1]-20,1.4)); icon(c,'cook',1010,480,1.3); icon(c,'cook',1090,520,1.6); [c.drawPath(path(('M',1300+j*70,700),('Q',1330+j*70,670,1300+j*70,640)),K(0xFFFFFF,9,.6)) for j in range(3)]
            else: moonm(c,1270,330,190,t,'closed',0,(-.4,.5)); fox(c,905,534,1.35,t,sleep=True); k=ease(q/2.2); puff(c,lerp(300,920,k),lerp(300,452,k),1.15,t,'happy',S.talk('puff',t),look=(.3,.5),arms='hug'); [flower(c,860+j*50,560,1,0xFFFFFF) for j in range(0)]
        pic(c,t,f); flash(c,1-q/.3,0xFFF6E0) if q<.3 else None
    else:
        cam(c,S.tr(t,[(0,(2300,600,1.4)),('L0-.1',(2100,620,1.25),.6),('L1-.1',(1330,620,1.4),1.),('L2-.1',(1240,600,1.8),.4),('gasp',(1700,680,1.4),0),('L3-.1',(1560,650,1.8),.3),('L4-.1',(1240,600,1.6),0),('yay',(1400,560,1.05),.4),('read',(1400,600,1.15),.5),('L6-.1',(1200,640,1.6),.5),('e4',(1880,800,2.0),0),('L10-.1',(1000,720,1.6),0)]),ww=LW); L_(c,S,t,1,ladder=None if 1 else 0); inn=t>T('L2')-.6
        opn=ease((t-T('L0'))/.8); 
        if t<T('L1')+1: c.save(); rr(c,2256,326,238,506,14,0x9ADCF5,6); c.save(); c.clipRect(skia.Rect.MakeLTRB(2259,329,2491,830)); c.drawRect(skia.Rect.MakeLTRB(2256,640,2500,840),F(0x7CC36A)); c.restore(); rr(c,2256,326,238*(1-.85*opn)+.1,506,14,0xC8553D,6); c.restore()
        yl=t>ya and t<re_; L=(('mayor',1560,1000),('bob',1700,1040),('rosa',1850,1000),('ann',2010,1040),('lee',2160,1000))
        XB.clear()
        H_(c,S,t,1230,985,1.16,face=1,pose=[(0,'idle'),('L1','shy'),('L2','up'),('gasp','up'),('L3','hips'),('L4','up'),('read','hold'),('L6','hold'),('e4','hips')],emo=[(0,'happy'),('L1','shy'),('L2','laugh'),('gasp','happy'),('L4','laugh'),('read','happy'),('e4','laugh')],look=(.6,.1),hold=(lambda c,h:openbk(c,h,0x4A78D8,.9)) if t>re_ else None)
        book(c,'blue',1090,930+0,1.15,t,'laugh' if t>T('L2') else 'happy',0,(.3,-.3),arms='up' if yl else 'idle') if t<re_ else None; rr(c,1010,930,160,24,8,0xC9905C,6); [c.drawLine(q,954,q,1006,K(OL,15)) or c.drawLine(q,954,q,1006,K(0x8A5A3A,7)) for q in(1026,1154)]
        A(c,S,t,'mina',800,985,1.12,face=1,pose=[(0,'idle'),('L2','up'),('read','idle')],emo=[(0,'happy'),('L2','laugh'),('L10','laugh')],look=(.6,0)); A(c,S,t,'toby',950,995,1.12,face=1,pose=[(0,'idle'),('yay','up'),('read','idle'),('L10','open')],emo=[(0,'happy'),('L2','surprised'),('yay','laugh'),('L10','laugh')],look=(.6,.1)); puffat(c,S,t,640,480,.82,'happy' if t<ya else 'laugh',look=(.6,.2),arms='up' if yl else 'idle')
        for i,(n,x,y) in enumerate(L):
            X=[(0,2385),(f'L0+{.7+i*.35:.2f}',x,2.2-i*.22)]
            if t<T('L0')+.7+i*.35: continue
            if t<re_: A(c,S,t,n,X,y,1.13,face=-1,pose=[(0,'idle'),('gasp','face'),('L3','think' if n=='mayor' else 'face'),('L4','idle'),('yay','up')],emo=[(0,'happy'),('L2+.4','surprised'),('L3','angry' if n=='mayor' else 'surprised'),('L4','happy'),('yay','laugh')],look=(.5,0),bob=22*abs(sin(t*8+i))*yl)
            else: flat(c,S,t,n,x-30,y+20,1.08,face=-1,emo='happy' if t<T('L6') else 'laugh',look=(.5,-.3),pose='idle' if t<T('L6')+2 else 'up' if i%2 else 'think')
        if t>re_: [book(c,'x' if i>2 else ('cook','pir','knt')[i],160+i*105 if i<6 else 1360+(i-6)*110,SHV[1]+88 if i<6 else SHV[2]+88,.62,t,'happy',0,(.4,.5),legs=False,seed=i) for i in range(6)]
        if t>=e4 or t<re_: None if t<T('L0')+2.6 else duck(c,S.tr(t,[(0,2380),('L0+2.6',1880,2.)]) if t<re_ else 1880,1060,1.4,t,-1,walk=t*14 if t<T('L0')+4.6 else 0,talk=1 if e4+.5<t<e4+.9 else 0)
        if e4+.4<t<T('L10')-.1: k=back((t-e4-.4)/.25); c.save(); c.translate(1880,640); c.scale(max(.01,k),max(.01,k)); rr(c,-150,-90,300,180,14,0xFFFDF2,7); lt(c,QK,0,24,64 if CL=='en' else 66,0x4A78D8); c.restore()
        if t<re_: shh(c,1660,470,t-T('L3'),90)
        c.restore()
        if t<ni+1.8: # the clock strikes nine
            pass
    iris(c,t,S.dur)
def s10(c,S,t):
    T=S.T; be,ng=T('bed'),T('night')
    if t<be:
        cam(c,S.tr(t,[(0,(1100,560,1.05)),(0,(1140,640,1.35),6),('L1-.1',(1140,700,1.7),.8),('L1+3',(1140,600,1.2),2)]),ww=LW); L_(c,S,t,1); k=ease((t-T('L1'))/3.5)
        rr(c,1010,930,270,26,8,0xC9905C,6); [c.drawLine(q,956,q,1010,K(OL,16)) or c.drawLine(q,956,q,1010,K(0x8A5A3A,8)) for q in(1030,1260)]
        c.save(); th=int(12*k); [rr(c,1090+i*5,783-i*2,116,130,6,0xFFFDF2 if i%2 else 0xF2E6C8,3) for i in range(th,0,-1)]; book(c,'blue',1140,930,1.3,t,'laugh' if t>T('L1') else 'happy',0,(0,-.2),arms='up' if t>T('L1') else 'idle',legs=False); c.restore()
        [leaf(c,lerp((300,1950,500,1800)[i%4],1160,(q:=(t*.35+i/6)%1)),lerp(300,820,q)-160*sin(q*pi),t*150+i*60,.6*(1-.5*q),('cook','duck','knt','x','pir')[i%5],t) for i in range(6)] if t>T('L1') else None
        for i,(n,x,f) in enumerate((('mina',760,1),('toby',900,1),('lee',1420,-1),('rosa',1570,-1))): A(c,S,t,n,x,985+(i%2)*10,1.12,face=f,pose='idle' if t<T('L1') else 'up' if i%2 else 'wave',emo='happy' if t<T('L1') else 'laugh',look=(.6,.3))
        H_(c,S,t,1760,985,1.14,face=-1,pose=[(0,'hips'),('L1','open')],emo='happy' if t<T('L1') else 'laugh',look=(.6,.1)); c.restore()
    elif t<ng:
        cam(c,S.tr(t,[(be,(960,560,1.05)),('L2-.1',(1040,610,1.6),.5),('L3-.1',(800,600,1.6),.4),('L4-.1',(1060,610,1.75),0)])); room(c,'bedr'); glow(c,560,430,420,0xFFE3A0,.55); rr(c,380,700,120,285,8,0xB07A4E,6); c.drawLine(440,700,440,630,K(0xC9973A,10)); shp(c,path(('M',386,630),('L',406,540),('L',474,540),('L',494,630),close=True),0xFFE08A,6); bed2(c,880,985)
        char(c,'toby',760,862,1.2,1,t,sit=True,shadow=False,pose='hold',emo=S.st(t,[(0,'happy'),('L4','laugh')]),talk=S.talk('toby',t),look=(.5,.5) if T('L3')<t<T('E3') else (.8,0),hold=lambda c,h:backbk(c,h,0x8A5AA8,.95)); quilt(c,880,985); puffat(c,S,t,1130,700,.95,[(0,'laugh'),('L3','happy'),('L4','shy'),('E4+.5','laugh')],face=-1,look=(.6,.1),arms=[(0,'up'),('L3','idle')]); c.restore()
    else:
        cam(c,S.tr(t,[(ng,(1500,640,1.3)),('L5-.1',(1500,740,1.8),.6),('E6+.6',(1400,560,1.05),3)]),ww=LW); L_(c,S,t,0,ladder=1880); glow(c,1500,800,600,0xFFD978,.3); sw=ease((t-T('E6')-.2)/.8)
        for i,(k,x,f) in enumerate((('knt',1310,1),('cook',1690,-1))): bk(c,S,t,k,x,1000,1.35,[(0,'shy'),('L6','laugh')],[(0,'idle'),('L5','offer' if k=='knt' else 'idle'),('L6','offer'),('E6+1.1','hold')],hold=[(0,k),('E6+.2',None),('E6+1.','cook' if k=='knt' else 'knt')],face=f,look=(.5,0))
        if 0<sw<1: leaf(c,lerp(1450,1550,sw),850-60*sin(sw*pi),t*200,.8,'knt'); leaf(c,lerp(1550,1450,sw),850+20*sin(sw*pi),-t*200,.8,'cook')
        book(c,'blue',1725,222,.62,t,'closed',0,(0,0),legs=False); zzz(c,1770,130,t) if t>T('E6') else None; c.restore()
    iris(c,t,S.dur)
def s11(c,S,t):
    cam(c,(1200,540,1.)); L_(c,S,t,1); c.restore()
    def fr():
        j=lambda i:24*abs(sin(t*5+i)); w=W/2
        [book(c,k,w+x,1040-j(i),1.35,t,'laugh',.4*abs(sin(t*6+i)),(0,0),arms='up') for i,(k,x) in enumerate((('cook',-190),('blue',-60),('pir',70),('knt',210)))]; puff(c,190,470+sin(t*2)*30,.7,t,'laugh',.4,arms='up')
    H_(c,S,t,W/2+400,1000,1.14,face=-1,pose='up',emo='laugh',bob=20*abs(sin(t*5))); endcard(c,S,t,(('mayor',-840),('rosa',-680),('mina',-510),('toby',-350),('bob',560),('ann',700),('gus',850)),fr)
from scenes import sub
FN={n:globals()[n] for n in SC}
