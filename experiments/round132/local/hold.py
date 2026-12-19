from score import *
def tasks():
 return [(a,b,0,g,.05,64) for a in range(-1,5) for b in range(-1,5) for g in ([.001,0] if min(a,b)>=0 else [.001])]
def fresh():
 s=Path('field.cpp').read_text().replace('double env=L==1?1.:1+.25*cos(dx*j);','double env=1;').replace('cos(delta*mod(w+shift))','cos(delta*mod(w+shift)+dx*j)')
 s=s.replace('t<=4*n','t<=2*n+8').replace('t==0||t==n||t==2*n||t==4*n','abs(t-2*n)==8||t==2*n')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/test'
  Path(t+'/tmp.cpp').write_text(s)
  subprocess.run(['c++','-O3','-std=c++17',t+'/tmp.cpp','-o',exe],check=True)
  inputs=f'60 1 {len(tasks())}\n'+''.join(' '.join(map(str,j))+'\n' for j in tasks())
  v=array('d',subprocess.check_output([exe],input=inputs.encode()))
  assert len(v)==len(tasks())*12*60
  if sys.byteorder!='little':v.byteswap()
  Path('hold.bin').write_bytes(v.tobytes())
def assess():
 v=array('d',Path('hold.bin').read_bytes())
 if sys.byteorder!='little':v.byteswap()
 h=.05;limit=1e-10;err=3e-14*(4/h**2+1/h)/c2
 out=[]
 for j,(a,b,k,g,mu,n) in enumerate(tasks()):
  target=None if min(a,b)<0 or not g else a*b%5
  for i in range(60):
   w=[v[(j*3+t)*240+4*i:(j*3+t)*240+4*i+4] for t in range(3)]
   e=[sum(d[:3]) for d in w]
   z=(-(e[2]-2*e[1]+e[0])/h**2-1j*(w[2][3]-w[0][3])/(2*h))/c2
   u=z*cmath.exp(1j*math.tau*i/60)
   phase=None
   if target==None:robust=abs(z)+err<=limit
   else:
    if abs(z)>err:phase=abs(cmath.phase(u*u*cmath.exp(-2j*math.tau*target/5)))+2*math.asin(err/abs(z))
    robust=abs(z)>limit+err and phase<math.pi/5
   out.append(dict(a=a,b=b,g=g,i=i,target=target,unknown=decode(z,limit),known=decode(u,limit),amp=abs(z),robust=robust,phase=phase))
 print('bound',err)
 for live in [True,False]:
  w=[r for r in out if (r['target']!=None)==live]
  print(live,len(w),*[sum(r[k]==r['target'] for r in w) for k in ['known','unknown']],sum(r['robust'] for r in w),min(r['amp'] for r in w),max(r['amp'] for r in w),max(r['phase'] or 0 for r in w))
 return out
if __name__=='__main__':
 if '--fresh' in sys.argv:fresh()
 Path('hold.json').write_text(json.dumps(assess(),allow_nan=False,separators=(',',':'))+'\n')
