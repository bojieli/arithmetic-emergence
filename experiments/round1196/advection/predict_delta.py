from project import *
a=Path('../../round1189/anisotropy')
s=Path('../../round1186/shape')
_,F=init(1)
def modeled(r,model):
 ref=base[r]
 if isinstance(model,int):
  old=np.load(a/f'{ref}-1-{2 if ref==1185 else model}.npz')['q']
  new=np.load(f'{r}-1-{model}.npz')['q']
 else:
  label='rest' if ref==1185 else 'rate'+model
  old=np.load(s/f'1-{label}.npy');new=np.load(f'{r}-{model}.npy')
 def age(q):return F(PchipInterpolator(t,phase(q))(tau))
 return age(new),age(old)
def obs(r):return F(phase(field(f'{r}/light','axial',1)))
def stats(y):
 u=scan(y,tau,1000)
 sq=0.
 for i in range(2000,8001-1119):
  j=i+1119;w=1e6*((y[j:]-y[i])/(tau[j:]-tau[i])-1);sq+=w@w
 return dict(peak=u['worst'],i=u['i'],j=u['j'],whole=1e6*((y[-1]-y[2000])/(tau[-1]-tau[2000])-1),rms=np.sqrt(sq/u['n']))
def test(actual):
 rows=[]
 for r in base:
  before=obs(base[r])
  if actual:
   after=obs(r)
   for code,y in [('actual',after),('actual change',tau+after-before)]:
    rows.append(dict(r=r,model='data',code=code,**stats(y)))
  for model in [2,4,'vol','curv']:
   y,x=modeled(r,model)
   delta=y-x
   for code,z in [('paired',before+delta),('raw',y),('change',tau+delta)]:
    if actual:z=tau+after-z if code!='change' else tau+after-before-delta
    rows.append(dict(r=r,model=model,code=code,**stats(z)))
 write('errors' if actual else 'freeze',rows)
if __name__=='__main__':test('--actual' in sys.argv)
