from render import *
s=skia.Surface(1600,1600); c=s.getCanvas()
c.drawRect(skia.Rect.MakeWH(1600,1600),grad(0,1600,(0x35B4F0,0x9BE0FA,0xFFF0B8)))
c.save(); c.translate(800,900)
for i in range(12):
    c.save(); c.rotate(i*30+8); c.drawPath(poly([(0,0),(-150,-1500),(150,-1500)]),F(0xFFFFFF,.16)); c.restore()
c.restore()
char(c,'mina',650,2215,5.1,1,1.2,pose='tum',emo='happy',talk=.75,look=(.45,-.15),shadow=False,noarms=False)
puff(c,1010,480,2.75,.55,'laugh',.75,face=-1,look=(.3,.2),arms='up')
im=s.makeImageSnapshot(); o=skia.Surface(800,800); q=o.getCanvas(); M=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
q.drawImageRect(im,skia.Rect.MakeWH(800,800),M); o.makeImageSnapshot().save('/home/claude/film/final/Kids Cartoons channel picture.png')
p=skia.Surface(1300,820); d=p.getCanvas(); d.clear(0xff181818); x=10
for z in(800,176,98,48):
    d.save(); k=skia.Path(); k.addCircle(x+z/2,410,z/2); d.clipPath(k,True); d.drawImageRect(im,skia.Rect.MakeXYWH(x,410-z/2,z,z),M); d.restore(); x+=z+30
p.makeImageSnapshot().save('av.png')
