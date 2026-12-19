from pathlib import Path
import json,tempfile,subprocess as sp,shutil,sys,math,statistics as st,gzip
def examine(root,key,alt):
 data=json.loads(Path(alt).read_text()); out=[]
 for i,(delay,j,_)in enumerate(map(json.loads,gzip.open(key))):
  if j[6]!=15 or j[7]!=36 or not j[9]:continue
  best=sorted(data[5*i:5*i+5],key=lambda r:r[3]);first,second=best[:2]
  gap=.00032*(math.sqrt(second[3])-math.sqrt(first[3]))/2
  out.append([i,first[1]==delay,gap,math.dist(first[2],second[2]),first[0]==((j[2]*j[3]-j[4]*j[5])%5)])
 print(root,'n and correct times,labels',len(out),sum(x[1]for x in out),sum(x[4]for x in out),'fixed trace L2 gap/2 min,median',min(x[2]for x in out),st.median(x[2]for x in out))
 return out
allruns=[examine('fresh','key.gz','alternatives.json')]
with tempfile.TemporaryDirectory()as d:
 for f in ['fit.py','tile.inc','predict.cpp','decode.cpp','blind.py','../../round200/double/inputs.gz']:shutil.copy(f,d)
 sp.run([sys.executable,'blind.py'],cwd=d,check=True)
 old=examine('R200','../../round200/double/key.gz',Path(d)/'alternatives.json')
 allruns.append(old)
 pred=json.loads((Path(d)/'predictions.json').read_text())
 prev=json.loads(Path('../../round200/double/predictions.json').read_text())
 for i,_,_,_,_ in old:
  if prev[i][0]==5:print('previous failure',i,'old/new',prev[i][:4],pred[i][:4])
Path('contrast.json').write_text(json.dumps(allruns))
