TH=mel("C5:.5 D5:.5 E5:1 G5:1 E5:1 | D5:.5 E5:.5 G4:1 B4:2 | A4:.5 B4:.5 C5:1 F5:1 C5:1 | D5:2 B4:1 r:1 | C5:.5 D5:.5 E5:1 G5:1 C6:1 | B5:.5 A5:.5 E5:1 C5:2 | D5:1 F5:.5 E5:.5 D5:1 B4:1 | C5:3 r:1"); THC=['C','Em','F','G','C','Am','G','C']
SN=mel("A4:.5 A4:.5 r:.5 C5:.5 r:.5 D#5:.5 E5:.5 r:.5 | F5:.5 E5:.5 r:.5 D5:.5 r:1 A4:1 | G#4:.5 B4:.5 r:.5 E5:.5 r:.5 D5:.5 B4:.5 r:.5 | C5:.5 r:.5 E4:.5 r:.5 A4:1 r:1 | A4:.5 C5:.5 r:.5 E5:.5 r:.5 A5:.5 G5:.5 r:.5 | F5:.5 r:.5 D5:.5 E5:.5 F5:1 r:1 | E5:.5 r:.5 G#4:.5 B4:.5 D5:.5 C5:.5 B4:.5 r:.5 | A4:.5 r:.5 E4:.5 r:.5 A4:1 r:1")
BO=mel("E5:.5 r:.5 C5:.5 E5:.5 G5:1 r:1 | F5:.5 r:.5 D5:.5 F5:.5 A5:1 r:1 | G5:.5 E5:.5 C5:.5 E5:.5 D5:.5 B4:.5 G4:.5 r:.5 | C5:.5 D5:.5 E5:.5 r:.5 C5:1 r:1 | A4:.5 r:.5 C5:.5 F5:.5 A5:1 r:1 | G5:.5 r:.5 E5:.5 C5:.5 E5:1 r:1 | D5:.5 E5:.5 F5:.5 D5:.5 B4:.5 G4:.5 B4:.5 r:.5 | C5:.5 r:.5 G4:.5 r:.5 C5:1 r:1"); BOC=['C','Dm','G','C','F','C','G','C']
assert TH[1]==BO[1]==SN[1]==32
CUES=[('s01',0,'L2-.3','lull',.85),('s01','L2','title-.3','sneak',.75),('s01','title-.1','END','fan',1.1),('s02',0,'L2-.3','bounce',.75),('s02','board','stare-.1','sneak',.7),('s02','L8','END','bounce',.75),('s03',0,'L1-.2','bounce',.75),('s03','L1','L9-.3','sneak',.75),('s03','L9','END','bounce',.8),
('s04',0,'think-.2','bounce',.72),('s04','think','door-.2','sneak',.7),('s04','door','END','dream',.85),('s05',0,'here-.4','dream',.75),('s05','here','empty-.3','warm',.7),('s05','empty','sun-.2','sneak',.55),('s05','sun','L12-.3','bounce',.7),('s05','L12','L14-.2','sneak',.7),('s05','L14+1','END','lull',.5),
('s06',.6,'L4-.5','lull',.6),('s06','L4','L7-.3','dream',.7),('s06','L7','L10-.3','lull',.7),('s06','L10','END','warm',.95),('s07','burst','L3-.4','fan',.85),('s07','L3','song-.2','bounce',.85),('s07','song','end','song:2:tegad',1.35),('s07','now','END','warm',.8),
('s08',0,'home','dream',1.0),('s08','home','set-.2','lull',.75),('s08','set','dark-.2','warm',.8),('s08','dark+1','L6-.2','lull',.65),('s08','L6','END','warm',1.0),('s09',0,'butter-.1','bounce',.75),('s09','butter','close-.3','dance',.85),('s09','close','END','warm',1.05),('s10',0,'END','dance',1.05)]
def crowd(d,g=.16):
    t=T(d); x=sum(bp(nz(d),f,f*1.35)*(.55+.45*np.sin(2*np.pi*(2.3+i*.7)*t+i)) for i,f in enumerate((320,520,760,1150,1700))); return norm(x*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.6),g)
def claps(d,g=.3):
    x=np.zeros(int(d*SR))
    for i in range(int(d*34)): j=int(rng.random()*(len(x)-3000)); y=bp(nz(.05),900,4200)*np.exp(-T(.05)*70); x[j:j+len(y)]+=y*(.3+.7*rng.random())
    return norm(x*np.minimum(1,(d-T(d)[:len(x)])/.8),g)
def hum(d,g=.1):
    x=np.zeros(int(d*SR)); f=[523,587,659,784,659,587]
    for i in range(int(d/.32)): y=tone(f[i%6],f[i%6]*1.01,.3,1,(1,.2),vib=.6); j=int(i*.32*SR); y=y[:len(x)-j]; x[j:j+len(y)]+=y
    return x*g
def tick(d,g=.16):
    x=np.zeros(int(d*SR)); y=norm(bp(nz(.03),1800,5000)*np.exp(-T(.03)*160),1)
    for i in range(int(d)): j=int(i*SR); x[j:j+len(y)]+=y*(1 if i%2 else .7)
    return x*g
def hic(): return np.concatenate([tone(380,880,.12,.45,(1,.4)),np.zeros(1500),tone(300,220,.1,.15)])
def flutter(d,g=.1): t=T(d); return norm(bp(nz(d),600,3200)*(.5+.5*np.sin(2*np.pi*8*t))**3*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3),g)
def hics(s,a,b):
    A,B=S[s].T(a),S[s].T(b); k=int(A/2.5)
    while k*2.5+1.95<B:
        u=k*2.5+1.95
        if u>A: put(sfx,hic(),OFF[s]+u,.8)
        k+=1
def effects():
    fx('s01',0,crickets(rng_('s01',0,'title'),.022)); fx('s01',.5,flutter(6)); fx('s01',2,chime(5),.4); fx('s01','L2+1',steps(1.6,2.4,.12)); fx('s01','net+.5',whoosh(.6,300,2500,.55)); fx('s01','net+1.05',boing(),.6); fx('s01','net+1.3',flutter(1.8,.18)); fx('s01','title+.4',chime(8)); [fx('s01',f'title+{.6+i*.09:.2f}',pop(),.5) for i in range(4)]
    fx('s02',0,birds(7)); fx('s02','board',whoosh(.4)); fx('s02','L2+1',tone(500,300,.4,.2)); fx('s02','L4+1.6',boing(),.4); fx('s02','L6-.3',tone(700,1200,.18,.3)); fx('s02','stare+.1',tone(300,200,.5,.25,(1,.5,.3))); fx('s02','stare+1.4',quack(),.7); fx('s02','L10+3',pop())
    fx('s03',0,birds(9)); fx('s03','hide+.2',whoosh(.5)); fx('s03','hide+.75',clang(),.3); fx('s03','hide+1',hum(max(2,rng_('s03','hide+1','L3')),.12)); fx('s03','E3',hum(max(1,rng_('s03','E3','L4')),.1)); fx('s03','E5',chime(5),.5); fx('s03','E6',hum(max(1.2,rng_('s03','E6','L7')),.1)); fx('s03','L10',chime(6)); fx('s03','go',steps(2.4,5))
    fx('s04',0,birds(6)); [fx('s04',m,pop(),.9) for m in('rosa','lee','bob','ducks','mayor','think')]; [fx('s04',f'lee+{.1+i*.09:.2f}',tone(f,f,.5,.16,(1,.5,.3),dec=5)) for i,f in enumerate((330,392,494,587))]; [fx('s04',f'quack+{.05+i*.4:.2f}',quack(),1.,(-.3,0,.3)[i]) for i in range(3)]; fx('s04','E10+.3',boing(),.3); fx('s04','door+3.5',chime(6),.7); fx('s04','END-2.4',creak())
    fx('s05',0,tick(rng_('s05',0,'END'))); fx('s05',.2,steps(4,3)); fx('s05','slow+1',creak(),.5); fx('s05','slow+4',creak(),.5); fx('s05','slow+6.5',thud(.35)); fx('s05','grump+.1',tone(170,120,.7,.35,(1,.7,.5,.3),vib=1)); fx('s05','empty+.3',tone(500,260,.7,.2)); hics('s05','sun-1','L10'); hics('s05','E10','L11'); fx('s05','lick+.7',plip(),1.2); fx('s05','E13',chime(4),.4)
    fx('s06',.4,steps(max(2,rng_('s06',0,'L1')-1.5),2)); fx('s06','L4-.5',boing(),.25); fx('s06','L7+2.5',hum(2,.06)); fx('s06','open+1.2',creak()); fx('s06','open+1.6',chime(8),1.2); fx('s06','open+2.6',whoosh(1.4,400,4000,.4))
    fx('s07','burst',chime(8),1.2); fx('s07','burst+.4',chime(8)); fx('s07','burst+.8',crowd(2.4,.16)); fx('s07','bite+.3',norm(bp(nz(.18),900,5000)*np.exp(-T(.18)*22),.5)); fx('s07','bite+1',pop(),1.4); fx('s07','L2',claps(2.,.16)); fx('s07','flap',flutter(max(1.5,rng_('s07','flap','gift')),.2)); fx('s07','E4-.7',chime(6)); fx('s07','song',claps(rng_('s07','song','end'),.08)); D=rng_('s07','song','end')/5
    fx('s07',f'song+{2*D+1.4:.2f}',tone(400,1100,.7,.3)); fx('s07',f'song+{2*D+2.9:.2f}',splash()); fx('s07',f'song+{2*D+3.4:.2f}',crowd(2.2,.2)); [fx('s07',f'song+{3*D+.5+i*.9:.2f}',quack(),.8,(-.3,.3)[i%2]) for i in range(7)]; fx('s07','end-.3',claps(3,.3)); fx('s07','end-.3',crowd(2.6,.2)); fx('s07','L7+1.4',boing(),.5)
    fx('s08','L0+.8',flutter(2.4)); fx('s08','fly',flutter(4,.14)); fx('s08','fly+.4',chime(8)); fx('s08','fly+4.2',tick(max(2,rng_('s08','fly+4.2','set')))); fx('s08','fly+7',chime(6)); fx('s08','L3+1.6',hic(),1.); fx('s08','E3+.2',tone(520,160,2.4,.16,(1,.2))); fx('s08','dark',crickets(rng_('s08','dark','END'),.02)); fx('s08','laugh',crowd(2.6,.14)); fx('s08','L8+.2',chime(8),.5)
    fx('s09',0,birds(10)); fx('s09',.6,flutter(3)); fx('s09','L3+.4',creak(),.7); [fx('s09',f'munch+{.5+i*.45:.2f}',norm(bp(nz(.14),1200,6000)*np.exp(-T(.14)*28),.4)) for i in range(4)]; fx('s09','butter',flutter(2.6,.2)); [fx('s09',f'butter+{.3+i*.9:.1f}',boing(),.4) for i in range(3)]; fx('s09','close',chime(8),.7); [fx('s10',.3+i*.1,pop(),.6) for i in range(8)]; fx('s10','end',chime(8))
