from compare import *
o=json.loads(Path('symmetry.json').read_text())
assert len(o)==14
assert len(list(Path('.').glob('*.npz')))==62
for k in ('Z','Zquarter','Zdouble','Zhalf','ZTfine','Zband','Zlarge'):
 t,y,r=np.array(o[k]);v=(t>=36)&(t<=48)
 assert min(y[v])>0.
print('shift under reversal',np.max(abs(np.array(o['Z'])-np.array(o['Zminus']))))
x=np.array(json.loads(Path('follow.json').read_text())['quarter']);y=x[(x[:,0]>=36)&(x[:,0]<=48)]
assert min(y[:,1])<0 and min(y[:,2])<0
print('negative quarter-source cases',sum(y[:,1]<0),sum(y[:,2]<0))
print('exact contrast null',max(abs(np.array(o['Zfree'])[1])))
print('max sampled |q|',max(load(p.stem)[1][3]for p in Path('.').glob('*.npz')))
for k in ['Z','ZTfine','main','fine','Tfine']:
 r,I,p,c=load(k);z=np.argmax(p[0])
 print(k,'relative energy error',I[2]/I[0]-1,'probe size',np.ptp((r[:,z]-r[:,(-z)%5])[round(36/c['h']):]))
