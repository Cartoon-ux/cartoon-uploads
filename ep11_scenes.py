from kit import *
INK=0x2E2658
def lt(c,s,x,y,z,col=INK): text(c,s,x,y,z,col) if CL=='en' else ltitle(c,s,x,y-z*.32,int(z*1.02),col,1,0)
def rng(S,a,b): return S.T(b)-S.T(a)
PNG={'en':'PING!','hi':'टिंग!','pa':'ਟਿੰਗ!'}[CL]; PRP={'en':'PAAARP!','hi':'भोंऊऊ!','pa':'ਭੋਂਊਊ!'}[CL]; LAA={'en':'LA LA LAAA!','hi':'ला ला लाआ!','pa':'ਲਾ ਲਾ ਲਾਆ!'}[CL]; HB={'en':'HAPPY BIRTHDAY!','hi':'जन्मदिन मुबारक!','pa':'ਜਨਮਦਿਨ ਮੁਬਾਰਕ!'}[CL]
# ------------------------------------------------ Tiny the elephant
def ele(c,x,y,s=1.,t=0,emo='happy',talk=0.,face=1,look=(.3,.1),walk=None,trunk=None,bow=0,paper=0,ears=0.,tears=False,shadow=True,lean=0,hold=None,sit=False,leaf=0):
    """trunk: where the tip is, from the head centre (default hangs down)"""
    G,D,P=0x9FB0D4,0x8496C0,0xF2B0C0; c.save(); c.translate(x,y)
    if shadow: c.drawOval(skia.Rect.MakeLTRB(-300*s,-14*s,300*s,22*s),F(0x1A1030,.22))
    c.scale(s*face,s); c.rotate(lean); b=sin(t*2)*4+(abs(sin(walk))*12 if walk is not None else 0)
    # tail and legs
    c.drawPath(path(('M',-318,-300-b),('Q',-380,-270+sin(t*3)*20,-366,-190)),K(OL,17)); c.drawPath(path(('M',-318,-300-b),('Q',-380,-270+sin(t*3)*20,-366,-190)),K(D,8)); circ(c,-366,-182,13,0x5A6A98,4)
    for i,(q,col) in enumerate(((-150,D),(90,D),(-230,G),(20,G))):
        a=0 if walk is None else sin(walk+(i%2)*pi+(i//2)*pi/2)*34; up=0 if walk is None else max(0,cos(walk+(i%2)*pi+(i//2)*pi/2))*24
        shp(c,path(('M',q-44,-190-b),('L',q-44+a,-20-up),('Q',q-46+a,-up,q-20+a,-up),('L',q+28+a,-up),('Q',q+50+a,-up,q+46+a,-22-up),('L',q+46,-190-b),close=True),col,7); [c.drawArc(skia.Rect.MakeXYWH(q-34+a+j*26,-18-up,20,22),180,180,False,K(0xE8ECF8,6)) for j in range(3)]
    ell(c,-100,-290-b,232,176,G,8); c.drawOval(skia.Rect.MakeLTRB(-290,-250-b,60,-124-b),F(0x7C8CB8,.35)); c.drawOval(skia.Rect.MakeLTRB(-230,-440-b,-20,-370-b),F(0xFFFFFF,.16))
    if leaf: [flower(c,-260+i*66,-462-b+abs(i-2.5)*14,15,PC[i%6]) for i in range(6)]
    if paper: c.save(); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(-332,-466-b,132,-114-b)); c.clipPath(p,True); c.restore()
    # head
    c.save(); c.translate(150,-400-b); c.rotate(sin(t*1.6)*2+(6 if emo in('sad','shy') else 0)); fl=1+.05*sin(t*2.6)+.16*ears*sin(t*13)
    for d in(-1,1):
        c.save(); c.translate(-50 if d>0 else 62,-16); c.scale(fl,1); p=path(('M',d*0,-70),('C',-d*70,-180,-d*230,-150,-d*214,-10),('C',-d*206,90,-d*90,130,-d*10,56),close=True) if d>0 else path(('M',0,-74),('C',60,-160,176,-130,166,-10),('C',158,76,80,100,10,56),close=True)
        shp(c,p,(PC[0] if paper else G) if d>0 else D,8); c.save(); c.scale(.72,.72); c.translate(-d*26,-6); c.drawPath(p,F(P if not (paper and d>0) else 0xF7A0B8,.8)); c.restore()
        if paper and d>0: [c.drawCircle(-60-(i%4)*38,-90+(i//4)*52+(i%2)*14,10,F(0xFFD84A)) for i in range(12)]; c.drawLine(-110,-140,-110,96,K(0x5FB0D8,14))
        c.restore()
    circ(c,0,0,122,G,8); c.drawCircle(0,0,117,F(G)); c.drawOval(skia.Rect.MakeLTRB(-60,-106,50,-60),F(0xFFFFFF,.2)); [c.drawPath(path(('M',a-7,-116),('Q',a,-150,a+12,-156-sin(t*2)*3)),K(0x5A6A98,6)) for a in(-14,2,18)]
    [c.drawOval(skia.Rect.MakeLTRB(26+d*62-22,28,26+d*62+22,58),F(0xFF8FA8,.5)) for d in(-1,1)]
    mouth(c,-14,76,25,talk,emo,teeth=False); eyes(c,22,-34,44,20,26,emo,t,4,look,ic=0x2A2050,brow=0x5A6A98,bw=9 if emo in('sad','angry','scared','shy') else 0)
    if tears: [c.drawCircle(22+d*46,-6+((t*.8+d*.25)%1)*70,10,F(0x5DB9F0)) for d in(-1,1)]
    tx,ty=trunk if trunk else (120+sin(t*1.7)*14,210+cos(t*1.7)*6); m=(62+max(0,tx)*.55,80 if ty>0 else 40); pts=[]
    for i in range(19): u=i/18; pts.append(((1-u)**2*48+2*u*(1-u)*m[0]*1.5+u*u*tx,(1-u)**2*36+2*u*(1-u)*m[1]*(1.4 if ty>0 else .9)+u*u*ty,lerp(41,25,u)))
    p=path(('M',*pts[0][:2]),*[('L',*q[:2]) for q in pts[1:]]); [c.drawCircle(a,b_,r+8,F(OL)) for a,b_,r in pts]; [c.drawCircle(a,b_,r,F(G)) for a,b_,r in pts]
    for i in range(3,18,3): a,b_,r=pts[i]; q=pts[i+1]; dx,dy=q[0]-a,q[1]-b_; L=math.hypot(dx,dy)+1e-3; c.drawLine(a-dy/L*r*.7,b_+dx/L*r*.7,a+dy/L*r*.7,b_-dx/L*r*.7,K(D,5))
    c.drawOval(skia.Rect.MakeLTRB(tx-12,ty-9,tx+12,ty+9),F(0x6A7AA8))
    if hold: hold(c,(tx,ty))
    if bow: c.save(); c.translate(-10,-122); [shp(c,path(('M',0,0),('Q',d*50,-70,d*94,-34),('Q',d*100,30,d*60,34),close=True),0xE5484D,6) for d in(-1,1)]; [shp(c,poly([(0,4),(d*18,4),(d*46,74),(d*16,62)]),0xC83A44,5) for d in(-1,1)]; circ(c,0,2,20,0xF2707A,6); c.restore()
    c.restore(); c.restore()
def E_(c,S,t,x,y=985,s=.92,emo='happy',look=(.3,.1),**k):
    X=S.tr(t,x) if isinstance(x,list) else x; X2=S.tr(t+.03,x) if isinstance(x,list) else x; g=lambda q:S.st(t,q) if isinstance(q,list) else q; v=(X2-X)/.03
    f=g(k.pop('face',1)); 
    if abs(v)>20: f=1 if v>0 else -1; k['walk']=X/(52*s)
    if isinstance(k.get('trunk'),list): k['trunk']=S.tr(t,k['trunk'])
    ele(c,X,y,s,t,g(emo),S.talk('tiny',t),f,g(look),**k); return X
def hen(c,x,y,s=1.,t=0,emo='sleepy',face=1,look=(0,0),sit=True,sq=0.,flap=0.,peck=0.,wet=0.):
    c.save(); c.translate(x,y); c.scale(s*face*(1+sq*.12),s*(1-sq*.12)); W_=0xFFF6E8 if not wet else 0xDDD8E4; h=0 if sit else -34
    if not sit: [(c.drawLine(q,-40,q,-4,K(0xF0932B,7)),[c.drawLine(q,-4,q+a,0,K(0xF0932B,6)) for a in(-10,2,14)]) for q in(-14,14)]
    c.translate(0,h); shp(c,path(('M',-92,-92),('Q',-108,-128,-74,-116),('Q',-84,-146,-52,-118),('Q',-20,-70,20,-84),('C',30,-150,74,-150,74,-106),('C',84,-40,60,0,0,0),('C',-66,0,-92,-40,-92,-92),close=True),W_,6)
    [c.drawPath(path(('M',-30+i*22,-20-(i%2)*8),('Q',-22+i*22,-10-(i%2)*8,-14+i*22,-20-(i%2)*8)),K(0xE0CDB0,4)) for i in range(4)]
    c.save(); c.translate(-14,-58); c.rotate(-flap*60*abs(sin(t*18))); shp(c,path(('M',18,-10),('C',0,-30,-60,-20,-64,6),('Q',-40,2,-44,18),('Q',-20,10,-20,26),('Q',20,24,18,-10),close=True),mix(W_,0xD9A066,.35),5); c.restore()
    c.save(); c.translate(46,-118+peck*30); c.rotate(peck*30); [circ(c,-16+i*15,-32-(i==1)*8,11,0xE5484D,4) for i in range(3)]; c.drawCircle(0,0,32,F(W_)); c.drawArc(skia.Rect.MakeLTRB(-32,-32,32,32),150,190,False,K(OL,6)); eyes(c,6,-6,13,10,12,emo,t,5,look,bw=0,skin=W_)
    if emo=='sleepy': [c.drawLine(6+d*13-11,-11,6+d*13+11,-11,K(OL,5)) for d in(-1,1)]
    ell(c,18,22,7,12,0xE5484D,3); shp(c,poly([(10,2),(42,8),(12,16)]),0xF7A83B,4); c.restore(); c.restore()
def XHhen(n,t,emo='sleepy',s=.8,**k): XH[n]=lambda c,C,t_,tk,e:hen(c,0,-60,s,t,emo,**k)
# ------------------------------------------------ things
def button(c,x,y,r,rot=0,shine=True):
    c.save(); c.translate(x,y); c.rotate(rot); q=r/50; c.scale(q,q); circ(c,0,0,50,0xE5404A,6); c.drawCircle(0,0,37,K(0xB82836,6)); [c.drawCircle(a,b,7.5,F(0x5A1420)) for a,b in((-11,-11),(11,-11),(-11,11),(11,11))]; c.drawArc(skia.Rect.MakeLTRB(-43,-43,43,43),200,60,False,K(0xFFFFFF,7,.8)) if shine else None; c.restore()
def hbtn(r=22): return lambda c,h:button(c,h[0]+6,h[1]-14,r)
def umb(c,x,y,s=1.,op=1.,rot=0,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.drawLine(0,0,0,-190,K(OL,14)); c.drawLine(0,0,0,-190,K(0xB07A4E,7)); c.drawArc(skia.Rect.MakeLTRB(-26,-14,0,14),0,180,False,K(OL,13)); c.drawArc(skia.Rect.MakeLTRB(-26,-14,0,14),0,180,False,K(0xB07A4E,6)); w=lerp(20,175,op); h=lerp(150,104,op); T=-196
    c.translate(0,T); p=path(('M',-w,h*.62),('C',-w*.95,-h*.5,w*.95,-h*.5,w,h*.62),('Q',w*.83,h*.4,w*.66,h*.62),('Q',w*.33,h*.36,0,h*.62),('Q',-w*.33,h*.36,-w*.66,h*.62),('Q',-w*.83,h*.4,-w,h*.62),close=True); shp(c,p,0xFFC928,7); c.save(); c.clipPath(p,True)
    [c.drawPath(path(('M',0,-h*.4),('Q',a*w*.8,-h*.2,a*w,h*.7),('L',(a+.34)*w,h*.7),('Q',(a+.34)*w*.8,-h*.2,0,-h*.4),close=True),F(0x5FB0D8)) for a in(-1,-.33,.33)]; c.restore(); c.drawPath(p,K(OL,7)); circ(c,0,-h*.2,7,0xE5484D,4); c.restore()
def tuba(c,x,y,s=1.,rot=0,blow=0.,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); q=s*(1+.05*blow*sin(t*50)); c.scale(q,q); Y=0xF2B82A
    p=path(('M',-10,-10),('C',-120,-20,-120,130,0,130),('C',110,130,96,20,40,20),('C',-30,20,-30,90,20,86)); c.drawPath(p,K(OL,42)); c.drawPath(p,K(Y,28)); c.drawPath(p,K(0xFFE58A,7)); [ (rr(c,-6+i*22,-6,14,50,5,0xFFE27A,4),circ(c,1+i*22,-12,9,0xFFFFFF,4)) for i in range(3)]
    shp(c,path(('M',46,60),('C',84,20,70,-80,30,-150),('L',176,-170),('C',130,-90,120,10,92,70),close=True),Y,7); c.save(); c.translate(103,-162); c.rotate(-8); ell(c,0,0,92+8*blow,27,0xFFD95A,7); ell(c,0,2,64,16,0xA8740E,4); c.restore(); c.drawLine(-20,-14,-60,-44,K(OL,17)); c.drawLine(-20,-14,-60,-44,K(Y,8)); ell(c,-64,-47,9,15,0xFFE58A,4); c.restore()
def tubal(c,x,y,s): c.save(); c.translate(x,y); c.scale(-1,1); tuba(c,0,0,s); c.restore()
def bike(c,x,y,s=1.,rol=0.,face=1,rider=None):
    c.save(); c.translate(x,y); c.scale(s*face,s); c.drawOval(skia.Rect.MakeLTRB(-190,-8,190,14),F(0x1A1030,.2)); R=66
    for q in(-112,112): c.drawCircle(q,-R,R,K(OL,17)); c.drawCircle(q,-R,R,K(0x4A4A58,8)); [c.drawLine(q,-R,q+cos(rol+i*pi/4)*R*.9,-R+sin(rol+i*pi/4)*R*.9,K(0xB8C4CE,4)) for i in range(8)]; circ(c,q,-R,9,0xFFFFFF,4)
    fr=[((-112,-R),(-52,-160)),((-52,-160),(-6,-62)),((-112,-R),(-6,-62)),((-52,-160),(84,-168)),((-6,-62),(84,-168)),((112,-R),(78,-214))]; [c.drawLine(*a,*b,K(OL,20)) for a,b in fr]; [c.drawLine(*a,*b,K(0xE5484D,11)) for a,b in fr]
    c.drawLine(-52,-160,-60,-190,K(OL,12)); ell(c,-62,-196,36,11,0x5A3E30,5); c.drawPath(path(('M',78,-214),('Q',74,-240,40,-232)),K(OL,17)); c.drawPath(path(('M',78,-214),('Q',74,-240,40,-232)),K(0xC9CED8,8)); circ(c,-6,-62,17,0xC9CED8,5); shp(c,path(('M',96,-210),('L',160,-210),('L',150,-160),('L',106,-160),close=True),0xD9A566,5); [c.drawLine(104+i*16,-206,110+i*13,-164,K(0xA9743A,3)) for i in range(4)]
    if rider: rider(c)
    c.restore()
def mbike(c,S,t,x,y,s=1.1,face=1,emo='scared',pose='pedal',spd=9):
    """the mayor on the bicycle; the wheels turn with spd"""
    C=CH['mayor']; r=x/(66*s)*face
    def rid(q):
        a=t*spd
        for d in(1,0): px,py=-6+cos(a+d*pi)*22,-62+sin(a+d*pi)*22; kn=((-56+px)/2+42,(-190+py)/2-20); limb(q,[(-52,-190),kn,(px,py)],28,mix(C['leg_c'],0x201030,.2*d)); ell(q,px+10,py+4,24,10,C['shoe'],4)
        char(q,'mayor',-54,-190,.92,1,t,sit=True,shadow=False,pose=pose,emo=emo,talk=S.talk('mayor',t),look=(.5,.1),lean=6)
    bike(c,x,y,s,r,face,rid)
def pig(c,x,y,s=1.,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); P=0xF7A0B8; [rr(c,q,-26,24,28,6,P,5) for q in(-46,20)]; ell(c,0,-62,76,52,P,6); [shp(c,poly([(40+q,-104),(52+q,-128),(64+q,-98)]),P,5) for q in(-14,12)]; ell(c,76,-60,17,21,0xF58CA8,5); [c.drawCircle(72+q,-60,4,F(0x8A3A52)) for q in(0,9)]; c.drawCircle(46,-76,6,F(OL)); rr(c,-24,-112,36,9,4,0x8A3A52,0); c.drawPath(path(('M',-74,-66),('Q',-100,-84,-90,-60),('Q',-84,-46,-104,-50)),K(OL,6)); c.restore()
def bear(c,x,y,s=1.,eye=1,t=0,emo=0):
    """Captain Bear; eye 0 = lost, 1 = the red button is back"""
    c.save(); c.translate(x,y); c.scale(s,s); B,L=0xB9824E,0xE8C48E; [ell(c,d*36,-12,22,17,B,5) for d in(-1,1)]; ell(c,0,-52,42,44,B,6); ell(c,0,-46,25,27,L,0); [ell(c,d*46,-62,14,26,B,5) for d in(-1,1)]; [circ(c,d*34,-150,16,B,5) for d in(-1,1)]; circ(c,0,-118,43,B,6); ell(c,0,-102,19,14,L,4); ell(c,0,-108,8,6,0x3A2418,0); c.drawPath(path(('M',-9,-97),('Q',0,-88,9,-97)),K(OL,4))
    button(c,-17,-124,12,10); 
    if eye: button(c,17,-124,12,-8)
    else: [c.drawLine(17-7,-124+a*7,17+7,-124-a*7,K(0x5A3A20,4)) for a in(-1,1)]; c.drawPath(path(('M',17,-124),('Q',28,-112,24,-100)),K(0xE5484D,3))
    shp(c,path(('M',-42,-146),('Q',-46,-184,0,-184),('Q',46,-184,42,-146),('Q',0,-158,-42,-146),close=True),0x2F4A8A,5); shp(c,path(('M',-44,-146),('Q',0,-160,44,-146),('Q',30,-134,0,-138),('Q',-30,-134,-44,-146),close=True),0x20304E,4); circ(c,0,-166,8,0xF2C230,3); c.restore()
def gift(c,x,y,s,col,rib,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-46,-76,92,76,5,col,5); c.drawRect(skia.Rect.MakeXYWH(-9,-74,18,72),F(rib)); c.drawRect(skia.Rect.MakeXYWH(-44,-48,88,16),F(rib)); [ell(c,d*20,-88,20,12,rib,4) for d in(-1,1)]; circ(c,0,-84,8,rib,4); c.restore()
def crate(c,x,y,s=1.,front=False,only=None):
    c.save(); c.translate(x,y); c.scale(s,s)
    if not front: rr(c,-96,-74,192,60,5,0x9A6B3E,6); [c.drawLine(-88+i*13,-66-(i%3)*7,-78+i*13,-40,K((0xF2D06A,0xE0B04A)[i%2],6)) for i in range(14)]
    else: [rr(c,-104,-58+i*30,208,27,4,(0xC9905C,0xBB824E)[i%2],5) for i in range(2)]; [rr(c,q,-66,18,68,4,0xA9743A,5) for q in(-96,78)]
    c.restore()
def crumbs(c): pass
def cake(c,x,y,s=1.,lit=True,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,4,170,22,0xFFFFFF,6)
    for i,(w,h,col) in enumerate(((140,74,0xF7D9A8),(104,64,0xF2A0C0),(66,54,0xFFF1D0))): Y=-[0,74,138][i]; rr(c,-w,Y-h,2*w,h,12,col,6); [ell(c,-w+18+j*(2*w-36)/max(1,int(w/20)),Y-h+4,14,14+(j%2)*9,0xFFFFFF,0) for j in range(int(w/20)+1)]; c.drawLine(-w+6,Y-h,w-6,Y-h,K(OL,5))
    [ (rr(c,q-5,-232,10,40,3,PC[i],4), shp(c,path(('M',q,-262-sin(t*11+i)*4),('Q',q+11,-244,q,-236),('Q',q-11,-244,q,-262-sin(t*11+i)*4),close=True),0xFFB02E,3) if lit else None) for i,q in enumerate((-44,-22,0,22,44))]; c.restore()
def lampp(c,x,y=940,on=0): c.drawLine(x,y,x,y-560,K(OL,30)); c.drawLine(x,y,x,y-560,K(0x4E5A6E,18)); rr(c,x-34,y-22,68,26,8,0x4E5A6E,6); c.drawLine(x-40,y-520,x+40,y-520,K(OL,14)); c.drawLine(x-40,y-520,x+40,y-520,K(0x4E5A6E,6)); (glow(c,x,y-600,260,0xFFD978,.6) if on else None); circ(c,x,y-600,46,0xFFE9A0 if on else 0xFFFFFF,7); shp(c,poly([(x-40,y-640),(x+40,y-640),(x,y-686)]),0x4E5A6E,6)
def bobT(c,S,t,x,y=985,s=1.13,down=0.,**k):
    """Bob with his trousers coming down. down: 0 at the waist .. 1 round his ankles"""
    if down<=0: return A(c,S,t,'bob',x,y,s,**k)
    C=CH['bob']; o=C['leg_c']; C['leg_c']=C['skin']; r=A(c,S,t,'bob',x,y,s,**k); C['leg_c']=o; c.save(); c.translate(x,y); c.scale(s,s); h=-C['leg']; w=C['wh']+10
    shp(c,path(('M',-w,h-14),('L',w,h-14),('L',w+2,h+38),('L',6,h+38),('L',0,h+22),('L',-6,h+38),('L',-w-2,h+38),close=True),0xFFFFFF,5); [heart(c,-40+i*20,h+6+(i%2)*16,.42) for i in range(5)]
    q=lerp(h+10,-26,ease(down)); [ (c.drawLine(d*17,min(q+14,-16),d*17,-14,K(OL,42)),c.drawLine(d*17,min(q+14,-16),d*17,-14,K(o,32))) for d in(-1,1)]; rr(c,-w+4,q-8,2*w-8,24,9,mix(o,0x201030,.15),5); c.restore(); return r
# ------------------------------------------------ places
def room(c,wall,dots,floor_,k=0):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,850),F(wall)); [flower(c,40+i*140+(j%2)*70,80+j*120,9,dots) for i in range(15) for j in range(7)]; c.drawRect(skia.Rect.MakeLTRB(-300,850,2300,2600),F(floor_)); [c.drawLine(-300,880+i*i*14,2300,880+i*i*14,K(mix(floor_,0x201030,.18),4)) for i in range(7)]; rr(c,-310,826,2620,28,3,0xFFFFFF,6)
def win(c,x,y,w=260,h=300,sk=(0x6FC4EE,0xE4F5FA)):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),grad(y,y+h,sk)); fluffy(c,x+w*.4,y+h*.5,.7,0xFFFFFF,.9,3); c.drawCircle(x+w*.2,y+h+90,190,F(0x8CCB8A)); c.drawCircle(x+w*.9,y+h+80,150,F(0x6DB573)); c.restore(); rr(c,x,y,w,h,8,0xFFFFFF,0) if 0 else None; c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),K(OL,24)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),K(0xFFFFFF,13)); c.drawLine(x+w/2,y,x+w/2,y+h,K(OL,13)); c.drawLine(x+w/2,y,x+w/2,y+h,K(0xFFFFFF,6)); rr(c,x-26,y+h+4,w+52,22,5,0xFFFFFF,6)
def curt(c,x,y,w,h,col): [shp(c,path(('M',x+(w if d>0 else 0),y-30),('L',x+w/2+d*20,y-30),('Q',x+w/2+d*w*.38,y+h*.4,x+w/2+d*(w*.62),y+h+40),('L',x+w/2+d*(w*.8),y+h+40),('L',x+w/2+d*(w*.8),y-30),close=True),col,6) for d in(-1,1)]; c.drawLine(x-60,y-32,x+w+60,y-32,K(OL,18)); c.drawLine(x-60,y-32,x+w+60,y-32,K(0xF2C230,9))
def bedf(c,x,y,quilt_,w=520): rr(c,x-24,y-300,46,300,16,0xB07A4E,7); rr(c,x+w-20,y-190,40,190,14,0xB07A4E,7); rr(c,x+16,y-110,w-30,80,10,0xFFFFFF,6); rr(c,x+30,y-168,150,72,28,0xFFFFFF,6); p=path(('M',x+150,y-140),('Q',x+w*.6,y-170,x+w-16,y-134),('L',x+w-12,y-20),('L',x+150,y-20),close=True); shp(c,p,quilt_,7); c.save(); c.clipPath(p,True); [c.drawRect(skia.Rect.MakeXYWH(x+150+(i*2+j%2)*46,y-170+j*46,46,46),F(0xFFFFFF,.28)) for i in range(6) for j in range(4)]; c.restore(); c.drawPath(p,K(OL,7))
def troom(c):
    room(c,0xBFE3D0,0xAAD4BE,0xD9A874); win(c,1240,230); curt(c,1240,230,260,300,0x5FB0D8); bedf(c,60,960,0x54B876); rr(c,1620,360,300,500,8,0xB07A4E,8); [rr(c,1640,384+i*158,260,138,4,0x7A5236,5) for i in range(3)]; [rr(c,1650+i*26,410+(i%3)*12,22,110-(i%3)*12,3,PC[i%6],4) for i in range(8)]; circ(c,1700,630,44,0x5FB8E8,5); c.drawPath(path(('M',1680,610),('Q',1700,590,1716,620),('Q',1700,650,1684,636),close=True),F(0x7CC36A)); shp(c,path(('M',1770,674),('L',1880,674),('L',1850,640),('L',1800,640),close=True),0xE5484D,5); c.drawLine(1825,640,1825,570,K(OL,7)); shp(c,poly([(1830,570),(1830,630),(1878,630)]),0xFFFFFF,4); [rr(c,1660+i*70,770,58,62,6,PC[i+2],5) for i in range(3)]
    c.save(); c.translate(760,330); c.rotate(-4); rr(c,-110,-140,220,260,4,0xFFFFFF,5); circ(c,0,-20,70,0xFFD84A,4); [c.drawLine(cos(i*pi/5)*80,-20+sin(i*pi/5)*80,cos(i*pi/5)*98,-20+sin(i*pi/5)*98,K(0xF08A3C,8)) for i in range(10)]; c.restore()
def mroom(c):
    room(c,0xF8D8C8,0xF2C4B4,0xC99A78); win(c,300,240,300,310); curt(c,300,240,300,310,0xFFC928); bedf(c,1250,960,0x9A7BE8,560); rr(c,820,330,250,130,8,0xFFFFFF,6); [heart(c,870+i*75,400,1.5) for i in range(3)]; c.drawPath(path(('M',-200,130),('Q',500,260,1000,130),('Q',1500,260,2200,130)),K(OL,5)); [shp(c,poly([(q,150+38*abs(sin((q-1000)/320))),(q+44,150+38*abs(sin((q-960)/320))),(q+22,200+38*abs(sin((q-980)/320)))]),PC[i%6],4) for i,q in enumerate(range(-100,2100,90))]
def shed(c):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,860),F(0x9A6F4C)); [c.drawLine(q,-300,q,860,K(0x7A5236,7)) for q in range(-300,2300,110)]; c.drawRect(skia.Rect.MakeLTRB(-300,860,2300,2600),F(0x6E4E3A)); c.drawLine(-300,860,2300,860,K(OL,7)); [rr(c,-310,q,2620,26,3,0x7A5236,6) for q in(60,560)]
    win(c,1420,190,260,250,(0x18204E,0x4A5AA8)); c.save(); c.clipRect(skia.Rect.MakeXYWH(1432,202,236,226)); c.drawRect(skia.Rect.MakeXYWH(1420,190,260,250),grad(190,440,(0x18204E,0x4A5AA8))); c.drawCircle(1610,260,34,F(0xFFF3C4)); [c.drawCircle(1432+h01(9,i)*230,204+h01(9,i,1)*220,3,F(0xFFFFFF)) for i in range(16)]; c.restore(); c.drawLine(1550,190,1550,440,K(OL,13)); c.drawLine(1550,190,1550,440,K(0xFFFFFF,6))
    [c.drawLine(q,300,q+(i%2)*20,560,K(OL,18)) or c.drawLine(q,300,q+(i%2)*20,560,K(0xC9905C,9)) for i,q in enumerate((180,260,340))]; shp(c,path(('M',150,300),('L',210,300),('L',200,210),('L',160,210),close=True),0x8FA6B8,6); [c.drawLine(240+i*10,300,240+i*10,240,K(OL,6)) for i in range(5)]; circ(c,350,260,40,0x7CC36A,6)
    [ell(c,-100+i*150,900+(i%3)*30,150,46,(0xF2D06A,0xE6BE54)[i%2],0) for i in range(17)]; [c.drawLine(h01(4,i)*2300-100,880+h01(5,i)*150,h01(4,i)*2300-50,872+h01(5,i)*150,K((0xC9983A,0xFFE79A)[i%2],4)) for i in range(120)]
RW=2400
def rgard(c):
    """Rosa's garden, with a bath under the apple tree"""
    c.drawRect(skia.Rect.MakeLTRB(-20,790,RW+20,2600),F(0x86CB74)); c.drawLine(-20,790,RW+20,790,K(OL,5)); [circ(c,760+i*96,730+(i%2)*14,78,0x4E9A5E,7) for i in range(18)]; [c.drawCircle(760+i*96,730+(i%2)*14,73,F(0x4E9A5E)) for i in range(18)]; c.drawRect(skia.Rect.MakeLTRB(690,730,RW+20,800),F(0x4E9A5E)); [c.drawArc(skia.Rect.MakeXYWH(700+h01(8,i)*1700,670+h01(9,i)*110,44,30),20,140,False,K(0x3A8050,5)) for i in range(60)]
    building(c,120,420,520,4,800); [flower(c,700+i*70,850+(i%2)*16,14,PC[i%6]) for i in range(8)]; 
    for i in range(6): X=1880+i*84; [circ(c,X+a,930+b,r,q,4) for a,b,r,q in((-20,0,22,0x6DB573),(20,0,22,0x6DB573),(0,-12,24,0x9AD68A))]
    rr(c,1330,320,90,500,24,0x9A6B46,7); [circ(c,a,b,r,0x6DBB5C,8) for a,b,r in((1240,330,120),(1375,230,150),(1510,340,120))]; [c.drawCircle(a,b,r-4,F(0x6DBB5C)) for a,b,r in((1240,330,120),(1375,230,150),(1510,340,120),(1375,330,110))]; [circ(c,a,b,17,0xE5484D,4) for a,b in((1200,350),(1290,260),(1380,170),(1450,300),(1540,350),(1350,360))]
    for i in range(130): a,b=h01(5,i,1)*RW,820+h01(5,i,2)*260; [c.drawLine(a,b,a+d,b-18,K(0x5CAA50,4)) for d in(-7,0,7)]
def tubf(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); [ell(c,q,-4,22,16,0xF2B82A,5) for q in(-150,150)]; shp(c,path(('M',-250,-190),('L',250,-190),('C',246,-60,190,-10,120,-10),('L',-120,-10),('C',-190,-10,-246,-60,-250,-190),close=True),0xFDFDFF,8); c.drawPath(path(('M',-210,-160),('Q',-200,-70,-140,-44)),K(0xD4DCEC,14)); rr(c,-270,-212,540,34,16,0xFFFFFF,7); [circ(c,-240+i*40,-214-(i%2)*12,24+8*(i%3),0xF0F8FF,4,0x9AB8D8) for i in range(13)]; c.restore()
_d={'troom':lambda:surf(1920,max(H,1080),lambda c:(troom(c)),True),'mroom':lambda:surf(1920,max(H,1080),mroom,True),'shedd':lambda:surf(1920,max(H,1080),lambda c:(shed(c),win(c,1420,190,260,250)),True),'shed':lambda:surf(1920,max(H,1080),shed,True),'shedn':lambda:surf(1920,max(H,1080),lambda c:(shed(c),mulA(c,1920,max(H,1080),0x8E92D0)),True),'rgard':lambda:surf(RW,max(H,1080),rgard,True),'party':lambda:gardenimg(True,0xA8A4DC),'tprn':lambda:townimg(True,True,0x6E78BC)}
IM=images(_d)
SK={'tday':'day','tdusk':'sunset','tnight':'night','twet':'rainy','tprn':'night'}
def SQ(c,S,t,v,m='tday',sh=0):
    cam(c,v,sh,t,ww=TW); sky(c,SK[m]); wld(c,.12); 
    if m=='tday': sun(c,1380,150)
    if m in('tnight','tprn'): glow(c,1500,200,240,0xFFF3C4,.45); c.drawCircle(1500,200,70,F(0xFFF3C4))
    c.restore(); lay(c,'cw' if m in('tday','tdusk') else 'crain' if m=='twet' else 'cn',.25,-40 if m!='tprn' else -160,dx=-t*12,a=.9 if m=='tday' else .6); lay(c,'hwet' if m not in('tnight','tprn') else 'hnight',.45,20); wld(c); c.drawImage(IM(m),0,0,LIN)
def RM(c,S,t,v,k): cam(c,v,ww=1920); wld(c); c.drawImage(IM(k),0,0,LIN)
def RG(c,S,t,v): cam(c,v,ww=RW); sky(c,'day'); lay(c,'cw',.25,-40,dx=-t*12,a=.9); lay(c,'hwet',.45,20); wld(c); c.drawImage(IM('rgard'),0,0,LIN)
def lights(c,t,x0=700,x1=2400,y=430,n=26): c.drawPath(path(('M',x0,y),*[('Q',x0+(i+.5)*(x1-x0)/4,y+110,x0+(i+1)*(x1-x0)/4,y) for i in range(4)]),K(OL,6)); [ (glow(c,X,Y+20,70,PC[i%6],.55),circ(c,X,Y+20,14,mix(PC[i%6],0xFFFFFF,.45*abs(sin(t*2+i))),4)) for i in range(n) for u in[(i+.5)/n*4] for X in[x0+u*(x1-x0)/4] for Y in[y+55*4*(u%1)*(1-u%1)]]
def PT(c,S,t,v):
    """Mina's garden in the evening, ready for the party"""
    cam(c,v,ww=GW); sky(c,'sunset'); wld(c,.1); glow(c,1300,560,460,0xFFE9B0,.6); c.restore(); lay(c,'cw',.25,-40,dx=-t*8,a=.35); lay(c,'hwet',.45,20,a=.6); wld(c); c.drawImage(IM('party'),0,0,LIN); lights(c,t)
def swapfx(c,q,p0,p1,a,b):
    """two things change places in the air: a from p0 to p1, b from p1 to p0"""
    if not 0<=q<=.9: return
    k=ease(q/.9); [f(c,lerp(p[0],r[0],k),lerp(p[1],r[1],k)-190*sin(k*pi)*h,k*360*h) for p,r,f,h in((p0,p1,a,1),(p1,p0,b,.45))]; stars(c,(p0[0]+p1[0])/2,(p0[1]+p1[1])/2-90,k,9,190)
# ------------------------------------------------ scenes
def bubble(c,x,y,w,h,tx,ty,k=1.):
    c.save(); c.translate(x,y); c.scale(max(.01,k),max(.01,k)); c.translate(-x,-y); [circ(c,lerp(tx,x,q),lerp(ty,y+h*.5,q),r,0xFFFFFF,5) for q,r in((.12,11),(.4,18),(.7,26))]; ell(c,x,y,w/2,h/2,0xFFFFFF,6); c.restore()
def s01(c,S,t):
    T=S.T; pf,bx,sh,dr,bo,lo,ti=map(T,('puff','box','shake','drop','bob','look','title'))
    if t<pf:
        SQ(c,S,t,S.tr(t,[(0,(900,560,1.15)),(0,(2300,600,1.2),pf)]))
        for i,(n,x,col,rb) in enumerate((('gus',720,0x5FB0D8,0xFFC928),('ann',1130,0xF2668B,0xFFFFFF),('lee',1560,0x7CC36A,0xE5484D),('rosa',2010,0xFFC928,0x9A7BE8),('mayor',2440,0x9A7BE8,0xFFC928))): A(c,S,t,n,x,985,1.14,face=1 if i%2==0 else -1,pose='hold',emo='happy' if i%2 else 'laugh',look=(.4,.2),bob=14*abs(sin(t*5+i)),hold=lambda c,h,q=(.8+.15*(i%3),col,rb):gift(c,h[0]+14,h[1]+26,*q))
        [duck(c,1330+i*80,1040,1.05,t,1,walk=t*12+i) for i in range(3)]; c.restore()
    elif t<bx:
        SQ(c,S,t,S.tr(t,[(pf,(1500,560,1.6)),('L1',(1500,540,1.8),1.5)])); X,Y=1500,560; puff(c,X,Y,1.25,t,S.st(t,[(pf,'happy'),('L1','laugh'),('E1+.2','surprised')]),S.talk('puff',t),look=(.5,.5),arms='hug'); q=clamp((t-T('L1'))/(bx-T('L1'))); r=lerp(62,40,q); circ(c,X+130,Y+50,r,0xF4FAFF,6); c.drawPath(path(('M',X+130-r,Y+40),('Q',X+130,Y+62,X+130+r,Y+40)),K(0xE5484D,16)); shp(c,poly([(X+150,Y+48),(X+176,Y+96),(X+146,Y+92)]),0xE5484D,4); [drop(c,X+112+i*20,Y+60+r+((t*150+i*70)%200),.7) for i in range(3)]; c.restore()
    elif t<bo:
        RM(c,S,t,S.tr(t,[(bx,(960,560,1.1)),('shake',(980,700,1.7),.6),('drop',(1040,800,2.3),.35),('L3-.1',(960,700,1.8),0),('L4-.1',(1090,800,3.),.5),('L5-.1',(940,680,1.7),.5)]),'troom'); q=t-sh; shk=sh<t<dr
        rr(c,1030,850,240,20,6,0xC9905C,6); [c.drawLine(q_,870,q_,985,K(OL,20)) or c.drawLine(q_,870,q_,985,K(0xA9743A,11)) for q_ in(1052,1248)]
        A(c,S,t,'toby',880,985,1.18,face=1,pose=[(0,'hold'),('shake','reach'),('drop','hold'),('L3','shrug'),('L4','think'),('L5','open')],emo=[(0,'happy'),('shake','angry'),('drop','surprised'),('L3','sad'),('L4','happy'),('L5','sad'),('E5-1.2','laugh')],look=[(0,(.6,.3)),('L3',(.6,.5)),('L5',(.5,0))])
        px,py=(1010,892) if t<sh else (1040+sin(t*22)*18*shk,740+abs(sin(t*22))*-20*shk); pig(c,px,py if t<dr+.5 else 740,.8,180+sin(t*22)*14*shk if sh-.0<=t<dr+1.2 else 0) if t<dr+1.2 else pig(c,1084,852,.5)
        if t>dr: u=t-dr; b=752+min(1,u/.28)**2*82 if u<.28 else 834-(46*abs(sin((u-.28)*8))*math.exp(-(u-.28)*3.2)); button(c,1130+min(u,1.1)*50,b,17,u*300 if u<1.1 else 330) 
        else: [c.drawArc(skia.Rect.MakeLTRB(px-110-i*20,py-150-i*20,px+110+i*20,py+20+i*20),200,40,False,K(OL,5)) for i in range(2)] if shk else None
        c.restore()
    elif t<ti:
        SQ(c,S,t,S.tr(t,[(bo,(900,600,1.35)),('L7-.1',(1100,640,1.6),.5),('look',(1260,650,2.2),.5)])); dn=S.tr(t,[(0,.0),('bob+1',.0),('E6',.55,.8),('look',1.,.5)])
        bobT(c,S,t,[(bo,300),(bo,980,1.1)] if t<bo+1.15 else 980,985,1.15,dn if t>bo+1.15 else 0,pose=[(0,'hips'),('L7','up'),('look','shrug')],emo=[(0,'scared'),('look','surprised')],face=1); A(c,S,t,'toby',1290,985,1.15,face=-1 if t<lo else 1,pose=[(0,'idle'),('look','hold')],emo=[(0,'surprised'),('L7+.8','happy'),('look','surprised'),('L8','laugh')],look=[(0,(.6,0)),('look',(.5,.4)),('L8+.6',(.2,0))],hold=hbtn(20) if t>lo-.2 else None); [c.drawLine(1330+cos(a)*70,770+sin(a)*70,1330+cos(a)*100,770+sin(a)*100,K(0xFFF3A0,7,.9)) for a in[i*pi/4+t for i in range(8)]] if t>lo+.3 else None; c.restore()
    else:
        q=t-ti; c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x5FC4D8,0xBFEBD8))); [c.drawPath(poly([(W/2,H*.62),(W/2+cos(a)*2400,H*.62+sin(a)*2400),(W/2+cos(a+.2)*2400,H*.62+sin(a+.2)*2400)]),F(0xFFFFFF,.22)) for a in[i*pi/8+t*.12 for i in range(16)]]; c.drawRect(skia.Rect.MakeLTRB(0,960,W,H),F(0x7CC36A)); c.drawLine(0,960,W,960,K(OL,6))
        bk_=ease((q-.1)/1.4); bx_=lerp(-300,1540,bk_); ex=lerp(-900,820,ease((q-.9)/2.4)); ele(c,ex,1030,.98,t,'laugh' if q>3.4 else 'happy',.0,walk=ex/50 if q<3.3 else None,trunk=(lerp(130,210,ease((q-3.2)/.6)),lerp(190,-40,ease((q-3.2)/.6))),bow=1); X=lerp(-900,820,ease((q-.9)/2.4)); char(c,'toby',X-130,600,.95,1,t,sit=True,shadow=False,pose='up',emo='laugh'); button(c,bx_,868,150,bx_*.38+(sin(t*2)*4 if q>1.5 else 0)); hen(c,bx_,722-60*abs(sin(clamp((q-2.8)/.5)*pi)),1.1,t,'sleepy',-1) if q>2.8 else None
        title(c,q-.6,TITLE[0],175,150,0xFFFFFF,.05,34); title(c,q-1.2,TITLE[1],345,130 if CL=='en' else 150,0xFFD23F,.05,34)
    iris(c,t,S.dur)
def s02(c,S,t):
    T=S.T; sa,an,sb,le,sc,my,pa,sd=map(T,('swapa','ann','swapb','lee','swapc','mayor','parp','swapd')); B_=lambda c,x,y,r:button(c,x,y,22,r); U_=lambda c,x,y,r:umb(c,x,y+90,.8,0.,r); H_=lambda c,x,y,r:hen(c,x,y+40,.8,t,'surprised',flap=1.); K_=lambda c,x,y,r:bike(c,x,y+90,.9,r*.02); O_=lambda c,x,y,r:tuba(c,x,y,.8,r)
    if t<an:
        q=t-sa; SQ(c,S,t,S.tr(t,[(0,(1130,620,1.5)),('swapa',(1130,560,1.5),.3),('L2-.1',(1290,620,1.8),.4)])); d=q>.9
        bobT(c,S,t,980,985,1.15,1. if q<.7 else 0,pose=[(0,'hold'),('swapa+.9','up'),('L2','hips')],emo=[(0,'happy'),('swapa+.9','laugh')],look=(.6,.1),hold=(lambda c,h:umb(c,h[0]+6,h[1]+60,.72,0.,20)) if q<0 else None); (button(c,1000,868,9) if d else None)
        A(c,S,t,'toby',1290,985,1.15,face=-1,pose=[(0,'hold'),('swapa+.9','pointup')],emo=[(0,'surprised'),('swapa','happy'),('L2','laugh')],look=[(0,(.6,.1)),('L2',(.3,-.5))],hold=hbtn(20) if q<0 else (lambda c,h:umb(c,h[0]+4,h[1]+10,.82,back((q-1.2)/.35))) if d else None); swapfx(c,q,(1240,780),(1040,800),B_,U_); c.restore()
    elif t<le:
        q=t-sb; SQ(c,S,t,S.tr(t,[(an,(700,600,1.4)),('L5-.1',(600,720,2.1),.4),('swapb',(760,560,1.5),.3),('L6+1.6',(940,570,2.),.6)])); d=q>.9
        A(c,S,t,'ann',560,985,1.15,face=1,pose=[(0,'open'),('L3+1.6','hold'),('swapb+.9','pointup')],emo=[(0,'surprised'),('L3+1.4','happy'),('swapb+.9','laugh')],look=[(0,(.6,-.2)),('swapb+1',(.3,-.6))],hold=(lambda c,h:hen(c,h[0]+4,h[1]+34,.78,t,'sleepy')) if q<0 else (lambda c,h:umb(c,h[0]+4,h[1]+10,.82,1.)) if d else None)
        if d: XHhen('toby',t,'sleepy',.72)
        A(c,S,t,'toby',960,985,1.15,face=-1,pose=[(0,'pointup'),('L4','pointup'),('swapb+.9','idle'),('L6+1.6','shrug')],emo=[(0,'happy'),('L5','surprised'),('swapb','happy'),('L6+1.4','surprised')],look=[(0,(.5,.1)),('swapb+1',(.2,-.9))],hold=(lambda c,h:umb(c,h[0]+4,h[1]+10,.82,1.)) if q<0 else None); XH.pop('toby',None); swapfx(c,q,(900,640),(630,820),U_,H_); c.restore()
    elif t<my:
        q=t-sc; SQ(c,S,t,S.tr(t,[(le,(2420,600,1.35)),('L8-.1',(2300,600,1.9),.4),('L9-.1',(2480,620,1.6),.4),('L10-.1',(2270,600,2.1),0),('swapc',(2420,560,1.35),.3)])); d=q>.9
        if not d: XHhen('toby',t,'sleepy',.72)
        bike(c,2700,985,1.1) if q<0 else bike(c,2110,985,1.1) if d else None
        A(c,S,t,'toby',2280,985,1.15,face=1,pose=[(0,'idle'),('L8','think'),('L10','up'),('swapc+.9','up')],emo=[(0,'happy'),('L8','shy'),('L9','surprised'),('L10','laugh')],look=[(0,(.6,0)),('L8',(.5,.2))]); XH.pop('toby',None)
        if d: XHhen('lee',t,'sleepy',.72)
        A(c,S,t,'lee',2540,985,1.14,face=-1,pose=[(0,'up'),('L7+1.2','face'),('L9','point'),('swapc+.9','idle'),('swapc+2','face')],emo=[(0,'laugh'),('L7+1.2','sleepy'),('L9','laugh'),('swapc+1.8','sleepy')],look=[(0,(.5,-.4)),('swapc+1',(.2,-.9))]); XH.pop('lee',None); zzz(c,2580,560,t) if q>2 else None; swapfx(c,q,(2290,680),(2680,860),H_,K_); c.restore()
    else:
        q=t-sd; SQ(c,S,t,S.tr(t,[(my,(1700,560,1.15)),('L12-.1',(1720,620,1.5),.5),('parp',(1620,600,1.75),.2),('L13-.1',(1880,640,2.),0),('swapd',(1720,560,1.35),0),('L14-.1',(2050,560,1.25),.6)]),sh=9*(pa+.3<t<pa+2.6)); d=q>.9; blow=pa+.3<t<pa+2.6
        if not d: bike(c,2130,985,1.1); 
        if q<.0: A(c,S,t,'mayor',[(my,900),(my,1600,1.5)],985,1.18,face=1,pose=[(0,'hold'),('L12+3','hug')],emo=[(0,'scared'),('L12','surprised'),('L12+1.5','happy'),('parp','closed'),('parp+2.7','laugh')],look=(.6,0)); X=S.tr(t,[(my,900),(my,1600,1.5)]); tuba(c,X+70,760,.92,-6,1. if blow else 0,t)
        elif not d: A(c,S,t,'mayor',1600,985,1.18,face=1,pose='reach',emo='laugh')
        else: x=S.tr(t,[('swapd+.9',1650),('swapd+1',3700,5.5)],lin=True); mbike(c,S,t,x,985,1.12,1,'laugh' if t<T('L14')+.7 else 'scared')
        if blow: [c.drawArc(skia.Rect.MakeLTRB(1760-r,560-r,1760+r,560+r),-75,80,False,K(0xFFFFFF,12,round(1-r/520,1))) for r in[80+((t*420+i*140)%430) for i in range(3)]]; ltitle(c,PRP,1700,330,96,0xFFD23F,back((t-pa-.3)/.2)*(1+.05*sin(t*40)),26,-6)
        A(c,S,t,'toby',1990,985,1.15,face=-1,pose=[(0,'idle'),('parp+.2','face'),('L13','reach'),('swapd+.9','hold'),('L14+.4','face')],emo=[(0,'surprised'),('L12','happy'),('parp+.2','scared'),('L13','shy'),('swapd+.9','happy'),('L14+.4','surprised')],lean=-12*blow,look=[(0,(.6,0)),('L14+.4',(-.6,0))]); (tubal(c,1930,862,.66) if d else None); swapfx(c,q,(1670,740),(2110,860),O_,K_); [duck(c,1330-i*70-(200*(t-pa-.3) if t>pa+.3 else 0),1040,1.05,t,-1 if t>pa+.3 else 1,walk=t*16 if t>pa+.3 else 0) for i in range(3)]; c.restore()
    iris(c,t,S.dur)
def s03(c,S,t):
    T=S.T; ro,si,ga,de,sw,wa=map(T,('rosa','sing','gate','deal','swape','walk'))
    ex=[(0,1345),('gate',1345),('gate+.6',1700,1.8)]; got=t>sw+.9
    v=S.tr(t,[(0,(900,560,1.1)),(0,(960,600,1.4),3.2),('L1-.1',(1080,640,1.7),.4),('L2-.1',(800,640,1.8),0),('sing',(1250,560,1.1),.4),('L3-.1',(1080,640,1.8),0),('L4-.1',(800,640,1.9),0),('gate',(1300,540,1.),.5),('L6-.1',(1720,600,1.5),.5),('L7-.1',(820,620,1.8),0),('L8-.1',(1720,600,1.6),0),('deal',(1200,560,1.05),0),('L10-.1',(1000,600,1.5),.5),('swape',(1200,560,1.1),.3),('L11+.6',(1780,640,1.9),2.),('walk',(1300,560,1.),.8)]); RG(c,S,t,v)
    sing=si+.1<t<si+3.4; un=t<ga
    if t<ga+2.4:
        # bath with somebody in it
        if un: 
            tubf(c,1345,968,1.); u=si<t; ty=-60-40*sin(t*3) if u else 0
            if u: k=back((t-si)/.5); c.save(); c.clipRect(skia.Rect.MakeLTRB(900,100,1800,760)); X,Y=1400,760-210*k; 
            if u: p=[(1290+sin(i*.4+t*3)*18,760-i*11*k) for i in range(18)]; [c.drawCircle(a,b,38-i*.6,F(OL)) for i,(a,b) in enumerate(p)]; [c.drawCircle(a,b,30-i*.6,F(0x9FB0D4)) for i,(a,b) in enumerate(p)]; c.drawOval(skia.Rect.MakeLTRB(p[-1][0]-12,p[-1][1]-8,p[-1][0]+12,p[-1][1]+8),F(0x6A7AA8)); [c.drawCircle(p[-1][0]+(h01(i)-.5)*160*((t*1.2+h01(i,2))%1),p[-1][1]-20-90*sin(((t*1.2+h01(i,2))%1)*pi),6,F(0xBFE9FF)) for i in range(12)]; c.restore()
            rr(c,1075,748,540,34,16,0xFFFFFF,7); [circ(c,1105+i*40,746-(i%2)*12,24+8*(i%3),0xF0F8FF,4,0x9AB8D8) for i in range(13)]
            if sing: notes(c,1345,640,t,8); ltitle(c,LAA,1345,330,92,0xFFFFFF,back((t-si-.2)/.25)*(1+.03*sin(t*8)),24,4*sin(t*4))
    if t>=ga:
        k=clamp((t-ga)/.6); X=S.tr(t,[('swape',1850),('walk',1850),('walk+.1',2900,3.2)]) if t>de else S.tr(t,ex); up=-150*sin(k*pi) if k<1 else 0
        tubf(c,1345,968,1.); 
        E_(c,S,t,[(0,1345),(ga+.5,1345),(ga+.6,1850,1.9)] if t<wa else X,965 if t<ga+.7 else 985,.95,emo=[(0,'happy'),('L6','shy'),('L7','surprised'),('L8','shy'),('E8','happy'),('L9','sad'),('L10','surprised'),('swape','sad')],look=[(0,(.4,.2)),('L6',(.5,.2)),('L9',(.4,.3)),('swape+.9',(.1,.9))],trunk=[(0,(120,210)),('L6',(-150,90),.5),('E6',(120,200),.6),('L11',(50,220),.8)],bow=0,face=-1 if t>ga+2.6 else 1)
        if t<ga+1.: [circ(c,1700+a-(ga+1-t)*200,520+b,r,0xF0F8FF,4,0x9AB8D8) for a,b,r in((0,0,20),(40,-10,26),(-30,14,18))] if 0 else None
        [circ(c,1500+i*60+sin(t+i)*20,880-((t-ga)*60+i*37)%300,9+i%3*4,0xF0F8FF,3,0x9AB8D8) for i in range(7)] if t<T('L6') else None
    A(c,S,t,'rosa',1080,985,1.14,face=[(0,-1),('sing',1),('L3-.1',-1),('gate',1),('deal',-1),('L11',-1)],pose=[(0,'open'),('E1','hug'),('sing','face'),('L3','point'),('gate','idle'),('deal','pointup'),('swape+.9','hug'),('walk','wave')],emo=[(0,'surprised'),('L1+.8','laugh'),('sing','angry'),('L3','sad'),('gate','happy'),('L10','happy'),('swape+.9','laugh')],look=(.5,0)) 
    if got: tuba(c,1010,800,.8)
    tx=[(0,560),(0,740,2.2)] if t<wa else [(0,740),('walk',740),('walk+.3',1900,3.)]
    A(c,S,t,'toby',tx,985,1.15,face=1,pose=[(0,'hold'),('L1','idle'),('L2','shrug'),('gate+.6','up'),('L7','point'),('L8','think'),('L10','up'),('swape','reach'),('swape+1','up')],emo=[(0,'happy'),('L2','surprised'),('sing','surprised'),('gate','surprised'),('L8','shy'),('L9','surprised'),('L10','laugh')],look=[(0,(.6,0)),('gate+.6',(.6,-.5))])
    if not got and t<sw: X=S.tr(t,tx); tuba(c,X+44,862,.66)
    swapfx(c,t-sw,(790,820),(1060,800),lambda c,x,y,r:tuba(c,x,y,.8,r),lambda c,x,y,r:c.drawPath(path(('M',x-60,y),('Q',x,y+30,x+60,y)),K(0xE9C46A,.1))) ; c.restore(); iris(c,t,S.dur)
def bush(c,x,y,s=1.,t=0,sneak=1): 
    B=((-260,-120,110),(-140,-240,140),(30,-300,150),(190,-220,140),(290,-110,110),(0,-110,170),(-140,-90,120),(150,-90,120)); c.save(); c.translate(x,y); c.scale(s,s); [circ(c,a,b,r,0x4E9A5E,9) for a,b,r in B]; [c.drawCircle(a,b,r-5,F(0x4E9A5E)) for a,b,r in B]; [c.drawArc(skia.Rect.MakeXYWH(-300+h01(41,i)*560,-400+h01(42,i)*360,56,36),20,140,False,K(0x3A8050,6)) for i in range(26)]; [flower(c,-250+i*84,-150-(i*97)%200,11,PC[i%6]) for i in range(7)]; c.restore()
def s04(c,S,t):
    T=S.T; la,bu,tp,wr,ni=map(T,('lamp','bush','tip','wrap','night'))
    if t<la:
        SQ(c,S,t,S.tr(t,[(0,(1000,560,1.15)),('L1-.1',(1080,560,1.5),.4)]),'tdusk'); E_(c,S,t,[(0,900),(0,1110,2)],985,.92,emo=[(0,'happy'),('L1','laugh')],look=[(0,(.2,.6)),('L1',(.4,.1))],bow=0); A(c,S,t,'toby',[(0,1230),(0,1480,2)],985,1.15,face=-1,pose=[(0,'pointup'),('L1','think')],emo=[(0,'surprised'),('L1','happy')],look=(.5,-.5)); c.restore()
    elif t<bu:
        SQ(c,S,t,S.tr(t,[(la,(1230,560,1.12)),('L4-.1',(1180,540,1.25),.4),('L5-.1',(1230,520,1.8),0),('E5+.1',(1230,560,1.12),0)]),'tdusk'); k=ease((t-la)/.7); E_(c,S,t,1290-120*(1-k),985,.92,emo=[(0,'happy'),('lamp+.5','closed'),('L5','happy'),('E5+.1','scared')],trunk=(60,210) if t<T('E5')+.1 else (150,-70),look=(-.4,0)); lampp(c,1330,1000,1)
        A(c,S,t,'gus',[(la,300),(la,880,2.)],985,1.12,face=1,pose=[(0,'idle'),('L2','wave'),('E2','idle'),('L4','think'),('L4+1.4','wave'),('E5+.1','idle')],emo=[(0,'happy'),('L5','happy'),('E5+.1','surprised')],look=[(0,(.6,0)),('L4',(.6,-.4))]); A(c,S,t,'toby',1690,985,1.15,face=-1,pose=[(0,'hips'),('L3','open'),('E3','hips'),('L5','face')],emo=[(0,'happy'),('L3','scared'),('E3','laugh'),('L4','shy'),('L5','scared')],look=(.6,0)); c.restore()
    elif t<wr:
        q=t-tp; SQ(c,S,t,S.tr(t,[(bu,(2350,560,1.12)),('tip+.5',(2350,520,1.5),.5),('L7-.1',(2350,560,1.05),.3)]),'tdusk'); up=0<q; k=back(clamp(q/.4)) if up else 0; dy=-90*k if q<2.3 else 0
        E_(c,S,t,2380,985,.9,emo=[(0,'happy'),('tip','shy')],look=(-.7,.1),trunk=[(0,(100,180)),('tip+.7',(-230,60),.6),('E7',(100,200),.5)]) if up else None; XH['ann']=(lambda c,C,t_,tk,e:(ell(c,0,-58,100,18,0xFFE9A0,5),shp(c,path(('M',-52,-60),('Q',-50,-116,0,-116),('Q',50,-116,52,-60),close=True),0xFFE9A0,5),c.drawPath(path(('M',-51,-70),('Q',0,-56,51,-70)),K(0xF2668B,11)))); 
        c.save(); kk=k if q<2.3 else 1; bush(c,2370-60*kk,1000-400*kk,lerp(1.22,.66,clamp(kk)),t); c.restore()
        if up: ele(c,2380,985,.9,t,'shy',0,1,(-.7,.1),trunk=(-230,60) if .9<q<2.6 else (100,190),shadow=False) if 0 else None
        A(c,S,t,'ann',1930,985,1.14,face=1,pose=[(0,'think'),('tip+.4','face')],emo=[(0,'happy'),('L6+1','surprised'),('tip+.4','surprised'),('L7','happy')],look=(.6,-.2)); XH.pop('ann'); A(c,S,t,'toby',2830,985,1.15,face=-1,pose=[(0,'hips'),('tip+.4','face')],emo=[(0,'shy'),('tip+.4','scared')],look=(.6,0))
        if t>tp+1.4: mbike(c,S,t,lerp(1300,3700,(t-tp-1.4)/(wr-tp-1.4)),1040,1.12,1,'scared')
        c.restore()
    else:
        n=t>=ni; RM(c,S,t,S.tr(t,[(wr,(960,560,1.05)),('L9-.1',(1010,480,1.7),.4),('night',(960,600,1.2),0),('L10-.1',(1030,580,1.5),.6),('L11-.1',(1330,700,1.8),.4),('L12-.1',(1060,540,1.8),.5),('E12+.3',(1000,560,1.4),1.6),('L13-.1',(960,560,1.1),.8)]),'shed' if not n else 'shedn')
        ps=t>T('L8')+1.2 or n; E_(c,S,t,880,985,1.0,emo=[(0,'happy'),('L9','shy'),('night','happy'),('L11','happy'),('L12','sad'),('E13','closed')],look=[(0,(.5,0)),('night',(.5,.4)),('E12+.4',(.1,.8))],paper=1 if ps else 0,bow=1 if ps else 0,trunk=[(0,(130,200)),('L9',(-60,-140),.4),('night',(120,210),.4)])
        if not n: 
            A(c,S,t,'toby',1370,985,1.15,face=-1,pose=[(0,'reach'),('L9','hips')],emo=[(0,'happy'),('L8+1','angry'),('L9','laugh')],look=(.6,-.6)); q=t-wr; [ (c.save(),c.translate(1180+i*90,1010-(i%2)*20),c.rotate(i*50+(sin(t*8+i)*10 if t<T('L9') else 0)),rr(c,-50,-14,100,28,4,(0xF2668B,0x5FB0D8,0xFFD84A)[i%3],4),c.restore()) for i in range(7)]; [c.drawPath(path(('M',1310,830),('Q',1200+sin(t*9+i)*60,640+i*40,1050,560+i*30)),K((0xF2668B,0xFFD84A)[i%2],22,.9)) for i in range(3)] if T('L8')<t<T('L8')+1.2+.6 else None; poof(c,820,560,t-T('L8')-1.2,190,0xF7C0D0)
        else:
            glow(c,1470,900,300,0xFFD978,.6); c.save(); c.translate(1510,985); rr(c,-26,-70,52,64,8,0xFFF0A8,5); rr(c,-32,-14,64,16,4,0x4E5A6E,5); rr(c,-30,-82,60,16,6,0x4E5A6E,5); shp(c,path(('M',0,-54),('Q',14,-34,0,-22),('Q',-14,-34,0,-54),close=True),0xFFA030,0); c.restore()
            flat(c,S,t,'toby',1390,1000,1.15,face=-1,pose=[(0,'idle'),('L11','open'),('E11','idle'),('L12+1.4','shy'),('E13-.8','wave')],emo=[(0,'happy'),('L12+1','surprised'),('E12+.6','sad'),('L13','shy')],look=[(0,(.5,-.4)),('E12+1',(.2,.5)),('L13',(.5,-.3))])
        c.restore()
    iris(c,t,S.dur)
def s05(c,S,t):
    T=S.T; be,oh,th,se,rb,hg=map(T,('bear','oh','think','shed','ribbon','hug'))
    if t<th:
        RM(c,S,t,S.tr(t,[(0,(960,560,1.05)),('L1-.1',(900,640,1.4),.5),('bear',(1090,700,1.8),.5),('L3-.1',(1060,660,1.6),.3),('L4-.1',(800,660,1.8),0),('L5-.1',(1090,680,1.9),0),('oh',(860,560,1.5),.2),('L6-.1',(760,600,1.7),.3)]),'mroom')
        tx=[(0,200),(0,790,1.6)]; flat(c,S,t,'mina',1120,1000,1.16,face=-1,pose='reach',emo=[(0,'sad'),('L5','sad')],look=[(0,(.4,.6)),('L1+.3',(.6,.0)),('bear',(.4,.5)),('L3',(.6,0))],hold=lambda c,h:bear(c,h[0]+20,h[1]+44,.72,0,t))
        A(c,S,t,'toby',tx,985,1.15,face=1,pose=[(0,'up'),('E1-.6','idle'),('bear','think'),('L4','open'),('L5+1','face'),('L7','face')],emo=[(0,'laugh'),('E1-.6','surprised'),('bear','sad'),('L5+.8','scared'),('oh','scared'),('L6','shy'),('L7','scared')],look=[(0,(.6,.1)),('oh',(.1,.1)),('L6',(-.5,-.5)),('L7',(-.6,-.5))]); puffat(c,S,t,560,480,.85,[(0,'happy'),('L1+1','sad'),('oh','surprised'),('L7','shy')],look=(.6,.3))
        if t>oh-.9 and t<T('L6'): k=back((t-oh+.9)/.35); bubble(c,1050,380,250,190,880,590,k); button(c,1050,380,62*max(.01,min(k,1)),sin(t*3)*12) if k>.1 else None
        c.restore()
    elif t<se:
        q=(t-th)/(se-th); c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x6A5AB0,0xC79AD8))); w=W/2; [c.drawCircle(h01(3,i)*W,(h01(4,i)*H+t*20)%H,5,F(0xFFFFFF,.5)) for i in range(40)]; el=rng(S,'L8','E8'); k2=ease((t-T('L8')-el*.52)/.6); circ(c,w-430,H*.5,360,0xF7E6B0,9); c.save(); p=skia.Path(); p.addCircle(w-430,H*.5,354); c.clipPath(p,True); c.drawRect(skia.Rect.MakeLTRB(w-900,H*.5+210,w,H),F(0xD9A874)); ele(c,w-430,H*.5+270,.8,t,'happy',bow=1,look=(.5,.1)); c.restore()
        r=270*max(.01,back(k2)); circ(c,w+470,H*.5,r,0xF8D8C8,9); 
        if k2>0: button(c,w+470,H*.5,90*max(.01,back(k2)),sin(t*2)*10); [c.drawLine(w+470+cos(a)*130,H*.5+sin(a)*130,w+470+cos(a)*180,H*.5+sin(a)*180,K(0xFFC928,12)) for a in[i*pi/5+t*.5 for i in range(10)]]
    else:
        RM(c,S,t,S.tr(t,[(se,(1000,560,1.1)),('L9',(1200,620,1.4),.6),('ribbon',(960,520,1.35),.5),('E11+.4',(1240,620,1.6),.9),('L12-.1',(1330,640,2.),.3),('L13-.1',(1130,580,1.4),.4),('hug',(1090,600,1.6),.5),('L15-.1',(1240,640,1.8),.5)]),'shedd'); off=t>rb+1.
        hx=[(0,1430),('L12+.9',1430),('hug',1155,.9)]; h=t>hg; E_(c,S,t,860,985,1.0,emo=[(0,'happy'),('L9','surprised'),('L10+1.4','sad'),('L12','surprised'),('L13+1','happy'),('hug+.8','closed'),('L14','happy')],look=[(0,(.5,.1)),('L10+1.4',(.1,.8)),('L12',(.5,.2))],bow=0 if off else 1,tears=T('L11')-.3<t<T('L13'),trunk=[(0,(130,200)),('ribbon',(-20,-90),.7),('ribbon+1.2',(150,190),.8),('hug+.3',(150,190)),('hug+.9',(175,120),.6),('E14',(140,190),.6)])
        if off: q=clamp((t-rb-1)/.8); c.save(); c.translate(1090,lerp(600,985,q*q)); c.rotate(q*20); [shp(c,path(('M',0,-20),('Q',d*50,-90,d*94,-54),('Q',d*100,10,d*60,14),close=True),0xE5484D,6) for d in(-1,1)]; circ(c,0,-18,20,0xF2707A,6); c.restore()
        A(c,S,t,'toby',hx,985,1.15,face=-1,pose=[(0,'up'),('L10','point'),('ribbon','idle'),('L12','idle'),('L13','open'),('hug+.4','hug'),('L14','idle'),('L15','hips')],emo=[(0,'laugh'),('L10','happy'),('ribbon+.6','surprised'),('L11+1','sad'),('L12','angry'),('L13','happy'),('hug+.4','closed'),('L14','surprised'),('L15','happy')],look=[(0,(.5,-.3)),('L15',(.4,-.4))]); puffat(c,S,t,1640,430,.8,[(0,'happy'),('ribbon+.8','sad'),('L13','happy'),('hug','laugh')],face=-1,look=(.6,.3))
        hearts(c,1100,560,t-hg-.4,9) if h else None; c.restore()
        if T('L10')-.1<t<rb: q=t-T('L10'); d=rng(S,'L10','ribbon'); k=min(2,int(q/d*3.2)); X=W/2-190; Y=150; [(circ(c,X+i*190,Y,84,0xFFFFFF,7),(lambda c,x,y:ele(c,x-6,y+54,.18,t,'happy',shadow=False),lambda c,x,y:tuba(c,x-24,y+8,.42),lambda c,x,y:bike(c,x,y+42,.38))[i](c,X+i*190,Y)) for i in range(k+1)]; [text(c,'>',X+95+i*190,Y+18,56,0xFFFFFF,8) for i in range(k)]
    iris(c,t,S.dur)
FLY=((0,1050,850),(.16,1230,470),(.27,1560,640),(.40,1760,440),(.52,2068,600),(.60,2068,640),(.74,2300,260),(.86,2480,330),(1.,2700,905))
def flyp(k):
    for (a,x,y),(b,x2,y2) in zip(FLY,FLY[1:]):
        if k<=b: u=(k-a)/(b-a); up=y2<y; return lerp(x,x2,u),(lerp(y,y2,1-(1-u)**2) if up else lerp(y,y2,u*u))
    return FLY[-1][1:]
def boots(c,x,y,s=1.,col=0x5FB0D8): c.save(); c.translate(x,y); c.scale(s,s); shp(c,path(('M',-24,-90),('L',22,-90),('L',22,-34),('Q',64,-30,62,0),('L',-26,0),close=True),col,5); rr(c,-28,-98,54,18,5,0xFFFFFF,4); c.restore()
def pine(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); [shp(c,path(('M',a*.3,-76),('Q',a*.6,-120,a,-132+abs(a)*.6),('Q',a*.9,-90,a*.3+8,-70),close=True),0x5FAF5A,4) for a in(-44,44,-24,24,0.1)]; ell(c,0,-38,34,44,0xF2B02E,5); [c.drawLine(-26+i*16,-66,-10+i*16,-10,K(0xC98418,3)) for i in range(3)]; c.restore()
def s06(c,S,t):
    T=S.T; md,bo,pi_,fl_,pl,he=map(T,('mad','bob','ping','fly','plop','hen')); hb=lambda f:(lambda c,h:f(c,h[0]+8,h[1]+30))
    if t<bo:
        SQ(c,S,t,S.tr(t,[(0,(1500,560,1.)),('mad',(900,620,1.6),.4),('L2-.1',(2250,620,1.6),0),('L3-.1',(1500,640,1.7),0),('L4-.1',(1500,560,1.),0)]))
        A(c,S,t,'ann',740,985,1.14,face=1,pose='reach',emo='laugh',hold=hb(lambda c,x,y:boots(c,x,y,.8))); A(c,S,t,'lee',1090,985,1.14,face=-1,pose='reach',emo='happy',hold=hb(lambda c,x,y:pine(c,x,y,.9)),look=(.5,.1)); XHhen('lee',t,'sleepy',.72); XH.pop('lee')
        A(c,S,t,'rosa',2180,985,1.14,face=1,pose='hug',emo=[(0,'happy'),('L2','angry'),('E2','happy')]); tuba(c,2260,800,.85,0,.4 if T('L2')<t<T('E2') else 0,t); [duck(c,2480+i*80,1040,1.1,t+i,-1) for i in range(3)]
        A(c,S,t,'gus',1500,985,1.13,face=1,pose=[(0,'think'),('L3','open')],emo=[(0,'happy'),('E3','laugh')],look=(.3,.5)); puffat(c,S,t,1240,420,.75,'surprised',look=(.4,.6)); E_(c,S,t,560,985,.8,'surprised',look=(.6,.1)) if 0 else None
        if t>T('L4')-.4: x=lerp(500,2700,(t-T('L4')+.4)/(bo-T('L4')+.4)); mbike(c,S,t,x,1050,1.14,1,'scared')
        if t<md: x=lerp(2600,300,t/md); mbike(c,S,t,x,1050,1.14,-1,'scared')
        c.restore()
    elif t<pi_:
        SQ(c,S,t,S.tr(t,[(bo,(1080,600,1.4)),('L6-.1',(980,620,1.9),0),('L7-.1',(1230,640,1.9),0),('E7+.6',(1080,600,1.5),0)])); A(c,S,t,'bob',960,985,1.15,face=1,pose=[(0,'idle'),('L6','think'),('L8','up'),('L8+1.4','hips')],emo=[(0,'happy'),('L6','surprised'),('L8','laugh')],look=(.6,.1)); button(c,975,868,9); A(c,S,t,'toby',1240,985,1.15,face=-1,pose=[(0,'shy'),('L5','open'),('L6','shy'),('L7','shrug'),('L8','up')],emo=[(0,'shy'),('L6','sad'),('L7','sad'),('E7+.7','shy'),('L8','laugh')],look=(.6,0)); E_(c,S,t,1700,985,.85,'happy',face=-1,look=(.6,.2)); c.restore()
    elif t<pl+.0 or t<he:
        k=clamp((t-fl_+.1)/(pl-fl_+.1)); x,y=flyp(k) if t>pi_ else (1050,850); follow=t>fl_-.2; v=(1080,650,1.7) if not follow else S.tr(t,[(fl_-.2,(1080,650,1.7)),(fl_+.3,(x+60,min(700,y+120),1.35),.5)]); v=S.tr(t,[(pl,v),('L10-.1',(2560,640,1.4),.5)]) if t>pl else v; inT=.52<k<.62; SQ(c,S,t,v,sh=8*(abs(k-.62)<.05))
        bobT(c,S,t,960,985,1.15,ease((t-pi_)/.5) if t<fl_+1.4 else 1,pose=[(0,'hips'),('ping+.2','face')],emo=[(0,'surprised'),('ping+.3','shy')],look=(.6,-.4)); A(c,S,t,'toby',[(0,1240),('plop+.4',1240),('plop+.5',2420,1.2)] if t>pl else 1240,985,1.15,face=-1 if t<fl_+.3 else 1,pose=[(0,'up'),('fly','reach'),('L10','shrug')],emo=[(0,'surprised'),('L10','sad')],look=[(0,(.6,-.4)),('L10',(.5,.2))]) 
        mbike(c,S,t,1560-(1-k/.27)*110 if k<.27 else 1560+(k-.27)*2400,985,1.12,1,'surprised'); A(c,S,t,'rosa',1960,985,1.14,face=1,pose='hug',emo='surprised' if k>.5 else 'happy',look=(.3,-.6)); tuba(c,1990,800,.85,0,1 if .56<k<.68 else 0,t); puffat(c,S,t,2420,470,.8,'surprised' if k>.62 else 'happy',look=(-.6,-.5)); crate(c,2700,1000,1.05); XHhen('lee',t,'surprised' if k>.9 else 'sleepy',.72,look=(-.6,.6)); A(c,S,t,'lee',2920,985,1.14,face=-1,pose='face' if k>.8 else 'idle',emo='closed' if k<.86 else 'surprised'); XH.pop('lee')
        if not inT and t<pl+.1: (([button(c,*flyp(max(0,k-j*.018)),17,0) for j in(3,2,1)]) if follow and 0 else None); [c.drawCircle(*flyp(max(0,k-j*.015)),15-j*1.5,F(0xFFB0A8,round(.5-j*.05,2))) for j in range(1,8)] if follow else None; button(c,x,y,20,t*700)
        crate(c,2700,1000,1.05,True)
        if t<fl_+.6: ltitle(c,PNG,1130,430,110,0xFFD23F,back((t-pi_)/.15),28,-8)
        if .58<k<.74: ltitle(c,PRP,2200,330,80,0xFFD23F,back((k-.58)/.04),24,-6)
        stars(c,1560,640,clamp((k-.27)/.12),7,90) if .27<k<.39 else None; poof(c,2700,920,t-pl,70,0xF2E0A0); c.restore()
    else:
        q=t-he; SQ(c,S,t,S.tr(t,[(he,(2760,660,1.6)),('hen+1',(2700,820,2.4),.8)])); A(c,S,t,'toby',2420,985,1.15,face=1,pose=[(0,'reach'),('L11','face')],emo=[(0,'surprised'),('L11','scared')],look=(.6,.3)); u=clamp((q-.4)/.7); hx,hy=lerp(2920,2700,u),lerp(640,955,u)-150*sin(u*pi)
        A(c,S,t,'lee',2920,985,1.14,face=-1,emo='surprised',pose='face',look=(.6,.2)); crate(c,2700,1000,1.05); button(c,2700,930,17,20) if u<1 else None; hen(c,hx,hy,.92,t,'surprised' if u<1 else 'closed' if q<2.6 else 'sleepy',-1,flap=1. if 0<u<1 else 0,sq=.9*max(0,1-abs(q-1.2)/.25)); crate(c,2700,1000,1.05,True); c.restore()
    iris(c,t,S.dur)
CX,CY=1700,1000
def boxhen(c,t,emo='sleepy',look=(0,0),btn=True,**k): crate(c,CX,CY,1.1); hen(c,CX,CY-45,.98,t,emo,1,look,**k); crate(c,CX,CY,1.1,True)
def s07(c,S,t):
    T=S.T; sw,da,li,up,ra,we,ak=map(T,('swaps','dance','lift','up','rain','wet','ask'))
    if t<ra:
        lift=t>=up; k=S.tr(t,[(up,0.),('up+.4',0.),('up+1.6',1.,1.2)]) if lift else 0.; dn=ease((t-ra+1.)/.8)
        SQ(c,S,t,S.tr(t,[(0,(1700,840,2.6)),('L0+.8',(1790,690,1.75),1.),('swaps',(1560,680,1.5),.5),('L2-.1',(1700,860,2.8),0),('L3-.1',(1860,680,1.6),0),('L4-.1',(1700,860,2.8),0),('dance',(1700,600,1.3),0),('L6-.1',(1700,860,3.),0),('lift',(1560,580,1.15),0),('up+1.6',(1640,480,1.35),.8)]))
        if t<T('L0')+99 and t<sw: q=t-T('L0'); (bubble(c,1930,520,250,200,1800,820,back((q-1.6)/.4)),(ell(c,1930,528,54,68,0xFFF6E0,6),hearts(c,1930,500,q-2.2,5))) if q>1.6 and q<rng(S,'L0','E0')*.62 else (bubble(c,1930,520,250,200,1800,820,1.),button(c,1930,524,56,sin(t*3)*9)) if q>=rng(S,'L0','E0')*.62 else None
        if sw-.1<t<da: A(c,S,t,'lee',1370,985,1.14,face=1,pose='reach',emo=[(0,'happy'),('E1+.5','sad')],look=(.6,.3),hold=lambda c,h:(rr(c,h[0]-20,h[1]-34,110,66,24,0xFFFFFF,5),[c.drawLine(h[0]+q,h[1]-28,h[0]+q,h[1]+26,K(0x9AC4F0,6)) for q in(8,34,60)])); A(c,S,t,'rosa',2010,985,1.14,face=-1,pose='hug',emo=[(0,'happy'),('E3+.5','sad')],look=(.6,.3)); tubal(c,1960,840,.74)
        em='sleepy'; boxd=lambda:boxhen(c,t,S.st(t,[(0,'closed'),('swaps','sleepy')]),S.st(t,[(0,(0,0)),('L1',(-.6,0)),('L2',(0,0)),('L3',(.6,0)),('L4',(0,0)),('dance',(0,-.6)),('L6',(0,0))]))
        if t<li: boxd()
        A(c,S,t,'toby',1130,985,1.15,face=1,pose=[(0,'think'),('lift','up'),('up+1.8','face')],emo=[(0,'happy'),('swaps','sad'),('lift','happy'),('up+1.8','surprised')],look=(.6,.1)) if t<da or t>=li else None
        if da<=t<li: q=t-da; a=q*3; X=1700+sin(a)*330; puff(c,X,470+abs(cos(a*2))*-60+40,1.05,t,'laugh' if t<T('E5')+2.6 else 'sad',S.talk('puff',t),rot=sin(a*2)*22+(q*360 if 1.6<q<2.6 else 0),arms='up'); notes(c,1700,420,t,8) if t<T('L6')-.1 else None
        if t>=li:
            hx,hy=CX,CY-45-300*k; E_(c,S,t,1290,985,.98,emo=[(0,'happy'),('L7','happy'),('up+1.8','surprised')],look=(.6,.3),trunk=[(li,(130,200)),('up',(200,325),.4),('up+.4',(200,325)),('up+1.6',(215,16),1.2)]) if 1 else None
            c.save(); c.translate(0,-300*k+sin(t*9)*5*k); boxhen(c,t,'sleepy' if k<1 else 'sleepy',(0,.2)); c.restore()
        c.restore()
    else:
        w=ease((t-ra)/1.2); SQ(c,S,t,S.tr(t,[(ra,(1640,560,1.1)),('wet',(1560,700,1.7),.8),('L11-.1',(1250,620,1.4),.4),('ask',(2300,620,1.5),0),('L13-.1',(2420,640,1.8),.4)]),'twet'); 
        if t<ak:
            for i,(n,x0,x1) in enumerate((('lee',1370,-200),('rosa',2010,3700),('gus',2200,3800),('ann',2350,3300))): A(c,S,t,n,[(0,x0),(ra+1.2+i*.5,x1,6)],985,1.14,face=-1,emo='surprised',look=(.4,-.6)); 
            boxhen(c,t,'closed' if t>we else 'surprised' if t<ra+1.2 else 'sleepy',(0,-.4),wet=1.); E_(c,S,t,960,985,.9,emo=[(0,'surprised'),('wet','sad')],look=(.6,.2)); A(c,S,t,'toby',1420,985,1.15,face=1,pose=[(0,'idle'),('L10','hug')],emo=[(0,'surprised'),('wet','sad'),('L11','surprised')],look=[(0,(.6,-.4)),('wet',(.6,.4)),('L11',(-.5,-.4))]); puffat(c,S,t,1700,390,.8,'sad',col=0xD4DCEC,look=(0,.6))
        else: X=2500; A(c,S,t,'ann',X,985,1.14,face=-1,pose=[(0,'hold'),('L13+1.4','reach')],emo=[(0,'surprised'),('L13','happy')],look=(.6,.1),hold=lambda c,h:umb(c,h[0]+4,h[1]+10,1.,1.,8)); A(c,S,t,'toby',[(ak-.6,1700),(ak-.6,2210,1.)],985,1.15,face=1,pose=[(0,'hug'),('L12+1','open'),('L13+1.4','reach')],emo=[(0,'shy'),('L13+1','happy')],look=(.6,-.1)); 
        c.restore(); rain(c,t,int(220*w),x1=W+200,y1=H); 
        wld(c); splashes(c,t,40,1200 if t<ak else 1900,2200 if t<ak else 2900,880,1060); c.restore()
    iris(c,t,S.dur)
def s08(c,S,t):
    T=S.T; ho,pa,st,sd,gi,ri=map(T,('hold','party','stars','stand','give','ride')); dry=ease((t-st+.6)/1.6); 
    if T('L7')-.1<t<T('L8')-.2:
        q=t-T('L7'); L=rng(S,'L7','E7'); c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x2A3470,0x6A62B0))); w=W/2; i=0 if q<L*.42 else 1 if q<L*.62 else 2 if q<L*.75 else 3; ii=(0,L*.42,L*.62,L*.75)[i]; k=back((q-ii)/.3); c.save(); c.translate(w,H*.52)
        circ(c,0,0,400,0xF7E6B0,9); hen(c,-190,150,1.7,t,'sleepy',1,(.4,0)); c.scale(max(.01,k),max(.01,k))
        if i==0: text(c,'x 11',170,60,150,0xE5484D,16,0xFFFFFF)
        elif i==1: ell(c,170,60,90,76,0x5FB0D8,8); c.drawArc(skia.Rect.MakeLTRB(226,0,320,110),-90,180,False,K(OL,24)); c.drawArc(skia.Rect.MakeLTRB(226,0,320,110),-90,180,False,K(0x5FB0D8,10)); shp(c,path(('M',84,50),('Q',30,40,20,-30),('L',46,-34),('Q',60,20,98,20),close=True),0x5FB0D8,7); ell(c,170,-12,50,14,0x3F88B0,7); circ(c,170,-34,14,0xF2C230,6)
        elif i==2: [c.drawLine(120+j*100,150,140+j*60,-190,K(OL,24)) or c.drawLine(120+j*100,150,140+j*60,-190,K(0xC9905C,12)) for j in(0,1)]; [c.drawLine(126+j*3,110-j*62,214-j*4,110-j*62,K(OL,20)) or c.drawLine(126+j*3,110-j*62,214-j*4,110-j*62,K(0xC9905C,9)) for j in range(5)]
        else: hen(c,190,150,1.7,t+1,'surprised',-1,(.4,0))
        c.restore()
    elif t<ri:
        SQ(c,S,t,S.tr(t,[(0,(1600,600,1.3)),('hold',(1640,660,1.6),1.),('L1-.1',(1690,820,2.5),.6),('L2-.1',(1560,700,1.9),.5),('L3-.1',(1610,740,2.),.4),('party',(2300,520,1.),1.),('L5-.1',(1230,620,1.5),0),('L6-.1',(1580,700,1.9),0),('stars',(1600,560,1.15),1.),('L8-.2',(1690,840,2.7),0),('stand',(1690,830,2.4),.6),('give',(1660,860,2.8),.6),('L10-.1',(1540,740,2.2),.5),('L11-.1',(1330,620,1.4),.4)]),'tprn')
        [c.drawCircle(300+h01(51,i)*2800,60+h01(52,i)*330,4+2*sin(t*3+i),F(0xFFF6D0,round(dry*.9,1))) for i in range(50)] if dry>0 else None
        if t>pa: k=clamp((t-pa)/.8); glow(c,3000,640,420,0xFFD978,.6*k); [ (circ(c,2700+i*62,520+44*sin(i/11*pi*2)**2+40,13,PC[i%6],4),glow(c,2700+i*62,560+44*sin(i/11*pi*2)**2,50,PC[i%6],round(.5*k,1))) for i in range(11)]; [c.drawCircle(2760+i*110,690-((t*30+i*50)%120),0.1,F(0)) for i in range(0)]
        E_(c,S,t,1080,985,.95,emo=[(0,'sad'),('L4','surprised'),('L5','shy'),('stand','surprised'),('give','happy'),('L10','laugh')],look=[(0,(.6,.2)),('party',(.8,-.3)),('L5',(.6,.1))])
        std=t>sd+.6; crate(c,CX,CY,1.1); gx=S.tr(t,[(sd,1700.),('give+.5',1700.),('give+1.3',1600.,.8)]); gy=S.tr(t,[(sd,925.),('give+.5',925.),('give+1.3',985.,.8)])
        if t>sd and t<T('L10')-.3: button(c,gx,gy if not std or 1 else gy,16,(gx-1700)*3)
        hy=S.tr(t,[(sd,955.),('stand+.4',955.),('stand+1.4',905.,1.)]); hen(c,CX+(18 if std else 0),hy,.98,t,S.st(t,[(0,'closed'),('hold+.6','surprised'),('L1','sleepy'),('L1+2','sleepy'),('L3','surprised'),('party','sleepy'),('L8','sleepy'),('E8-.6','surprised'),('stand+2','happy'),('L10','closed')]),-1,S.st(t,[(0,(0,0)),('hold+.5',(.2,-.7)),('L1',(.6,-.3)),('party',(-.4,-.1)),('L8',(.4,-.1)),('stand',(.5,-.1)),('give',(.5,.5))]),sit=not std,peck=max(0,1-abs(t-gi-.5)/.35),wet=1-dry); crate(c,CX,CY,1.1,True)
        uh=lambda c,h:umb(c,h[0]+30,h[1]+26,1.12,1.,12); hb=t>T('L10')-.3
        A(c,S,t,'toby',[(0,1330),(ho,1415,.8)],985,1.15,face=1,pose=[(0,'reach'),('give+1.4','hold')] if not hb else 'hold',emo=[(0,'sad'),('hold','happy'),('L2','happy'),('L3','happy'),('L5','sad'),('L6','shy'),('stand+1','surprised'),('L10','surprised'),('E10','laugh')],look=[(0,(.6,.4)),('L5',(-.4,-.2)),('L6',(.6,.3)),('L10',(.5,.4)),('L11',(-.5,-.3))],hold=uh if not hb else hbtn(17)); (umb(c,1850,1000,1.,1.,70) if hb else None)
        c.restore(); rain(c,t,int(200*(1-dry)),x1=W+200,y1=H) if dry<1 else None
        if dry<.7: wld(c); splashes(c,t,30,1100,2300,880,1060); c.restore()
    else:
        q=t-ri; x=900+q*620; SQ(c,S,t,(x+120,560,1.12),'tnight',sh=7); E_(c,S,t,[(ri,900),(ri,900+6*620,6)] if 0 else x,985+0*q,.98,emo='laugh',walk=x/46,trunk=(210,-90),ears=1.,look=(.6,0)) if 0 else ele(c,x,985-abs(sin(q*9))*26,.98,t,'laugh',S.talk('tiny',t),1,(.6,0),walk=q*13,trunk=(210,-90+sin(t*9)*20),ears=1.); char(c,'toby',x-110,560-abs(sin(q*9))*32,1.02,1,t,sit=True,shadow=False,pose='up',emo='laugh',hold=hbtn(20)); hen(c,x-260,560-abs(sin(q*9+.4))*40,.85,t,'surprised',1,flap=.7); [c.drawCircle(x-330-i*60,960+(i%2)*30,(40-i*6)*(1+.2*sin(t*14+i)),F(0xE3D0B8,.6)) for i in range(5)]; puffat(c,S,t,x-430,430,.75,'surprised',look=(.6,0),arms='up'); c.restore(); [c.drawLine((h01(61,i)*W-t*1500)%W,h01(62,i)*H,(h01(61,i)*W-t*1500)%W+150,h01(62,i)*H,K(0xFFFFFF,6,.35)) for i in range(9)]
    iris(c,t,S.dur)
GST=(('gus',860),('ann',720),('lee',2190),('bob',2310))
def tablep(c,t,x=1640,lit=True): p=path(('M',x-230,800),('L',x+230,800),('L',x+250,985),('L',x-250,985),close=True); shp(c,p,0xFFFFFF,6); [c.drawCircle(x-190+i*54,850+(i%2)*60,12,F(PC[i%6])) for i in range(8)]; rr(c,x-240,786,480,24,6,0xF2668B,5); cake(c,x,786,.72,lit,t)
def s09(c,S,t):
    T=S.T; bm,op,sw,wh,ro,so,sp,tr=map(T,('boom','open','sew','who','rosa','song','stop','trunk'))
    if t<sw:
        s_=bm<t<bm+1.6; PT(c,S,t,S.tr(t,[(0,(1500,560,1.05)),('L1-.1',(1400,620,1.5),.4),('boom',(1500,560,1.05),.3),('L2-.1',(1170,640,1.6),.5),('open',(1280,760,2.4),.5),('L3-.1',(1340,640,1.7),.3)]) ); 
        if s_: c.restore(); PT(c,S,t,(1500+sin(t*50)*7,560+cos(t*43)*7,1.05))
        [A(c,S,t,n,x,985,1.13,face=1 if x<1640 else -1,emo=[(0,'happy'),('boom','surprised'),('L3','laugh')],pose=[(0,'idle'),('L3','up')],look=(.4,0)) for n,x in GST]; tablep(c,t); lampp(c,560+110,1000,1) if 0 else None
        A(c,S,t,'mina',1370,985,1.14,face=[(0,1),('L1',-1),('boom',-1)],pose=[(0,'idle'),('L1','up'),('E1','idle'),('open','reach'),('open+1.5','hold'),('L3','hold')],emo=[(0,'happy'),('L1','sad'),('boom','surprised'),('L2','happy'),('open+1.4','surprised'),('L3','laugh')],look=[(0,(.5,0)),('open',(.6,.4)),('L3',(.5,.2))],hold=(lambda c,h:button(c,h[0]+6,h[1]-10,17)) if t>op+1.5 else None,bob=20*abs(sin(t*9))*(T('L3')<t<T('E3')))
        A(c,S,t,'toby',[(0,300),(bm+.6,300),(bm+.7,1130,1.4)] if t>bm else 300,985,1.15,face=1,pose=[(0,'idle'),('L2','open'),('L2+3','shy'),('open','reach'),('open+1.5','idle'),('L3','shy')],emo=[(0,'shy'),('L2+1','shy'),('open','shy'),('L3','surprised'),('L3+1','laugh')],look=(.6,.1),hold=(lambda c,h:button(c,h[0]+6,h[1]-10,17)) if op<t<op+1.5 else None); puffat(c,S,t,1640,360,.8,[(0,'happy'),('L3','laugh')],look=(-.4,.5)); c.restore()
    elif t<wh:
        q=t-sw; L=rng(S,'L4','E4'); d=T('L4')+L*.55
        PT(c,S,t,S.tr(t,[(sw,(1300,760,2.3)),(d,(1300,740,2.8),.8),('L5-.1',(1240,640,1.6),.5)]))
        if t<T('L5')-.1: 
            eye=t>d-.5; flat(c,S,t,'gus',1130,1010,1.12,face=1,pose='reach',emo='happy' if eye else 'closed',look=(.6,.3)); bear(c,1330,1000,1.35,1 if eye else 0,t); nq=t*3; 
            if not eye: c.drawPath(path(('M',1353,832),('Q',1300,780+sin(nq)*30,1270+sin(nq)*22,840+cos(nq)*26)),K(0xE5484D,4)); c.drawLine(1270+sin(nq)*22,840+cos(nq)*26,1246+sin(nq)*22,862+cos(nq)*26,K(0xC9CED8,6))
            else: stars(c,1353,832,clamp((t-d+.5)/.8),8,130); hearts(c,1330,740,t-d,6)
        else: tablep(c,t,1780); A(c,S,t,'mina',1190,985,1.15,face=1,pose='hug',emo='closed',hold=lambda c,h:bear(c,h[0]-20,h[1]+66,.7,1,t)); A(c,S,t,'toby',1400,985,1.15,face=-1,pose='shy',emo='shy'); hearts(c,1290,620,t-T('L5'),9)
        c.restore()
    elif t<so:
        X=S.tr(t,[(0,560),('L8',560),('L8+.2',930,1.7)]); PT(c,S,t,S.tr(t,[(wh,(960,560,1.1)),('L6-.1',(1270,640,1.6),0),('E6+.2',(800,540,1.2),0),('L7-.1',(720,540,1.5),.4),('L8-.1',(960,580,1.2),.5),('L9-.1',(760,590,1.3),.6),('L10-.1',(900,540,1.6),0),('L11-.1',(620,620,1.7),0),('L12-.1',(860,560,1.25),.4)])) 
        tablep(c,t,1780); E_(c,S,t,X,985,.93,emo=[(0,'closed'),('L6+1.6','scared'),('L7','shy'),('L8','surprised'),('L8+1','happy'),('L9','surprised'),('L10','happy'),('E11+.4','happy'),('L12','happy'),('L13','laugh')],face=[(0,1),('L9',-1)],look=[(0,(.6,0)),('L7',(.6,.3)),('L9',(.7,.2))],ears=.6*(t>T('L13'))); lampp(c,X+60 if t<T('L8') else 620,1000,1)
        A(c,S,t,'mina',[(0,1190),('L8+.6',1360,.8)],985,1.15,face=-1 if t>wh+.2 else 1,pose=[(0,'hug'),('L6','pointup'),('L7','idle'),('L8','up'),('L9','idle')],emo=[(0,'happy'),('L6','surprised'),('L8','laugh'),('L9','happy')],look=(.6,-.4),hold=(lambda c,h:bear(c,h[0],h[1]+60,.6,1,t)) if t<T('L8')+.5 else None); A(c,S,t,'toby',[(0,1400),('L8+.6',1530,.8)],985,1.15,face=-1,pose=[(0,'idle'),('L6+1','face'),('L7','shrug'),('L8','up')],emo=[(0,'happy'),('L6','shy'),('L8','laugh')],look=(.6,-.3))
        if t>ro-.8: A(c,S,t,'rosa',[(ro-.8,-100),(ro-.7,520,1.6)],985,1.14,face=1,pose=[(0,'shy'),('L9','open'),('L10','shy'),('L11','open'),('L13','up')],emo=[(0,'sad'),('L11','shy'),('E11+.6','happy'),('L13','laugh')],look=(.6,-.4))
        hearts(c,700,480,t-T('L13'),9) if t>T('L13') else None; c.restore()
    elif t<sp:
        n=6; D=(sp-so)/n; ph=min(n-1,int((t-so)/D)); u=t-so-ph*D; b=lambda i:26*abs(sin(t*6.6+i)); L_='laugh'
        if ph in(0,5):
            PT(c,S,t,(1500+50*sin(t),540,1.02)); ele(c,1180,985-b(0)*.6,.95,t,L_,.4*abs(sin(t*6)),1,trunk=(200,-120+sin(t*7)*40),ears=1.,bow=0); tablep(c,t,1790); [char(c,n_,x,985,1.13,1 if x<1700 else -1,t,pose='dance',emo=L_,bob=b(i),talk=.4) for i,(n_,x) in enumerate((('rosa',760),('gus',640),('mina',1500),('toby',2110),('ann',2240),('lee',2370)))]; hen(c,1080,470-b(0)*.6,.85,t,'sleepy',1); [duck(c,1420+i*76,1050-b(i)*.6,1.1,t,1) for i in range(3)]; puffat(c,S,t,1790,330,.85,L_,arms='up'); notes(c,1500,560,t,9)
            if ph==5: x=lerp(300,3000,u/D); mbike(c,S,t,x,1060,1.12,1,'scared')
        elif ph==1: # tuba and trunk
            c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0xF2668B,0xFFC98A))); w=W/2; [c.drawArc(skia.Rect.MakeLTRB(w-r,H*.4-r,w+r,H*.4+r),0,360,False,K(0xFFFFFF,14,.25)) for r in[((t*380+i*260)%1300)+40 for i in range(5)]]; char(c,'rosa',w-420,1230,1.7,1,t,pose='hug',emo=L_,shadow=False,bob=b(0)); tuba(c,w-300,H*.72-b(0),1.4,6*sin(t*6.6),abs(sin(t*6.6)),t); ele(c,w+560,1330-b(1),1.35,t,L_,.6*abs(sin(t*6.6)),-1,trunk=(200,-170+sin(t*6.6)*60),ears=1.,shadow=False); notes(c,w,H*.6,t,12)
        elif ph==2: # everybody rides Tiny
            x=700+u*230; SQ(c,S,t,(x+120,540,1.02),'tnight'); ele(c,x+100,1000-b(0)*.5,1.0,t,L_,.4,1,(.5,0),walk=t*8,trunk=(210,-60+sin(t*7)*40),ears=.6); [char(c,n_,x+q,560-b(0)*.6-(i==1)*10,.86,1,t,sit=True,shadow=False,pose='up',emo=L_,talk=.4) for i,(n_,q) in enumerate((('lee',-130),('mina',-20),('toby',90)))]; [duck(c,x-420-i*90,1040,1.15,t,1,walk=t*13+i) for i in range(4)]; notes(c,x+100,420,t,8)
        elif ph==3: # hens everywhere
            c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,(0x5FB0D8,0xBFEBD8))); [hen(c,W*(i%5+.5)/5,H*(i//5+.86)/3-b(i),1.35,t+i*.2,'closed' if (int(u*2.4)+i)%4 else 'surprised',1 if i%2 else -1,flap=.8) for i in range(15)]; [button(c,W*(i%4+1)/5,H*(i//4+.15)/3+20,30,t*160+i*50) for i in range(12)]
        else: # Bob and his trousers
            PT(c,S,t,(1500,620,1.35)); dn=.5+.5*sin(t*3.3); bobT(c,S,t,1500,985,1.3,dn,pose='shrug' if dn>.5 else 'hips',emo='surprised' if dn>.5 else L_); [char(c,n_,x,985,1.13,1 if x<1500 else -1,t,pose='dance',emo=L_,bob=b(i),talk=.4) for i,(n_,x) in enumerate((('ann',1180),('gus',1000),('mina',1800),('toby',1960)))]; bear(c,2110,1000,1.,1,t); notes(c,1500,560,t,8)
        c.restore() if ph in(0,2,4,5) else None; confetti(c,t,40); ltitle(c,HB,W/2,110,84,0xFFFFFF,back(t-so)*(1+.02*sin(t*7)),26,1.5*sin(t*3)) if ph in(0,5) else None; [flash(c,max(0,1-abs(t-so-i*D)/.12)*.6,0xFFF3C4) for i in range(1,n)]
    else:
        q=t-tr; hx=1530; k=ease((q-.3)/.9); x=lerp(400,hx,clamp((t-sp)/(tr+.2-sp))); PT(c,S,t,S.tr(t,[(sp,(1250,560,1.1)),('trunk',(1450,520,1.2),.5),('L15-.1',(1350,460,1.6),.5)])); [A(c,S,t,n,xx,985,1.13,face=1 if xx<1500 else -1,emo=[(0,'surprised'),('L15','laugh')],pose=[(0,'face'),('L15','up')],look=(.4,-.2)) for n,xx in(('mina',1990),('toby',2110),('gus',760),('rosa',2250))]
        E_(c,S,t,1180,985,.98,emo=[(0,'happy'),('E15','laugh')],look=(.7,0),trunk=[(0,(130,190)),('trunk-.1',(200,60),.4),('trunk+.3',(230,-10)),('trunk+1.2',(230,-170),.9)]); dy=-190*k; c.save(); c.translate(0,dy+sin(t*4)*6*k); mbike(c,S,t,x,985,1.05,1,'scared' if q<1.1 else 'surprised' if t<T('E15') else 'laugh',spd=9); c.restore(); c.restore()
    iris(c,t,S.dur)
def egg(c,x,y,s=1.,cr=0): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,-34,28,36,0xFFF3E0,5); c.drawPath(path(('M',-26,-36),('L',-14,-46),('L',-4,-32),('L',8,-46),('L',18,-34),('L',26,-42)),K(OL,4)) if cr else None; c.restore()
def s10(c,S,t):
    T=S.T; be,la,cr=map(T,('belt','last','crack'))
    if t<la:
        q=t-be; SQ(c,S,t,S.tr(t,[(0,(1420,560,1.05)),('L1-.1',(1510,620,1.6),.5),('belt',(1560,600,1.3),.4)])); A(c,S,t,'ann',900,985,1.14,face=1,pose=[(0,'reach'),('L0+4','idle')],emo='happy',hold=lambda c,h:pine(c,h[0]+10,h[1]+30,.8)); A(c,S,t,'lee',1140,985,1.14,face=-1,pose=[(0,'open')],emo='laugh'); [duck(c,700+i*76,1045,1.05,t,1) for i in range(3)]
        d=q>.9; bobT(c,S,t,1500,985,1.15,0. if d else .5,pose=[(0,'hips'),('L1','shrug'),('belt+1','up')],emo=[(0,'happy'),('L1','shy'),('belt+1','laugh')],look=(.5,0)); E_(c,S,t,2090,985,.9,face=-1,emo=[(0,'happy'),('belt','laugh')],trunk=[(0,(120,200)),('belt',(240,110),.6),('belt+1.2',(120,200),.6)],look=(.6,.2))
        if d: rr(c,1428,858,146,26,8,0xE5484D,5); [shp(c,path(('M',1504,870),('Q',1504+a*40,836,1504+a*66,860),('Q',1504+a*60,890,1504,872),close=True),0xE5484D,5) for a in(-1,1)]; stars(c,1500,860,clamp((q-.9)/.8),8,150)
        c.restore()
    else:
        SQ(c,S,t,S.tr(t,[(la,(1700,560,1.3)),('E2',(1700,700,1.8),1.4),('L3-.1',(1560,620,1.5),.4),('crack',(1790,790,2.6),.6)])); A(c,S,t,'mayor',1450,985,1.17,face=1,pose=[(0,'idle'),('L3','think'),('crack','face')],emo=[(0,'happy'),('L3','surprised'),('crack+1.6','laugh')],look=[(0,(-.4,-.3)),('crack',(.7,.3))]) if 0 else None
        XH['mayor']=lambda c,C,t_,tk,e:(ell(c,-4,-44,62,22,0x5A3C28,0)); mayhat(c,S,t,T); XH.pop('mayor'); X,Y=1800,985; rr(c,X-90,Y-150,180,150,8,0xB07A4E,6); rr(c,X-104,Y-164,208,24,6,0xC9905C,5); Y2=Y-164
        # the hat, upside down, with the hen inside
        up=t>cr+.2; hen(c,X+(70*ease((t-cr-.2)/.8) if up else 0),Y2-(62 if not up else 62-44*0),.95,t,S.st(t,[(0,'closed'),('L3','sleepy'),('crack','surprised'),('L4+1','happy')]),1,sit=not up,look=(-.3,.5) if up else (0,0)) if not up else hen(c,X+190,985,1.05,t,'happy' if t>T('L4') else 'surprised',-1,sit=False,look=(.6,-.3))
        if up: egg(c,X,Y2-66,1.1,0); [c.drawLine(X+cos(a)*70,Y2-100+sin(a)*70,X+cos(a)*100,Y2-100+sin(a)*100,K(0xFFF3A0,7,.9)) for a in[pi+i*pi/6 for i in range(7)]]
        shp(c,path(('M',X-60,Y2-76),('L',X-50,Y2),('L',X+50,Y2),('L',X+60,Y2-76),close=True),0x2E2440,6); c.drawLine(X-56,Y2-52,X+56,Y2-52,K(0xF2C230,14)); ell(c,X,Y2-76,90,13,0x2E2440,5) if not up else c.drawArc(skia.Rect.MakeLTRB(X-90,Y2-89,X+90,Y2-63),0,180,False,K(0x2E2440,14))
        A(c,S,t,'toby',2200,985,1.15,face=-1,pose=[(0,'idle'),('crack+.4','up')],emo=[(0,'happy'),('crack','surprised'),('L4','laugh')],look=(.6,.2)); A(c,S,t,'mina',2360,985,1.14,face=-1,pose='hug',emo=[(0,'happy'),('crack','surprised'),('L4','laugh')],look=(.6,.2),hold=lambda c,h:bear(c,h[0]-6,h[1]+60,.6,1,t)); puffat(c,S,t,1980,420,.75,[(0,'happy'),('L4','laugh')],look=(-.5,.6)); hearts(c,X+190,820,t-T('L4')-.4,8) if t>T('L4')+.4 else None; c.restore()
    iris(c,t,S.dur)
def mayhat(c,S,t,T):
    """the mayor without his hat"""
    import eng as E0
    o=E0.hair_front
    def h(c,n,C,f,t): (ell(c,-C['hr']-2,4,12,22,0x6B4A32),shp(c,path(('M',-58,-30),('Q',-30,-66,0,-58),('Q',34,-64,62,-26),('Q',10,-50,-58,-30),close=True),0x6B4A32,5)) if n=='mayor' else o(c,n,C,f,t)
    E0.hair_front=h
    try: A(c,S,t,'mayor',1450,985,1.17,face=1,pose=[(0,'idle'),('L3','think'),('crack','face')],emo=[(0,'happy'),('L3','surprised'),('crack+1.6','laugh')],look=[(0,(-.4,-.3)),('crack',(.7,.3))])
    finally: E0.hair_front=o
def s11(c,S,t):
    SQ(c,S,t,(1700,540,1.)); c.restore()
    def fr(): w=W/2; ele(c,w-20,1040-14*abs(sin(t*5)),.98,t,'laugh',.4*abs(sin(t*6)),1,trunk=(190,-130+sin(t*5)*40),ears=.8,bow=1); hen(c,w-140,520-14*abs(sin(t*5)),.9,t,'sleepy',1); bear(c,w+300,1050,1.05,1,t); [button(c,(i*230-t*120)%(W+300)-150,1050-abs(sin(t*4+i))*60,26,-t*150) for i in range(9)]
    endcard(c,S,t,(('mayor',-850),('rosa',-700),('mina',-560),('toby',-430),('bob',440),('ann',580),('lee',720),('gus',860)),fr)
from scenes import sub
FN={n:globals()[n] for n in SC}
