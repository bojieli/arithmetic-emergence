from harmonic import *
def estimate(tag,p,dt):
 q=np.load(f'{tag}_{dt}.npz')
 def row(i):return tuple(q[k][i] for k in ('z','norm','phase'))
 ref=row(0)
 combos=[tuple((a-b)/2 for a,b in zip(row(1),row(2))),tuple((a+b)/2-c for a,b,c in zip(row(1),row(2),ref))]
 print(tag,dt)
 for i,c in enumerate(combos):print(['odd','even'][i],'harmonics',np.round(harm(ref,c,p),5))
 for l,h in [(540,8640),(540,4320),(4320,8640),(1000,8100)]:
  I=slice(l,h+1)
  w=slope(t[I],ref[2][I]);b=2*np.pi/p
  def estimate_omega(v):
   z=v[0][I]
   o=spec(t[I],z,z,w,b*.3)[0]
   # polish the scalar maximum with the analytic Newton step
   u=t[I]-np.mean(t[I])
   for _ in range(3):
    K=np.hanning(len(u))*np.exp(-1j*u*o)
    F=K@z;G=K@(-1j*u*z);H=K@(-u*u*z)
    o-=(G*F.conj()).real/((H*F.conj()).real+abs(G)**2)
   return o
  w0,w1,w2=[estimate_omega(row(i)) for i in range(3)]
  print(l,h,'carrier, full, reversed, odd, even',np.round([w0,(w1/w0-1)*1e6,(w2/w0-1)*1e6,(w1-w2)/2/w0*1e6,((w1+w2)/2/w0-1)*1e6],7))
  if h==8640 and l==540:
   print('phase slopes odd,even',*[slope(t[I],c[2][I])/w0*1e6 for c in combos])
for dt in [.125,.0625]:
 for tag,p in periods.items():
  if Path(f'{tag}_{dt}.npz').is_file():estimate(tag,p,dt)
