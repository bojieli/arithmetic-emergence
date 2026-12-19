from launch import *
def errors(values,tol):
 a=list(map(abs,values));return dict(n=len(a),worst=max(a),failed=sum(y>=tol for y in a))
def main():
 d=json.loads(Path('predictions.json').read_text())
 z=d['rows'];sel=[x for x in z if x['n']==256 and x['L']==2560]
 observed=Path('observations.txt').read_text().splitlines()
 assert len(observed)==len(jobs())
 rows=[]
 for args,line in zip(jobs(),observed):
  r,m,law,amp=args[:4];values=list(map(float,line.split()))
  for j,T in enumerate((8,16)):
   x=next(x for x in d['check'] if x['r']==r and x['m']==m and x['T']==T)
   target=x['raw'][law];value=values[2*j]
   rows.append(dict(r=r,m=m,law=law,amp=amp,T=T,target=target,value=value,error=abs(value-target)/max(1.,abs(target))))
 checks=dict(velocity=errors([x['error'] for x in rows],1e-5),group=errors([x['v']/c-x['fraction'] for x in sel],.001))
 summary=dict(asymptotic=errors([x['avg'][i]-x['target'][i] for x in sel for i in (0,1)],.015),
              mass=errors([x['avg'][i]-y['avg'][i] for x in sel for y in sel if x['r']==1 and y['r']==2 and x['fraction']==y['fraction'] for i in (0,1)],.015),
              phase=errors([x['end'][i]/x['avg'][i]-rho/alpha for x in sel for i in (0,1) if abs(x['avg'][i])>.05],.0002),
              fixed=errors([x['avg'][i]-x['continuum'][i] for x in z if x['n']==256 for i in (0,1)],.005))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,finest=sel),indent=2)+'\n')
if __name__=='__main__':main()
