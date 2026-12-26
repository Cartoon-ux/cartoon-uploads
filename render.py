import sys,subprocess,os,time
import importlib
from scenes import *
if EP!="ep1": globals().update({k:v for k,v in vars(importlib.import_module(EP+"_scenes")).items() if k[:2]!="__"})
def shot(name,ts,cols=3,out=None):
    S=Scene(name); sf=skia.Surface(W,H); rows=(len(ts)+cols-1)//cols; w2,h2=(270,480) if VERT else (640,360)
    G=skia.Surface(cols*w2,rows*h2); g=G.getCanvas()
    for i,x in enumerate(ts):
        t=S.T(x); c=sf.getCanvas(); c.resetMatrix(); FN[name](c,S,min(t,S.dur-.01)); im=sf.makeImageSnapshot()
        g.drawImageRect(im,skia.Rect.MakeXYWH(i%cols*w2,i//cols*h2,w2,h2),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); text(g,str(x),i%cols*w2+8,i//cols*h2+24,20,0xFFFFFF,5,0,center=False)
    G.makeImageSnapshot().save(out or f'st_{name}.png')
def film(name):
    S=Scene(name); sf=skia.Surface(W,H); n=round(S.dur*FPS); tmp=f'{OUT}/tmp_{name}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','24','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',tmp],stdin=subprocess.PIPE)
    t0=time.time(); buf=np.zeros((H,W,4),np.uint8); info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType)
    for i in range(n):
        c=sf.getCanvas(); c.resetMatrix(); FN[name](c,S,i/FPS); sf.readPixels(info,buf,W*4,0,0); p.stdin.write(buf.tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(tmp,f'{OUT}/{name}.mp4'); print(name,n,round((time.time()-t0)/n*1000,1),'ms/f',flush=True)
if __name__=='__main__':
    if sys.argv[1]=='film': [film(x) for x in sys.argv[2:]]
