from verifyseries import *
def refine(N=192):
 G=json.loads(Path('series.json').read_text());out={}
 k=np.arange(N+1)*2/N;t=np.arange(65)/2
 A=cosine(sysmat(responses('01234',k,t,False),k,False,False))
 for key,item in G.items():
  if item['lower']>15.e-6:continue
  rev,tag,sw=key.split('/')
  B=cosine(sysmat(responses(tag,k,t,False),k,int(sw),False))
  X,Y=(A,B) if rev!='1' else (B,A)
  un=rev!='2'
  if un:X,Y=scaled(X,.5),scaled(Y,.5)
  w,s=box(X,Y,un)
  L=approx(w@X)
  if un:L=min(L,approx(w@scaled(X,0)))
  L+=approx(-w@Y)
  out[key]=dict(w=sparse(w),grid=L,lp=s)
  print(key,L,flush=True)
 return out
if __name__=='__main__':
 W=refine()
 V=checkseries(W,512)
 Path('refine.json').write_text(json.dumps(dict(weights=W,series=V)))
