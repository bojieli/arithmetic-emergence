from run import *
from statistics import fmean
def extract(rows,t0):
 s=[x for x in rows if x[0]>=t0]
 def stats(i):
  q=[x[i]for x in s]
  return min(q),fmean(q),max(q)
 return dict(m25=stats(2),m50=stats(3),m100=stats(4),m10=stats(5),energy50=stats(21),rms=stats(6),frequency=(s[-1][17]-s[0][17])/(s[-1][0]-s[0][0]))
out={};series={}
for p in sorted(Path('.').glob('*.gz')):
 k=p.stem;a,t=read(k);series[k]=t
 assert len(t)==int(a[4]//8)+1 and all(len(x)==22 for x in t)
 E=t[0][7]
 y=dict(params=a,E_grid=E,E_formula=t[0][19],m_init=t[0][1],mass_err=max(abs(x[1]-t[0][1])for x in t),energy_flux_abs=max(abs(x[7]+x[8]-E)for x in t),peak_center=max(t,key=lambda x:x[16])[0],peak_m25=max(t,key=lambda x:x[2])[:4],front=t[80][10])
 for T in [6400,12800]:
  if t[-1][0]>=T:y[str(T)]=extract(t[:T//8+1],T-1600)
 out[k]=y
print('count',len(out),'worst action and energy+flux',max(y['mass_err'] for y in out.values()),max(y['energy_flux_abs'] for y in out.values()))
for name,d in out.items():
 if '6400' not in d: continue
 print(name,'m50 @4800..6400',*[round(x,6)for x in d['6400']['m50']], 'm50 @11200..12800',*[round(x,6)for x in d['12800']['m50']]if '12800'in d else [])
pairs=[('sync','midsync'),('lag','midlag'),('free','midfree'),('sync','time'),('sync','wall'),('sync','largesync'),('lag','largelag'),('pkfocus','pkfocusfine'),('pkfocus','doublepeak'),('pkanti','doubleanti'),('long1','wide1'),('largelag','widelag')]
for a,b in pairs:
 print('delta',a,b,*[max(abs(x[i]-y[i])for x,y in zip(series[a],series[b]))for i in [2,3]])
assert min(x['front']for x in json.load(open('front.json')))> .003
assert min(out[s]['6400']['m50'][0]for s in ['sync','midsync','largesync'])>.30
assert min(out[s]['6400']['m50'][0]for s in ['lag','midlag','largelag'])>.40
assert max(y['mass_err']for y in out.values())<1e-8
assert all(out[t]['peak_center']==560 for t in ['pkfreeinner','pkfreeouter'])
assert out['pkfreelagouter']['peak_center']-out['pkfreelaginner']['peak_center']>500
Path('summary.json').write_text(json.dumps(out,indent=1)+'\n')
