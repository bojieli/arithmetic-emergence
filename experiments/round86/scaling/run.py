from pathlib import Path
import tempfile,json,subprocess,math
def solve(C):
 # Compile an independent discrete implementation with the R85/continuous continuous integrator.
 cont=Path('../../round85/continuous/scan.cpp').read_text().split('int main(')[0]
 disc=Path('measure.cpp').read_text()
 if C!=15:
  cont=cont.replace('16.1L-s','(C+1.1L)-s')
 with tempfile.TemporaryDirectory() as tmp:
  src=Path(tmp)/'scan.cpp';exe=Path(tmp)/'exe'
  src.write_text(f'constexpr long double C={C}.L;\n'+cont+disc)
  subprocess.run(['c++','-O3','-std=c++17',src,'-o',exe],check=True)
  lines=subprocess.check_output([exe],text=True).splitlines()
 def parse(header,txt):
  return dict(zip(header.split(),map(float,txt.split()[1:]),strict=True))
 p=parse('K L first_N peak_shift gap original_rate B0 BC D0 DC P',lines[0])
 p['speed2']=p['D0']/p['P']**2
 p['rate']=p['original_rate']*p['speed2']**2
 p['width_slope']=p['rate']/math.sqrt(p['K'])
 ref={r['m']:r for r in json.loads(Path('../../round85/refine/results.json').read_text())['params']} if C==15 else {}
 rows=[]
 for line in lines[1:]:
  r=parse('m trace_lift lambda_res N_low s_shift edge_gap rate peak P phase residual det_error',line)
  assert r['residual']<1e-10 and r['det_error']<1e-10
  m=int(r['m'])
  keys=[('trace_lift','K',1),('lambda_res','L',1),('s_shift','peak_shift',1),('edge_gap','gap',1),
        ('rate','original_rate',-.5),('rate','rate',-.5)]
  if C==15:
   keys.append(('N_low','first_N',-.5))
   if m in ref:
    r['r85_relative']={k:r[x]/ref[m][k]-1 for k,x in [('A','peak'),('lambda0','lambda_res'),('rate','rate'),('target','phase')]}
  else:del r['N_low']
  r['error']={k:r[j]*m**e/p[k]-1 for j,k,e in keys}
  rows.append(r)
 if C!=15:del p['first_N']
 print(C,p['speed2'],p['rate'],rows[-1]['error'])
 return dict(C=C,coeff=p,rows=rows)
if __name__=='__main__':
 rows=[solve(c) for c in [15,4,6,10,20,24]]
 Path('results.json').write_text(json.dumps(rows,indent=1,allow_nan=False)+'\n')
