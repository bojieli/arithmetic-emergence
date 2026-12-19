from config import *
base=json.loads(Path('prediction.json').read_text())
out={}
for key,(n,d) in pairs.items():
 k=K0/d**2
 factor=(k+25*(1+K0-k))/(4*k)
 out[key]=dict(factor=factor)
 for b,row in base[f'r{d}-.1']['fields'].items():
  val={}
  for q,z in [('delay','delay'),('angle','theta'),('slow','slow')]:
   val[q]=row['base'][z]+(factor-1)*row['direct'][z]
   val[q+'_difference']=(factor-1)*row['direct'][z]
  out[key][b]=val
 print(key,factor,*[out[key][b][q]*1.e6 for b,q in [('0','delay'),('8','angle'),('16','angle'),('24','angle')]])
Path('forecast.json').write_text(json.dumps(out,indent=1))
