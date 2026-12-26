CUES=[('s01',0,'peek','lull',.85),('s01','title-.1','END','fan',1.1),('s02',0,'squeak-.2','bounce',.75),('s02','giggle','L6+2','sneak',.6),('s02','L6+2','END','lull',.7),('s03',0,'L3-.2','bounce',.75),('s03','pop','L12-.2','sneak',.7),('s03','L12','L14+.4','lull',.7),('s03','happy','END','dance',.8),
('s04',0,'snore','sneak',.75),('s04','snore','wake','lull',.6),('s04','wake+.4','END','bounce',.7),('s05',0,'dance-.1','bounce',.7),('s05','dance','L6-.3','dance',.9),('s05','L6','L9','sneak',.75),('s05','sad','END','storm',.4),('s06',0,'L5-.3','lull',.85),('s06','L5','END','warm',.85),('s07',0,'sing-.4','dream',.6),
('s07','sing+.3','join','song:1:tg',1.05),('s07','join','L6-.5','song:1:teg',1.15),('s07','L6','END','warm',.95),('s08',0,'msing-.2','bounce',.75),('s08','L3','song1-.6','sneak',.6),('s08','song1','song2','song:1:tg',1.0),('s08','song2','all','song:1:teg',1.15),('s08','all','end','song:2:tegad',1.35),('s08','L6','cheer','warm',.7),('s08','cheer','END','fan',1.0),
('s09',0,'hill','bounce',.7),('s09','hill','close','dream',.8),('s09','close','END','warm',1.0),('s10',0,'END','song:1:tegad',1.1)]
def crowd(d,g=.16):
    t=T(d); x=sum(bp(nz(d),f,f*1.35)*(.55+.45*np.sin(2*np.pi*(2.3+i*.7)*t+i)) for i,f in enumerate((320,520,760,1150,1700))); return norm(x*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.6),g)
def claps(d,g=.3):
    x=np.zeros(int(d*SR)); 
    for i in range(int(d*34)): j=int(rng.random()*(len(x)-3000)); y=bp(nz(.05),900,4200)*np.exp(-T(.05)*70); x[j:j+len(y)]+=y*(.3+.7*rng.random())
    return norm(x*np.minimum(1,(d-T(d)[:len(x)])/.8),g)
def moo(): t=T(1.1); f=150+25*np.sin(np.pi*t/1.1); return norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),120,900)*np.sin(np.pi*t/1.1)**.6,.4)
def snore(): t=T(1.5); return norm(bp(nz(1.5),90,520)*(.5+.5*np.sign(np.sin(2*np.pi*31*t)))*np.sin(np.pi*t/1.5)**1.5,.35)
def effects():
    fx('s01',0,wind(rng_('s01',0,'title'),.1)); fx('s01','peek+.6',boing(),.7); fx('s01','peek+2.5',tone(900,300,.3,.25)); [fx('s01',f'title+{.6+i*.09:.2f}',pop(),.5) for i in range(4)]; fx('s01','title+.4',chime(8))
    fx('s02',0,birds(9)); fx('s02',.2,tone(392,392,.13,.22,(1,.6,.5,.3))); fx('s02',.4,tone(523,523,.3,.25,(1,.6,.5,.3))); D=rng_('s02','squeak','faint'); q=[(392,520),(523,700),(659,1050),(587,430),(523,1300),(440,1500)]
    for i,(a,b) in enumerate(q): fx('s02',f'squeak+{.1+i*D/6.4:.2f}',tone(a,b,D/7,.42,(1,.7,.5,.35,.2),vib=3))
    fx('s02','faint',quack()); fx('s02','faint+.35',tone(900,200,.35,.25)); fx('s02','faint+.6',thud()); fx('s02','giggle',crowd(1.6,.14))
    fx('s03',0,steps(rng_('s03',0,'arrive'),3.2)); fx('s03','arrive',wind(20,.05)); fx('s03','pop',boing()); fx('s03','pop+.55',thud(),.6); fx('s03','happy',chime(8)); [fx('s03',f'happy+{i*.55:.2f}',boing(),.35) for i in range(5)]
    fx('s04',0,crickets(rng_('s04',0,'END'),.022)); D=rng_('s04','snore','L8')
    for i in range(int(D/2.5)): fx('s04',f'snore+{i*2.5+.2:.1f}',snore()); fx('s04',f'snore+{i*2.5+1.5:.1f}',tone(500,260,.6,.13,(1,.2)),1.) ; fx('s04',f'snore+{i*2.5+1.9:.1f}',snore(),.45,.5) if i else None
    fx('s04','wake',thud(1.)); fx('s04','wake+.05',clang(),.5); fx('s04','wake+.3',quack())
    fx('s05',0,birds(4)); fx('s05','dance',claps(rng_('s05','dance','L3'),.2)); fx('s05','cake',crowd(rng_('s05','cake','moo'),.15)); fx('s05','cake',steps(rng_('s05','cake','moo'),7,.1)); [fx('s05',f'moo+{i*.8:.1f}',moo()) for i in range(3)]; fx('s05','moo+2.6',motor(2,.08)); fx('s05','moo+2.9',tone(420,420,.2,.25,(1,.6,.5))); [fx('s05',f'moo+{4.7+i*.35:.2f}',tone(880 if i%2 else 1100,880 if i%2 else 1100,.3,.22,(1,.3),dec=6)) for i in range(4)]
    fx('s05','fade',tone(700,180,2.4,.15,(1,.2),vib=.6)); fx('s05','fade+.5',wind(5,.1)); fx('s06',0,crickets(rng_('s06',0,'END'),.018)); fx('s06','go+.6',steps(2.4,5))
    fx('s07',0,wind(rng_('s07',0,'sing'),.09)); fx('s07',.4,steps(rng_('s07',0,'in')-.8,2.6)); [fx('s07',x,plip(),.7) for x in(1.7,4.1,7.3,11.2,15.8)]; [fx('s07',f'sing+{i*4+2}',chime(4),.3) for i in range(7)]; fx('s07','light',chime(8),1.2); fx('s07','light+.5',chime(8))
    fx('s08',0,crowd(3,.12)); D=rng_('s08','msing','L2')-.9
    for i,(a,b) in enumerate([(196,130),(165,247),(262,185),(147,220),(294,150),(220,110)]): fx('s08',f'msing+{.1+i*D/6.2:.2f}',tone(a,b,D/6.6,.5,(1,.9,.7,.6,.5,.4,.3),vib=2.5))
    fx('s08','L3+.5',claps(1.5,.14)); fx('s08','stage',steps(2,3)); fx('s08','L5-.6',boing(),.5); fx('s08','all',claps(rng_('s08','all','end'),.1)); fx('s08','end-.4',claps(rng_('s08','end','L6')+2,.3)); fx('s08','end-.4',crowd(3,.2)); fx('s08','L9+.5',chime(8)); fx('s08','cheer',claps(rng_('s08','cheer','END'),.32)); fx('s08','cheer',crowd(rng_('s08','cheer','END'),.24))
    fx('s09',0,birds(8)); fx('s09','hill',wind(rng_('s09','hill','END'),.05)); fx('s09','L6',chime(8)); fx('s09','close',chime(8),.7); [fx('s10',.3+i*.1,pop(),.6) for i in range(8)]; fx('s10','end',chime(8))
