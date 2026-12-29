"""usage: EP=ep7 CL=pa python3 chk_voices.py   Are all lines recorded, with a sensible length and loudness?"""
import os
from story import *; import soundfile as sf, numpy as np
L=[x for v in SC.values() for x in v if isinstance(x,tuple)]; miss=[x for x in L if not os.path.exists(vofile(*x))]; R=[]
for x in L:
    if x in miss: continue
    a,sr=sf.read(vofile(*x)); R.append((len(a)/sr/max(1,len(x[1])),np.sqrt((a**2).mean()),x[0],x[1]))
m=np.median([r[0] for r in R]); print(TAG,'lines',len(L),'missing',len(miss),'odd:',[(round(r[0]/m,2),round(r[1],3),r[3][:40]) for r in R if (not .5<r[0]/m<1.9 and len(r[3])>14) or r[1]<.03])
