from compare import *
o=json.loads(Path('symmetry.json').read_text())
for k in ('ZTfine','Z','Zminus','Zquarter'):
 x=np.array(o[k]);v=(x[0]>=36)&(x[0]<=48)
 print(k,x[:,v].T)
for k in ('exact','exactoff'):
 a=load(k)[0];b=load('main' if k=='exact' else 'off')[0]
 print(k,np.max(abs(a-b)))
for k in ('Tfine','T','fine','ultra','main'):
 x=np.array(json.loads(Path('follow.json').read_text())[k]);v=(x[:,0]>=36)&(x[:,0]<=48)
 print(k, x[v,3]/x[v,5])
