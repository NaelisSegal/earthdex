"""Control: same thermal ratios on known lava (Haruj, Libya) and on sand near it."""
import requests,io,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
S='https://planetarycomputer.microsoft.com/api/'
C=np.array([6.882,6.780,6.590,5.693,5.225])*1e-3;K1=[3040.136402,2482.375199,1935.060183,866.468575,641.326517];K2=[1735.337945,1666.398761,1585.420044,1350.069147,1271.221673]
P={'lava Haruj centre':(27.25,17.5),'lava Haruj south':(26.9,17.6),'sand Rebiana':(24.5,21.2),'sand Murzuq':(25.3,13.0),'sand Mali 30 km N':(21.11,-4.80),'Mali ring centre':(20.8388,-4.7995)}
def run(kv):
    k,(la,lo)=kv; d=.004 if 'centre' in k and 'Mali' in k else .03; out=[]
    F=requests.post(S+'stac/v1/search',json=dict(collections=['aster-l1t'],intersects=dict(type='Point',coordinates=[lo,la]),limit=30),timeout=50).json()['features']
    F=[f for f in F if 'TIR' in f['assets'] and (f['properties'].get('eo:cloud_cover') or 0)<=5][:3]
    for f in F:
        q=requests.get(S+f'data/v1/item/bbox/{lo-d},{la-d},{lo+d},{la+d}/40x40.npy',params=[('collection','aster-l1t'),('item',f['id']),('assets','TIR'),('asset_bidx','TIR|1,2,3,4,5')],timeout=50)
        if not q.ok: continue
        a=np.load(io.BytesIO(q.content)).astype(float)[:5]
        if (a>1).mean()<.95: continue
        L=(a-1)*C[:,None,None];t=K2[3]/np.log(K1[3]/L[3]+1);e=np.array([L[i]/(K1[i]/(np.exp(K2[i]/t)-1)) for i in range(5)])
        out.append((f['id'][13:21],'%.0fK'%np.median(t),[round(float(np.median(e[i])),3) for i in(0,1,2,4)]))
    return k,out
for k,o in T(3).map(run,P.items()):
    print(k); [print('   ',*x) for x in o]
