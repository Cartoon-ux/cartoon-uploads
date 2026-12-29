"""usage: python3 chk_film.py ep7_en ...   length, picture against sound, loudness, and a sheet of 24 frames in /tmp/f_<tag>.png"""
import sys,subprocess as S,re
for T in sys.argv[1:]:
    f=f'final/{T}.mp4'; g=lambda s,k:S.run(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream='+k,'-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
    v,a=float(g('v','duration')),float(g('a','duration')); w=g('v','width,height'); L=S.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=framelog=quiet,silencedetect=n=-55dB:d=4','-vn','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-[\d.]+) LUFS',L); sil=re.findall(r'silence_start: ([\d.]+)',L); sh='short' in T; n=12 if sh else 24
    S.run(['ffmpeg','-y','-loglevel','error','-i',f,'-vf',f'fps={n}/{v},scale={180 if sh else 480}:-1,tile={12 if sh else 6}x{1 if sh else 4}','-frames:v','1',f'/tmp/f_{T}.png'])
    ok=abs(v-a)<.15 and ((v<60 and w=='1080,1920') if sh else (v>=600 and w=='1920,1080')); print(T,'OK' if ok else 'BAD',round(v/60,2),'min diff',round(v-a,3),w,'LUFS',I[-1:],'silences',sil)
