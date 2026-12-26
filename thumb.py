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
else:
    sky(c,'day'); lay(c,'cw',.25,-80); c.save(); c.translate(-900,40); c.drawImage(IM('canyon'),0,0,LIN); c.restore(); glow(c,1300,700,760,0xFFF6C8,.55)
    echo(c,1330,1040,3.0,.35,'laugh',.75,arms='up'); char(c,'toby',560,1330,2.4,1,1.2,pose='open',emo='surprised',talk=.7,shadow=False)
    a,b={'en':('THE CHEEKY','ECHO'),'hi':('शरारती','गूँज'),'pa':('ਸ਼ਰਾਰਤੀ','ਗੂੰਜ')}[CL]; T2(520,215 if CL=='en' else 165,140 if CL=='en' else 165,a,0xFFFFFF,-4); T2(520,400 if CL=='en' else 430,215,b,0xFFD23F,-4)
os.makedirs('final',exist_ok=True); s.makeImageSnapshot().save(f'final/{TAG}_thumb.png')
