# Loader. EP = episode name, CL = language (en, hi, pa), VERT=1 for a tall Short.
import os,importlib
EP=os.environ.get('EP','ep1'); CL=os.environ.get('CL','en'); VERT=os.environ.get('VERT')=='1'
_m=importlib.import_module(EP+'_story'); TITLE=_m.TITLE[CL]; ENDT={'en':('THE END','THANKS FOR WATCHING!'),'hi':('समाप्त','देखने के लिए धन्यवाद!'),'pa':('ਸਮਾਪਤ','ਵੇਖਣ ਲਈ ਧੰਨਵਾਦ!')}[CL]
SUB=[0.5,"pop",1.0,('mina',"Did you like the story? Tap the red button!"),0.2,"tap",1.0,('puff',"And tap the bell too!"),0.2,"bell",2.6,"again",3.4]
SUBT={'hi':["कहानी अच्छी लगी? तो लाल बटन दबाओ!","और घंटी भी बजाओ!"],'pa':["ਕਹਾਣੀ ਚੰਗੀ ਲੱਗੀ? ਤਾਂ ਲਾਲ ਬਟਨ ਦਬਾਓ!","ਤੇ ਘੰਟੀ ਵੀ ਵਜਾਓ!"]}
_sc=dict(_m.SC); _sc['sub']=SUB
_i=('en','hi','pa').index(CL); _tr={}
if CL!='en':
    try: _tr=dict(importlib.import_module('tr_'+EP).TR[CL])
    except ModuleNotFoundError: _tr={n:[x[1+_i] for x in it if isinstance(x,tuple)] for n,it in _m.SC.items()}
    _tr['sub']=SUBT[CL]
SC={}
for _s,_it in _sc.items():
    _k=0; SC[_s]=[]
    for _x in _it:
        if isinstance(_x,tuple):
            SC[_s].append((_x[0],_x[1] if CL=='en' else _tr[_s][_k],_x[1])); _k+=1
        else: SC[_s].append(_x)
VO={'en':{'nar':('bm_george',1.0,.93),'mayor':('bm_fable',.93,1.0),'ann':('af_kore',1.0,1.0),'mina':('af_bella',1.17,1.0),'toby':('am_puck',1.30,1.0),'gus':('am_michael',.90,.95),'puff':('af_sky',1.38,.98),'thun':('bf_emma',.80,.93),'owl':('bm_lewis',1.1,.8),'echo':('am_puck',1.48,1.0),'kite':('af_heart',1.27,1.0),'tort':('bf_isabella',.86,.78),'bob':('am_fenrir',.95,1.0),'lee':('am_eric',1.08,1.0),'rosa':('bf_alice',1.0,1.0),'drag':('bm_lewis',.80,.95),'kulfi':('bm_daniel',1.20,1.02),'wave':('bf_emma',.90,.88),'noor':('bf_emma',.93,.92),'pip':('bm_lewis',1.04,1.0),'shad':('bm_daniel',.96,.96),'hush':('bf_isabella',1.02,.86),'hushl':('bf_isabella',1.08,.97),'cook':('bm_daniel',.94,1.05),'pir':('am_fenrir',.86,.97),'knt':('bm_lewis',1.0,.95),'blue':('af_heart',1.32,.93),'zoom':('am_puck',1.42,1.02),'dot':('af_bella',1.5,1.0),'tiny':('af_heart',1.30,.92),'bigm':('af_bella',.86,.84)},
 'hi':{'nar':('hm_omega',1.0,.95),'mayor':('hm_psi',.90,1.0),'ann':('hf_alpha',1.0,1.0),'mina':('hf_alpha',1.17,1.0),'toby':('hm_psi',1.30,1.0),'gus':('hm_omega',.88,.93),'puff':('hf_beta',1.36,.98),'thun':('hf_beta',.80,.93),'owl':('hm_omega',1.1,.8),'echo':('hm_psi',1.48,1.0),'kite':('hf_beta',1.24,1.0),'tort':('hf_beta',.84,.82),'bob':('hm_omega',.96,1.05),'lee':('hm_psi',1.1,1.0),'rosa':('hf_beta',.98,1.0),'drag':('hm_omega',.80,.93),'kulfi':('hm_omega',1.22,1.03),'wave':('hf_beta',.88,.88),'noor':('hf_beta',.90,.90),'pip':('hm_psi',1.0,1.0),'shad':('hm_omega',1.06,.96),'hush':('hf_beta',1.02,.88),'hushl':('hf_beta',1.08,.97),'cook':('hm_omega',.95,1.06),'pir':('hm_psi',.82,.97),'knt':('hm_omega',1.08,.95),'blue':('hf_alpha',1.32,.93),'zoom':('hm_psi',1.45,1.02),'dot':('hf_alpha',1.5,1.0),'tiny':('hf_beta',1.30,.92),'bigm':('hf_alpha',.86,.84)},
 'pa':{'nar':('male',1.0,1.0),'mayor':('male',.90,1.05),'ann':('female',1.0,1.0),'mina':('female',1.14,1.0),'toby':('male',1.32,1.0),'gus':('male',.88,.95),'puff':('female',1.34,1.0),'thun':('female',.80,.95),'owl':('male',1.1,.9),'echo':('male',1.5,1.0),'kite':('female',1.24,1.0),'tort':('female',.84,.86),'bob':('male',.94,1.0),'lee':('male',1.12,1.0),'rosa':('female',.93,1.0),'drag':('male',.80,.95),'kulfi':('male',1.20,1.03),'wave':('female',.86,.88),'noor':('female',.90,.92),'pip':('male',1.04,1.0),'shad':('male',1.0,.95),'hush':('female',1.0,.90),'hushl':('female',1.05,1.0),'cook':('male',.96,1.06),'pir':('male',.82,.97),'knt':('male',1.08,.96),'blue':('female',1.3,.95),'zoom':('male',1.42,1.02),'dot':('female',1.45,1.0),'tiny':('female',1.28,.94),'bigm':('female',.84,.88)}}[CL]
TAG=f'{EP}_{CL}'; OUT=f'out/{TAG}'+('_v' if VERT else ''); os.makedirs(OUT,exist_ok=True); os.makedirs('vo',exist_ok=True)
def vofile(who,txt,src=None):
    import hashlib
    h=hashlib.md5(((who+txt) if CL=='en' else CL+who+txt).encode()).hexdigest()[:10]
    return f'vo/{h}_big.wav' if who=='thun' and src=='Puff!' else f'vo/{h}.wav'
