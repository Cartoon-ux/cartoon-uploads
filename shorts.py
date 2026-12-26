"""Makes the tall Short for EP/CL (run with VERT=1): one funny moment, big captions, then the subscribe animation."""
import sys,subprocess
from render import *
import soundfile as sf
CLIP={'ep1':('s04','L8-.35','L16-.25'),'ep2':('s03','L3-.5','L12-.3')}
CLIP.update(getattr(__import__(EP+'_story'),'CLIP',None) or {})
n,a,b=CLIP[EP]; 
S0={k:Scene(k) for k in SC}; off={};o=0
for k in SC: off[k]=o; o+=S0[k].dur
segs=[(n,S0[n].T(a),S0[n].T(b)),('sub',0,S0['sub'].dur)]
def ts(x): return f'{int(x//3600)}:{int(x//60)%60:02d}:{x%60:05.2f}'
FN_={'hi':'KidsCap hi','pa':'KidsCap pa','en':'Comic Relief'}[CL]; ev=[]; t0=0
for k,x,y in segs:
    for l0,l1,w,txt,*_ in S0[k].lines:
        if l1>x and l0<y:
            ws=txt.split(); lines=[]; cur=''
            for q in ws:
                if len(cur)+len(q)>24: lines.append(cur); cur=q
                else: cur=(cur+' '+q).strip()
            lines.append(cur); pg=['\\N'.join(lines[i:i+2]) for i in range(0,len(lines),2)]; tot=sum(map(len,pg)); u=max(l0,x)
            for g in pg: d=(l1-max(l0,x))*len(g)/tot; ev.append(f"Dialogue: 0,{ts(t0+u-x)},{ts(t0+min(u+d,y)-x)},{'T' if k=='sub' else 'C'},,0,0,0,,{g.replace('।','')}"); u+=d
    t0+=y-x
open(f'{OUT}/cap.ass','w').write(f"[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,{FN_},{78 if CL=='en' else 92},&H00FFFFFF,&H006F2A3A,&H00401C15,1,1,9,3,8,60,60,1450\nStyle: T,{FN_},{84 if CL=='en' else 98},&H00FFFFFF,&H006F2A3A,&H00401C15,1,1,10,3,8,60,60,230\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"+'\n'.join(ev))
x,sr=sf.read(f'aud/{TAG}.wav'); A=[]
for k,p,q in segs:
    w=x[int((off[k]+p)*sr):int((off[k]+q)*sr)].copy(); f=int(.12*sr); w[:f]*=np.linspace(0,1,f)[:,None]; w[-f:]*=np.linspace(1,0,f)[:,None]; A.append(w)
sf.write(f'{OUT}/a.wav',np.concatenate(A),sr)
R=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{OUT}/a.wav','-vf',f'ass={OUT}/cap.ass:fontsdir=fonts,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-preset','veryfast','-crf','21','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'{OUT}/tmp.mp4'],stdin=subprocess.PIPE)
sf_=skia.Surface(W,H); buf=np.zeros((H,W,4),np.uint8); info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType)
for k,p,q in segs:
    for i in range(round((q-p)*FPS)):
        c=sf_.getCanvas(); c.resetMatrix(); FN[k](c,S0[k],p+i/FPS); sf_.readPixels(info,buf,W*4,0,0); R.stdin.write(buf.tobytes())
R.stdin.close(); assert R.wait()==0; os.makedirs('final',exist_ok=True); os.rename(f'{OUT}/tmp.mp4',f'final/{TAG}_short.mp4'); print('short',TAG,round(t0,1),'s')
