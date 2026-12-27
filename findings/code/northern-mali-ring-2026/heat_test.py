"""ASTER thermal test. B10-12 dip = quartz; low B13/B14 with no dip = dark (mafic) rock."""
import requests,io,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as T
S='https://planetarycomputer.microsoft.com/api/'; la,lo=20.8388,-4.7995; bb=[lo-.06,la-.056,lo+.06,la+.056]; n=140
r=requests.post(S+'stac/v1/search',json=dict(collections=['aster-l1t'],intersects=dict(type='Point',coordinates=[lo,la]),limit=60),timeout=50); F=r.json()['features']
print(len(F),'scenes'); 
for f in F[:3]: print(f['id'],f['properties'].get('eo:cloud_cover'),list(f['assets']))
F=[f for f in F if 'TIR' in f['assets'] and (f['properties'].get('eo:cloud_cover') or 0)<=10][:14]
def g(f):
    try:
        q=requests.get(S+f'data/v1/item/bbox/{",".join(map(str,bb))}/{n}x{n}.npy',params=[('collection','aster-l1t'),('item',f['id']),('assets','TIR'),('asset_bidx','TIR|1,2,3,4,5')],timeout=50)
        if not q.ok: return f['id'],q.status_code,q.text[:150]
        return f['id'],200,np.load(io.BytesIO(q.content)).astype(float)
    except Exception as e: return f['id'],0,repr(e)[:150]
C=np.array([6.882,6.780,6.590,5.693,5.225])*1e-3; K1=[3040.136402,2482.375199,1935.060183,866.468575,641.326517]; K2=[1735.337945,1666.398761,1585.420044,1350.069147,1271.221673]
y,x=np.mgrid[:n,:n]; R=np.hypot((x-n/2+.5)*.12*103.97/n,(y-n/2+.5)*.112*110.7/n); Z=dict(centre=R<.25,moat=(R>.5)&(R<1),rim=(R>1.35)&(R<1.7),outside=(R>2.5)&(R<5))
acc=[]
for i,s,a in T(4).map(g,F):
    if s!=200: print(i,s,a); continue
    dn=a[:5]; ok=(dn>1).all(0)
    if ok.mean()<.95: print(i,'partial',round(ok.mean(),2)); continue
    L=(dn-1)*C[:,None,None]; t=K2[3]/np.log(K1[3]/L[3]+1)   # brightness temperature band 13
    B=np.array([K1[k]/(np.exp(K2[k]/t)-1) for k in range(5)]); e=L/B  # relative emissivity to band 13
    q=e[1]/((e[0]+e[2])/2); acc.append([t,e[0],e[1],e[2],e[4]])
    print(i,'day' if t.mean()>300 else 'night',{k:(round(float(np.median(t[m])),1),*[round(float(np.median(e[b][m])),3) for b in(0,1,2,4)]) for k,m in Z.items()})
if acc:
    m=np.median(acc,0); np.save('tir_med.npy',m); print('median of',len(acc),'| T13,e10,e11,e12,e14 relative to e13')
    for k,z in Z.items(): print(k,[round(float(np.median(v[z])),4) for v in m],'spread',[round(float(np.std(v[z])),4) for v in m[1:]])
