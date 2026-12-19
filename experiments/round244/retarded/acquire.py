from clock import *
data=json.loads(Path('new.json').read_text())
out={}
for d,rows in data.items():
 out[d]={}
 for tag,launch in rows.items():
  v=np.array(launch[0]['coeff'])
  a,b=run(int(d),v),run(int(d),-v)
  z=np.array(a['phase'])-np.array(b['phase'])
  print(d,tag,z.mean(axis=1),flush=True)
  out[d][tag]=dict(positive=a,negative=b,target=a['mean']-b['mean'],phase=dict(values=z.tolist(),average=z.mean(axis=1).tolist()))
Path('heldout.json').write_text(json.dumps(out,indent=1))
