from launch import *
def score(w,tol):
 v=list(map(abs,w));return dict(n=len(v),maximum=max(v),fails=sum(y>=tol for y in v))
def main():
 x=json.loads(Path('predictions.json').read_text())
 d=x['rows'];v=[r for r in d if r['n']==128 and r['L']==10240]
 lines=Path('observations.txt').read_text().splitlines();assert len(lines)==len(jobs())
 rows=[]
 for args,line in zip(jobs(),lines):
  r,m,law,amp=args[:4];values=list(map(float,line.split()))
  for j,T in enumerate((8,16)):
   z=next(y for y in x['control'] if y['r']==r and y['m']==m and y['law']==law and y['T']==T)
   pred=complex(*z['value']);obs=complex(*values[2*j:2*j+2])
   rows.append(dict(r=r,m=m,law=law,amp=amp,T=T,forecast=z['value'],observed=values[2*j:2*j+2],error=abs(obs-pred)/max(1.,abs(pred))))
 checks=dict(direct=score((x['error'] for x in rows),1e-5),halving=score([a-b for n,l,a,b in x['calibration']],1e-5),slope=score([a-(beta/alpha if not l else 0.) for n,l,a,b in x['calibration'] if n==128],.001))
 summary={}
 for k in ('raw','smoothed'):
  summary[k]=score((a-b for z in v for a,b in zip(z[k],z['forecast'])),.01)
  summary[k]['wrong_sign']=sum((y<0)!=(not z['law'] and z['s']>.7 and j==0) for z in v for j,y in enumerate(z[k]))
  summary[k]['negative_reference']=sum(z[k][1]<0 for z in v)
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,finest=v),indent=2)+'\n')
if __name__=='__main__':main()
