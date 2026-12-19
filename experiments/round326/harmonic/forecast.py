from cross import *
def mix(tag,j,l):
 a,u=groups(tag,j);b,v=groups(ref,l)
 return np.cos(np.outer(times,np.sqrt((a[:,None]+b).ravel())))@(u[:,None]*v).ravel()
out={}
for tag in tags:
 if tag==ref:continue
 out[tag]=[[float(np.max(abs(mix(tag,j,0)-mix(tag,0,l)))) for l in [1,2]] for j in [1,2]]
nearest=min((z,t,j,l) for t,M in out.items() for j,row in enumerate(M,1) for l,z in enumerate(row,1))
print('closest',nearest)
t=np.arange(257)/8
ids=np.arange(32,257,32)
E=np.eye(257)[ids]
weights=np.resize([28/45,64/45,24/45,64/45],257)
filters=[(E+(matrix(t,ids,kernel(ref,j))-E)*weights).tolist() for j in (0,1,2)]
Path('forecast.json').write_text(json.dumps(dict(errors=out,nearest=nearest,threshold=nearest[0]/2,filters=filters)))
