"""Shared helpers that any episode may import (no episode data in here)."""
from scenes import *
import scenes as _s
PC=(0xF2668B,0xFFC928,0x5FB0D8,0x7CC36A,0x9A7BE8,0xF08A3C)
def flower(c,x,y,r,col): [c.drawCircle(x+r*cos(q*1.257),y+r*sin(q*1.257),r*.75,F(col)) for q in range(5)]; c.drawCircle(x,y,r*.6,F(0xF08A3C if col!=0xF08A3C else 0xFFF3B0))
def puffat(c,S,t,x,y,s=.78,emo='happy',**k):
    x=S.tr(t,x) if isinstance(x,list) else x; y=S.tr(t,y) if isinstance(y,list) else y; e=S.st(t,emo) if isinstance(emo,list) else emo; l=k.pop('look',(.2,0)); a=k.pop('arms','idle')
    puff(c,x,y,s,t,e,S.talk('puff',t),look=S.st(t,l) if isinstance(l,list) else l,arms=S.st(t,a) if isinstance(a,list) else a,**k)
def seat(c,S,t,n,x,y,s=1.1,talk=None,**k):
    """someone sitting on a seat at height y, legs hanging in front"""
    C=CH[n]; f=k.get('face',1)
    for q in('pose','emo','look'):
        if isinstance(k.get(q),list): k[q]=S.st(t,k[q])
    char(c,n,x,y,s,f,t,sit=True,shadow=False,talk=S.talk(n,t) if talk is None else talk,**{q:v for q,v in k.items() if q!='face'})
    for d in(-1,1): X=x+(d*C['wh']*.4+18*f)*s; c.drawLine(X,y+4,X+6*f,y+62*s,K(OL,32*s)); c.drawLine(X,y+4,X+6*f,y+62*s,K(C['leg_c'],22*s)); ell(c,X+16*f*s,y+70*s,25*s,12*s,C['shoe'],5)
def flat(c,S,t,n,x,y,s=1.05,**k):
    """someone sitting on the ground, legs out in front"""
    C=CH[n]; f=k.get('face',1)
    for q in('pose','emo','look'):
        if isinstance(k.get(q),list): k[q]=S.st(t,k[q])
    c.drawOval(skia.Rect.MakeLTRB(x-80*s,y-10,x+120*s*f if f>0 else x+80*s,y+16),F(0x1A1030,.18))
    char(c,n,x,y-16*s,s,f,t,sit=True,shadow=False,talk=k.pop('talk',S.talk(n,t)),**{q:v for q,v in k.items() if q!='face'})
    for d in(0,1): Y=y-14*s+d*14*s; c.drawLine(x+10*f*s,Y,x+86*f*s,Y+6,K(OL,32*s)); c.drawLine(x+10*f*s,Y,x+86*f*s,Y+6,K(C['leg_c'],22*s)); ell(c,x+96*f*s,Y-8*s,14*s,24*s,C['shoe'],5)
def treat(c,x,y,s=1.):
    """cake in English, laddoos in Hindi and Punjabi"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if CL=='en': ell(c,0,6,84,15,0xFFFFFF,5); rr(c,-58,-62,116,64,12,0xF7D9A8,5); c.drawRect(skia.Rect.MakeLTRB(-55,-36,55,-24),F(0xE8607A)); shp(c,path(('M',-60,-50),('Q',-62,-78,-40,-78),('L',40,-78),('Q',62,-78,60,-50),('Q',46,-34,32,-50),('Q',16,-36,0,-50),('Q',-16,-34,-32,-50),('Q',-46,-36,-60,-50),close=True),0xFFFFFF,5); circ(c,0,-88,12,0xE5484D,4)
    else: ell(c,0,6,84,15,0xFFFFFF,5); [(circ(c,a,b,26,0xF2A93A,5),[c.drawCircle(a-9+i*9,b-8+(i%2)*12,3,F(0xD9822B)) for i in range(3)]) for a,b in((-46,-16),(0,-14),(46,-16),(-23,-54),(23,-54),(0,-90))]
    c.restore()
def confetti(c,t,n=44,k0=.2):
    for i in range(n): k=(t*k0+h01(i,1))%1; x=h01(i,2)*W+sin(t*2+i)*30; c.save(); c.translate(x,k*(H+80)-40); c.rotate(t*130+i*40); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(ROOF[i%6] if i%2 else 0xFFD84A)); c.restore()
def poof(c,x,y,q,r=120,col=0xFFFFFF):
    if 0<q<.6: [c.drawCircle(x+cos(i*.7)*r*(q*2+.4),y+sin(i*.7)*r*.8*(q*2+.4),56*(1-q/.6)+.1,F(col,.85)) for i in range(9)]
def zzz(c,x,y,t,col=0xDDE6FF): [text(c,'z',x+k*70,y-k*130,int(30+k*44),col,8,0x3A2A6F) for k in((t*.35+i/3)%1 for i in range(3))]
def endcard(c,S,t,folk,front):
    cr=S.T('cred')
    for i,(n,x) in enumerate(folk): k=back(clamp((t-.3-i*.1)/.5)); po=('dance','up','wave'); char(c,n,W/2+x,1015+(1-k)*500,1.13,1 if x<80 else -1,t,pose=po[(i+int(t/2.4))%3],emo='happy' if (i+int(t/3))%3 else 'laugh',bob=26*abs(sin(t*5+i*.8)),talk=.3 if i%2 else 0,shadow=False)
    front()
    if t<cr: title(c,t-.4,ENDT[0],250,190,0xFFD23F,.08,36)
    else:
        q=t-cr; title(c,q,ENDT[1],150,88,0xFFD23F,.03,28); s=TITLE[0]+' '+TITLE[1]
        if q>1.2: text(c,s,W/2,245,50,0xFFFFFF,14,0x3A2A6F) if CL=='en' else ltitle(c,s,W/2,245,50,0xFFFFFF,1,14)
    dark(c,clamp((t-S.dur+.5)/.45)); iris(c,t,S.dur,o=False)
def tint(f,w,col):
    def g(c): f(c); mulA(c,w,max(H,1080),col)
    return surf(w,max(H,1080),g,True)
def images(d):
    """add backgrounds: images({'name':function returning an image})"""
    old=_s.IM
    @lc(None)
    def IM2(k): return d[k]() if k in d else old(k)
    _s.IM=IM2; return IM2
