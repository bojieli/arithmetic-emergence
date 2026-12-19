from spectral import *
rows=[]
for d in [1,2,4,8,16,32,64,128,256,1024]:
 lam=K*band(-1)[0]/(d*d)
 for f in map(D,['.001','.01','.03']):
  gamma=D('.001')
  vac=omega(d,lam,2,D(0),0,gamma)
  charged=omega(d,lam,2,f,0,gamma)/vac
  vals={p:omega(d,lam,-1,f,int(p>1),gamma,power=p)/vac for p in [1,3,5]}
  rows.append(dict(d=d,phi=float(f),charge=float(charged),edge_only=float(vals[1]),quartic_shift=float(vals[3]-vals[1]),sextic_shift=float(vals[5]-vals[1]),sextic_split=float(vals[5]-charged)))
Path('compare.json').write_text(json.dumps(rows,indent=1))
for x in rows:
 if x['phi']==.01 and x['d']in[1,8,1024]:print(x)
