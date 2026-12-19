"""Independent collocation of the quarter orbit with represented amplitude s=0.2 ln A."""
from pathlib import Path
import math,json,subprocess,tempfile

def main():
 with tempfile.TemporaryDirectory() as tmp:
  exe=Path(tmp)/'scan'
  subprocess.run(['c++','-O3','-std=c++17','scan.cpp','-o',exe],check=True)
  lines=subprocess.check_output([exe],text=True).splitlines()
 labels=dict(
  threshold='N lambda peak crossing_ppm',
  carrier='ppm peak p period dp_ds diff_dp_ds kinetic shooting residue halftrace_C a_C',
  mode='ppm N halftrace growth frequency bound determinant_error')
 out={n:{k:[] for k in labels} for n in [128,256,512,1024]}
 for line in lines:
  key,n,*vals=line.split()
  row={k:(int(v) if k in ['N','ppm'] else float(v)) for k,v in zip(labels[key].split(),vals,strict=True)}
  assert all(map(math.isfinite,row.values()))
  out[int(n)][key].append(row)
 diffs=[]
 for a,b in [(128,256),(256,512),(512,1024)]:
  def err(k,f):
   return max(abs(x[f]-y[f]) for x,y in zip(out[a][k],out[b][k],strict=True))
  diffs.append(dict(n=b,p=err('carrier','p'),dp=err('carrier','dp_ds'),trace=2*err('mode','halftrace'),
   threshold_ppm=err('threshold','crossing_ppm'),growth=err('mode','growth'),frequency=err('mode','frequency')))
 print('Convergence',diffs)
 assert max(diffs[-1]['p'],diffs[-1]['trace'])<1e-9 and diffs[-1]['dp']<1e-6
 for n,m in out.items():
  assert [len(m[k]) for k in labels]==[4,7,28]
  assert abs(m['threshold'][0]['peak']-109.29854844)<1e-6
  for row in m['carrier']:
   assert abs(row['dp_ds']-row['diff_dp_ds'])<1e-6
   assert abs(row['halftrace_C']+1)<1e-9 and abs(row['a_C'])<1e-9
   assert abs(row['shooting'])<1e-10 and 0.998<row['dp_ds']<1.001
  for row in m['mode']:
   assert abs(row['determinant_error'])<1e-10
   unstable=row['ppm']==1000 or (not row['N'] and row['ppm']>0)
   critical=row['N']==row['ppm']==0
   if not critical:
    assert (row['halftrace']>1)==unstable and (row['growth']>0)==unstable
    assert unstable or (-1<row['halftrace']<1 and 1<=row['bound']<1.3)
   else:assert abs(row['halftrace']-1)<1e-10
 print('Thresholds',out[1024]['threshold'])
 print('Largest computed first-sine displacement bound',max(r['bound'] for r in out[1024]['mode'] if r['N']))
 print('Largest derivative discrepancy',max(abs(r['dp_ds']-r['diff_dp_ds']) for r in out[1024]['carrier']))
 Path('results.json').write_text(json.dumps(dict(mesh=out,convergence=diffs),indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
