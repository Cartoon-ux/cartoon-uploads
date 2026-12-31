from render import *
s=skia.Surface(1280,720); c=s.getCanvas(); c.scale(1280/1920,1280/1920); CAM[:]=[960,540,1,0,0]
def T2(x,y,z,s_,col,rot):
    if CL=='en':
        c.save(); c.translate(x,y); c.rotate(rot); text(c,s_,0,12,z,0x1C1540,46,0x1C1540); text(c,s_,0,0,z,col,40,0x3A2A6F); c.restore()
    else: ltitle(c,s_,x,y-z*.3,int(z*.95),col,1,38,rot)
if EP=='ep1':
    sky(c,'gold'); glow(c,1250,420,900,0xFFE9B0,.7); lay(c,'cg2',.3,40); grandma(c,1370,400,1.02,1.2,'surprised',.55,look=(-.7,.4)); lay(c,'cg',.8,190)
    char(c,'mina',560,1330,2.35,1,1.2,pose='hug',emo='laugh',talk=.7,shadow=False); puff(c,985,770,1.65,.5,'surprised',.7,look=(.3,-.4),arms='up')
    a,b={'en':('THE LOST','CLOUD'),'hi':('खोया हुआ','बादल'),'pa':('ਗੁਆਚਿਆ','ਬੱਦਲ')}[CL]; T2(490,215 if CL=='en' else 185,158 if CL=='en' else 165,a,0xFFFFFF,-4); T2(490,400 if CL=='en' else 420,205,b,0xFFD23F,-4)
elif EP=='ep3':
    import ep3_scenes as X; sky(c,'day'); lay(c,'cw',.25,-80); lay(c,'hwet',.5,170); c.save(); c.translate(-560,160); c.drawImage(IM('whill'),0,0,LIN); c.restore(); glow(c,1420,420,760,0xFFF6C8,.5)
    X.string(c,(760,820),(1330,560),40); X.kite(c,1410,470,2.35,.35,'laugh',.6,rot=14,tail=(.35,.8),look=(-.4,.3)); char(c,'ann',520,1240,2.2,1,1.2,pose='up',emo='surprised',talk=.7,shadow=False,look=(.6,-.5)); char(c,'toby',930,1300,1.5,1,1.9,pose='up',emo='laugh',talk=.6,shadow=False)
    a,b={'en':('THE KITE','WON\'T COME DOWN!'),'hi':('ज़िद्दी','पतंग'),'pa':('ਜ਼ਿੱਦੀ','ਪਤੰਗ')}[CL]; T2(470,200 if CL=='en' else 165,150 if CL=='en' else 180,a,0xFFFFFF,-4); T2(600 if CL=='en' else 520,350 if CL=='en' else 420,98 if CL=='en' else 215,b,0xFFD23F,-4)
elif EP=='ep4':
    import ep4_scenes as X; sky(c,'night'); lay(c,'cn',.3,-60); X.rays(c,1060,620,1.,.13); glow(c,1080,640,620,0xFFE27A,.6)
    X.heads(); char(c,'mina',430,1300,2.2,1,1.2,pose='hold',emo='surprised',talk=.7,shadow=False,hold=X.lens,look=(.7,0)); XH.clear(); XB.clear(); char(c,'gus',1610,1330,1.95,-1,1.2,pose='hug',emo='scared',talk=.3,shadow=False,look=(.7,.2)); X.tin(c,1130,1010,2.1,1.,1.,.8); X.dayc(c,1130,600,1.75,.35,0xFFD23F,'laugh',.7)
    a,b={'en':('WHO TOOK','TUESDAY?'),'hi':('मंगलवार','कहाँ गया?'),'pa':('ਮੰਗਲਵਾਰ','ਕਿੱਥੇ ਗਿਆ?')}[CL]; T2(560,190 if CL=='en' else 160,150 if CL=='en' else 170,a,0xFFFFFF,-4); T2(600,370 if CL=='en' else 400,200 if CL=='en' else 180,b,0xFFD23F,-4)
elif EP=='ep5':
    import ep5_scenes as X; sky(c,'gold'); glow(c,1200,560,900,0xFFF3C4,.7); lay(c,'cw',.25,-60,a=.8); lay(c,'plain',.5,150)
    X.dragon(c,1340,1150,1.62,1.3,'surprised',.35,-1,'hold',hold=lambda c,h:X.mjar(c,h,1.5),shadow=False,look=(.5,.2)); char(c,'ann',470,1290,2.0,1,1.2,pose='shrug',emo='surprised',talk=.7,shadow=False,look=(.7,-.4)); ltitle(c,'?',760,560,260,0xFFD23F,1,40,12)
    a,b={'en':('SORRY!','FOR WHAT?'),'hi':('माफ़ी!','किस बात की?'),'pa':('ਮਾਫ਼ੀ!','ਕਿਸ ਗੱਲ ਦੀ?')}[CL]; T2(430,190 if CL=='en' else 170,190,a,0xFFD23F,-4); T2(480,385 if CL=='en' else 400,130 if CL=='en' else 145,b,0xFFFFFF,-4)
elif EP=='ep6':
    import ep6_scenes as X; CAM[:]=[1300,540,1,0,0]; X.bbase(c,None,3.); c.restore(); glow(c,1240,700,760,0xFFF6C8,.6)
    X.kulfi(c,1180,1060,2.25,1.2,'laugh',.7,pose='wave',melt=.8,shades=False); X.case(c,1560,1070,2.1,-5); char(c,'toby',420,1330,2.1,1,1.2,pose='face',emo='surprised',talk=.6,shadow=False,look=(.7,-.1)); puff(c,1680,430,1.35,.5,'scared',.6,face=-1,look=(.4,.4))
    a,b={'en':('A SNOWMAN','AT THE BEACH!'),'hi':('बर्फ़ का पुतला','समंदर पर!'),'pa':('ਬਰਫ਼ ਦਾ ਪੁਤਲਾ','ਸਮੁੰਦਰ ਉੱਤੇ!')}[CL]; T2(540,170,136,a,0xFFFFFF,-4); T2(540,340 if CL=='en' else 370,112 if CL=='en' else 165,b,0xFFD23F,-4)
elif EP=='ep7':
    import ep7_scenes as X; CAM[:]=[1500,540,1,0,0]; sky(c,'night'); glow(c,1130,560,900,0x8FA0FF,.35); lay(c,'cn',.25,-200,a=.6); CAM[:]=[960,540,1,0,0]; X.beam(c,1600,240,.5,2300,.5,.2); X.lh(c,1600,900,1.0,1.,1.); lay(c,'fogb',.3,620); X.ship(c,1010,900,1.05,1.2,1,-5,'laugh',.7,pose='wave',qk=.8); lay(c,'fogf',.5,760); char(c,'mina',250,1290,1.95,1,1.2,pose='up',emo='laugh',talk=.7,shadow=False,look=(.6,-.3))
    a,b={'en':('A SHIP','ON A HILL?!'),'hi':('पहाड़ी पर','जहाज़?!'),'pa':('ਪਹਾੜੀ ਉੱਤੇ','ਜਹਾਜ਼?!')}[CL]; T2(400,180 if CL=='en' else 160,175 if CL=='en' else 165,a,0xFFFFFF,-4); T2(500 if CL=='en' else 450,370 if CL=='en' else 390,130 if CL=='en' else 200,b,0xFFD23F,-4)
elif EP=='ep8':
    import ep8_scenes as X; CAM[:]=[1000,540,1,0,0]; sky(c,'day'); lay(c,'cw',.25,-60); wld(c); c.drawImage(IM('tday'),0,0,LIN); c.restore(); glow(c,1300,700,900,0xFFF6C8,.6)
    char(c,'mayor',560,1420,2.35,1,1.2,pose='reach',emo='scared',talk=.6,shadow=False,look=(.7,-.1)); X.sf(c,'mayor',1390,1420,2.35,1,1.2,1.,.98,True,'angry',.5,(-.7,0),pose='hips'); char(c,'toby',1780,1330,1.5,-1,1.9,pose='face',emo='surprised',talk=.6,shadow=False)
    a,b={'en':('MY SHADOW','QUIT!'),'hi':('मेरा साया','भाग गया!'),'pa':('ਮੇਰਾ ਪਰਛਾਵਾਂ','ਭੱਜ ਗਿਆ!')}[CL]; T2(545,170 if CL=='en' else 150,138,a,0xFFFFFF,-4); T2(520 if CL=='en' else 500,350 if CL=='en' else 350,200 if CL=='en' else 170,b,0xFFD23F,-4)
elif EP=='ep9':
    import ep9_scenes as X; CAM[:]=[1500,540,1,0,0]; X.L_(c,None,1.,0); c.restore(); glow(c,1150,650,900,0xFFD978,.75); X.swirl(c,1.3,13,1,1380,300,560,3)
    X.book(c,'cook',930,1075,3.1,1.2,'laugh',.7,(-.2,0),1,arms='up'); X.book(c,'pir',1650,1075,3.0,1.9,'surprised',.6,(-.4,-.1),1,arms='up'); X.book(c,'blue',1290,1080,2.7,.6,'surprised',.4,(-.4,-.2),1,arms='up'); char(c,'toby',390,1360,2.3,1,1.2,pose='face',emo='surprised',talk=.7,shadow=False,look=(.8,-.1))
    a,b={'en':('BOOKS THAT','TALK?!'),'hi':('बोलने वाली','किताबें?!'),'pa':('ਬੋਲਣ ਵਾਲੀਆਂ','ਕਿਤਾਬਾਂ?!')}[CL]; T2(540,170 if CL=='en' else 150,140 if CL=='en' else 160,a,0xFFFFFF,-4); T2(500 if CL=='en' else 480,350 if CL=='en' else 365,205 if CL=='en' else 195,b,0xFFD23F,-4)
elif EP=='ep10':
    import ep10_scenes as X; CAM[:]=[1500,540,1,0,0]; sky(c,'day'); lay(c,'cw',.25,-60); lay(c,'hwet',.45,40); wld(c); c.drawImage(IM('trk_day'),0,0,LIN); c.restore(); glow(c,1300,700,900,0xFFF6C8,.6)
    char(c,'bob',250,1290,1.75,1,1.2,pose='reach',emo='surprised',shadow=False,look=(.8,.2)); char(c,'mayor',560,1300,1.8,1,1.2,pose='reach',emo='surprised',talk=.5,shadow=False,look=(.8,.3)); X.snail(c,1330,1050,3.2,.6,'surprised',.8,look=(.2,0),mv=.4); X.cupg(c,1262,562,1.55)
    a,b={'en':('SLOWEST','WINS!'),'hi':('सबसे धीमा','जीतेगा!'),'pa':('ਸਭ ਤੋਂ ਹੌਲੀ','ਜਿੱਤੇਗਾ!')}[CL]; T2(560,180 if CL=='en' else 160,185 if CL=='en' else 180,a,0xFFFFFF,-4); T2(560,380 if CL=='en' else 390,215 if CL=='en' else 200,b,0xFFD23F,-4)
elif EP=='ep11':
    import ep11_scenes as X; CAM[:]=[1500,540,1,0,0]; sky(c,'day'); lay(c,'cw',.25,-60); wld(c); c.drawImage(IM('tday'),0,0,LIN); c.restore(); glow(c,1300,620,900,0xFFF6C8,.7)
    X.ele(c,1130,1230,1.75,1.1,'surprised',.8,1,(.5,.3),trunk=(170,40),bow=1); char(c,'toby',330,1330,2.2,1,1.2,pose='face',emo='surprised',talk=.7,shadow=False,look=(.8,-.4)); X.button(c,1745,640,120,12); X.hen(c,1720,1075,2.1,1.,'sleepy',-1)
    a,b={'en':('1 BUTTON =','1 ELEPHANT?!'),'hi':('एक बटन के','बदले हाथी?!'),'pa':('ਇੱਕ ਬਟਨ ਬਦਲੇ','ਹਾਥੀ?!')}[CL]; T2(520,150,132 if CL=='en' else 150,a,0xFFFFFF,-4); T2(560,310 if CL=='en' else 340,128 if CL=='en' else 165,b,0xFFD23F,-4)
elif EP=='ep12':
    import ep12_scenes as X; CAM[:]=[1500,540,1,0,0]; c.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,1080,(0x2A3A9A,0x9AB0F0))); X.snowf(c,1.,90); glow(c,1180,600,900,0xDFF4FF,.7)
    X.globe(c,1180,560,470,1.3,lambda q:X.innert(q,1.3),snow=1.2); X.finger(c,1560,250,1.1,CH['toby']['skin'],38); char(c,'toby',1790,1420,2.3,-1,1.2,emo='laugh',talk=.7,shadow=False,look=(.6,-.1),noarms=True); char(c,'mina',330,1390,2.5,1,1.2,pose='face',emo='surprised',talk=.7,shadow=False,look=(.8,-.2))
    a,b={'en':('OUR TOWN','IS IN HERE?!'),'hi':('हमारा शहर','इसके अंदर?!'),'pa':('ਸਾਡਾ ਸ਼ਹਿਰ','ਇਸਦੇ ਅੰਦਰ?!')}[CL]; T2(455 if CL=='en' else 420,165,140 if CL=='en' else 160,a,0xFFFFFF,-4); T2(480,330 if CL=='en' else 355,122 if CL=='en' else 150,b,0xFFD23F,-4)
else:
    sky(c,'day'); lay(c,'cw',.25,-80); c.save(); c.translate(-900,40); c.drawImage(IM('canyon'),0,0,LIN); c.restore(); glow(c,1300,700,760,0xFFF6C8,.55)
    echo(c,1330,1040,3.0,.35,'laugh',.75,arms='up'); char(c,'toby',560,1330,2.4,1,1.2,pose='open',emo='surprised',talk=.7,shadow=False)
    a,b={'en':('THE CHEEKY','ECHO'),'hi':('शरारती','गूँज'),'pa':('ਸ਼ਰਾਰਤੀ','ਗੂੰਜ')}[CL]; T2(520,215 if CL=='en' else 165,140 if CL=='en' else 165,a,0xFFFFFF,-4); T2(520,400 if CL=='en' else 430,215,b,0xFFD23F,-4)
os.makedirs('final',exist_ok=True); s.makeImageSnapshot().save(f'final/{TAG}_thumb.png')
