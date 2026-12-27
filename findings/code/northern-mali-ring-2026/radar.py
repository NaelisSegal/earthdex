import requests,io,numpy as np
from PIL import Image
S='https://planetarycomputer.microsoft.com/api/'
bb=[-4.8595,20.7828,-4.7395,20.8948]
def find(c,n=6): 
    r=requests.post(S+'stac/v1/search',json=dict(collections=[c],bbox=[-4.80,20.838,-4.799,20.839],limit=n),timeout=50); r.raise_for_status(); return r.json()['features']
def crop(c,i,a,rs):
    r=requests.get(S+f'data/v1/item/bbox/{",".join(map(str,bb))}/900x900.png',params=[('collection',c),('item',i),('assets',a),('rescale',rs)],timeout=70); print(c,i,a,r.status_code,len(r.content)); return np.array(Image.open(io.BytesIO(r.content)).convert('L')).astype(float) if r.ok else None
P=[]
for c,a,rs in(('alos-palsar-mosaic','HH','500,6000'),('alos-palsar-mosaic','HV','200,2500'),('sentinel-1-rtc','vv','0,0.12')):
    try:
        f=find(c); print(c,[x['id'] for x in f][:4]); xs=[crop(c,x['id'],a,rs) for x in f[:4]]; xs=[x for x in xs if x is not None]
        if xs:
            m=np.mean(xs,0); l,h=np.percentile(m,[1,99]); P.append(np.clip((m-l)/(h-l+1e-6),0,1)*255)
            y,x=np.mgrid[:900,:900]; R=np.hypot(x-450,y-450)*12.45/900
            print(a,{n:round(float(np.mean(m[k])),1) for n,k in dict(centre=R<.35,moat=(R>.5)&(R<1),rim=(R>1.3)&(R<1.7),outside=(R>2.5)&(R<5)).items()})
    except Exception as e: print(c,repr(e)[:200])
if P: Image.fromarray(np.hstack(P).astype('uint8')).save('sar.png')
