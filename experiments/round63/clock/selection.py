from score import *
def assess(p):
 _,_,x=raw(p)
 z=[signal(x[8,j],6) for j in range(8)]
 amps=[]
 for i in range(480,601):
  y=[v[i]*cmath.exp(-1j*j*math.tau/8) for j,v in enumerate(z)]
  dft=[sum(v*cmath.exp(-1j*j*k*math.tau/8) for j,v in enumerate(y))/8 for k in range(8)]
  e=[abs(c)**2 for c in dft]
  assert abs(sum(e)-statistics.fmean(abs(v)**2 for v in y))<1e-17
  amps.append(e)
  if i==480:
   virtual=[None]*40
   for j in range(8):
    for r in range(5):virtual[(j*5+16*r)%40]=y[j]
   c40=[sum(v*cmath.exp(-1j*j*k*math.tau/40) for j,v in enumerate(virtual))/40 for k in range(40)]
   assert max(abs(c-(dft[k%8] if k%5==0 else 0.)) for k,c in enumerate(c40))<1e-15
 power=[sum(a) for a in zip(*amps)]
 leakage=sum(power[1:])/sum(power)
 return dict(s=p['s'],d=p['d'],age=p['age'],power=power,leakage=leakage,rms_ratio=math.sqrt(leakage),
             bins35=(power[3]+power[5])/sum(power[1:]),maximum=math.sqrt(max(sum(a[1:])/sum(a) for a in amps)))
def main():
 verify('selection')
 rows=[assess(p) for p in json.loads(Path('predictions.json').read_text()) if Path("late%d_%d_%d.txt"%(p['s'],p['d'],p['age'])).exists()]
 name='selection.json' if len(rows)==18 else 'partial_selection.json'
 Path(name).write_text(json.dumps(rows,indent=2)+'\n')
 for k in ['rms_ratio','maximum','bins35']:
  v=[x[k] for x in rows]
  print(k,min(v),max(v),statistics.median(v))
if __name__=='__main__':main()
