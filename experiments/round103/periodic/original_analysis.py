import sys,json,math
from pathlib import Path
r=Path('../../round99/long');p=Path('../../round96/core')
sys.path[:0]=[str(r.resolve()),str(p.resolve())]
from reduce import read,analysis,compare
def stats(v):
 core=analysis(v,5)
 last=core['quarter'][-1]
 loss=(v[1356][25]-v[1808][25])/v[0][24]
 s=[dict(time=x[1]*.2,Jcore=x[25]/v[0][24],first=x[20]/v[0][16],second=(x[16]-x[20])/v[0][16]) for x in v[::113]]
 return dict(core=core,samples=s,loss=loss,share=-last['source']/loss)
def main():
 d=read('packet5.txt',30)
 a=[list(map(float,l.split())) for l in (p/'reference0.txt').read_text().splitlines()]
 m=compare(d,a,904)
 b=stats(read(r/'packet1.txt',30))
 z=stats(d)
 e=z['samples'][-1]
 diffs={k:e[k]-b['samples'][-1][k] for k in ['Jcore','second']}
 out=dict(match=m,periodic=z,damped=b,differences=diffs,sensitive=any(abs(x)>.05 for x in diffs.values()),
  reproduced=max(m.values())<1e-9 and e['Jcore']<.6 and e['second']>.1 and z['loss']>0 and z['share']>.5)
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
 print(m,e,z['share'],z['core']['quarter'][-1],diffs,out['reproduced'])
if __name__=='__main__':main()
