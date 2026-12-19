import json,subprocess as s,concurrent.futures as cf,gzip
from pathlib import Path
def run(job):
 name,*args=job
 raw=s.check_output(['./radial',*map(str,args)])
 Path(name+'.gz').write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+raw,mtime=0))
 data=[list(map(float,x.split()))for x in raw.splitlines()]
 late=data[-201:]
 print(name,len(data), *['%.6g'%x for x in [data[0][7],max(abs(t[7]+t[8]-data[0][7])for t in data),max(t[5]for t in data),min(t[3]for t in late),max(t[3]for t in late)]],flush=True)
def batch(jobs):
 with cf.ThreadPoolExecutor(max_workers=6)as pool:list(pool.map(run,jobs))
if __name__=='__main__':
 jobs=[]
 for mode in ['sync','free','lag']:
  for d in [3,2,4,5]:
   for l in ([1,78]if d!=3 and mode!='free' else [1]):
    jobs.append((f'{mode}{d}_{l}',d,l,.5,2400,6400,.25,mode))
 batch(jobs)
