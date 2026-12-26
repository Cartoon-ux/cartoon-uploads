import sherpa_onnx,glob,sys,soundfile as sf
from scipy.signal import resample_poly
from eng import *
d=[g for g in glob.glob('/tmp/asr/*') if g.endswith('whisper-small')][0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/small-encoder.int8.onnx',decoder=d+'/small-decoder.int8.onnx',tokens=d+'/small-tokens.txt',language=CL,num_threads=1)
x,sr=sf.read(f'aud/{TAG}.wav'); x=x.mean(1).astype('float32'); o=0; k=0
for s in SC:
    S=Scene(s)
    for a,b,w,t,*_ in S.lines:
        k+=1
        if k%int(sys.argv[1])==0 and b-a>1.5:
            y=resample_poly(x[int((o+a-.15)*sr):int((o+b+.25)*sr)],160,441); z=R.create_stream(); z.accept_waveform(16000,y); R.decode_stream(z); print(w,'|',t,'=>',z.result.text)
    o+=S.dur
