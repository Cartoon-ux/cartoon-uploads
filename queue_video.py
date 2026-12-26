"""Put the day's finished films in the upload repo, replacing yesterday's.
usage: queue_video.py <day.json> <repo clone folder>
day.json: list of {"video","thumb"(optional),"title","description","tags":[..],"language":"en|hi|pa","privacy","publishAt"(optional, ISO with offset)}"""
import sys,json,os,shutil,hashlib
L=json.load(open(sys.argv[1])); repo=sys.argv[2]; PART=8*1024*1024; out=[]
assert os.path.isdir(repo+'/.git'),'not a git clone'
for d in L:
    assert d['privacy'] in('private','unlisted','public') and 0<len(d['title'])<=100 and len(d['description'].encode())<=5000 and not set('<>')&set(d['title']+d['description']),d['title']
shutil.rmtree(repo+'/video',ignore_errors=True)
for d in L:
    id_=hashlib.sha256(open(d['video'],'rb').read()).hexdigest()[:16]; os.makedirs(f'{repo}/video/{id_}'); parts=[]
    with open(d['video'],'rb') as f:
        while b:=f.read(PART):
            n=f'video/{id_}/{len(parts):03d}.bin'; open(f'{repo}/{n}','wb').write(b); parts.append(n)
    v=dict(id=id_,size=os.path.getsize(d['video']),partSize=PART,parts=parts,**{k:d[k] for k in('title','description','tags','language','privacy','publishAt') if k in d})
    if d.get('thumb'): assert os.path.getsize(d['thumb'])<2_000_000; v['thumbnail']=f'video/{id_}/thumb.png'; shutil.copy(d['thumb'],repo+'/'+v['thumbnail'])
    out.append(v)
assert len({v['id'] for v in out})==len(out),'same film twice'
json.dump(dict(videos=out),open(repo+'/queue.json','w'),indent=1,ensure_ascii=False); print(len(out),'videos queued')
