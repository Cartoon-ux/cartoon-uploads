import sys
from render import *
for a in sys.argv[1:]:
    n,k=a.split(':') if ':' in a else (a,'9'); S=Scene(n)
    ks=[(q if q[0].isalpha() else float(q)) for q in k[1:].split(',')] if k[0]=='@' else [round(S.dur*(i+.5)/int(k),2) for i in range(int(k))]
    shot(n,ks,3,f'/tmp/st_{EP}_{n}.png'); print(n,round(S.dur,1))
