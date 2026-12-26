import numpy as np,soundfile as sf,os,re
from scipy.signal import resample_poly
from fractions import Fraction
from story import *
L=[x for it in SC.values() for x in it if isinstance(x,tuple)]
need=[x for x in L if not os.path.exists(vofile(*x))]
if need and CL!='pa':
    from kokoro_onnx import Kokoro
    K=Kokoro('kokoro.onnx','voices.bin')
    def say(t,v,sp): a,sr=K.create(t,voice=v,speed=sp,lang='hi' if CL=='hi' else 'en-gb' if v[0]=='b' else 'en-us'); return a,sr
elif need:
    import warnings,json; warnings.filterwarnings('ignore')
    P='/home/claude/pa/pa/'; c=json.load(open(P+'fastpitch/config.json')); c['speakers_file']=c['model_args']['speakers_file']=P+'fastpitch/speakers.pth'; json.dump(c,open('/tmp/fp.json','w'))
    from TTS.utils.synthesizer import Synthesizer
    Y=Synthesizer(tts_checkpoint=P+'fastpitch/best_model.pth',tts_config_path='/tmp/fp.json',tts_speakers_file=P+'fastpitch/speakers.pth',vocoder_checkpoint=P+'hifigan/best_model.pth',vocoder_config=P+'hifigan/config.json',use_cuda=False)
    def say(t,v,sp):
        out=[]                                   # one short sentence at a time keeps the voice steady
        for q in [q for q in re.findall(r'[^.!?]+[.!?]*',t) if q.strip(' .!?')]:
            Y.tts_model.length_scale=1/sp; a=np.array(Y.tts(q.strip(),speaker_name=v,split_sentences=False),np.float32)
            n=np.where(abs(a)>.012)[0]; out+=[a[max(0,n[0]-400):n[-1]+1500],np.zeros(int(22050*(.30 if q.rstrip().endswith('...') else .22)),np.float32)]
        return np.concatenate(out[:-1]),22050
for who,txt,src in need:
    v,p,sp=VO[who]; a,sr=say(txt,v,sp/p); a=np.asarray(a,np.float64)
    fr=Fraction(24000/sr/p).limit_denominator(400); a=resample_poly(a,fr.numerator,fr.denominator)
    n=np.where(abs(a)>.012)[0]; a=a[max(0,n[0]-600):n[-1]+1800]; a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.13
    if src=='Puff!' and who=='thun': a=resample_poly(a,3,2)
    sf.write(vofile(who,txt,src),np.clip(a,-.95,.95),24000)
sp=sum(sf.info(vofile(*x)).duration for x in L); pa=sum(x for it in SC.values() for x in it if isinstance(x,float))
ws=max(.9,min(1.6,(620-sp)/pa)); open(f'ws_{TAG}.txt','w').write(str(ws)); print(TAG,'speech',round(sp),'pauses x',round(ws,2),'total',round((sp+pa*ws)/60,2),'min')
