from run import *
import hashlib
def load(path):
 return json.loads(Path(path).read_text())
def old(path):
 p=Path('../../round125/joint')/path
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 assert h==dict({'results.json':'4872bbfdf76447d92cae5fd3193c6d45120c09707705474258928afc9809faa6','modal.json':'69fd25547b21c7ca27541529da9be9ed534d52b0b08e826a10f70dbef213cfc3'})[path]
 return load(p)
def val(v,k,mode):
 x=(v if mode=='' else v[mode])[k]
 return complex(*x) if isinstance(x,list) else x
for file in ['results.json','modal.json']:
 olddata=old(file);data=load(file)
 assert len(olddata)==len(data)
 for a,b in zip(olddata,data):
  for key in ['a','b','q','g','probe','tag','j','d','target']:assert a[key]==b[key]
 for mode in ([''] if file=='results.json' else ['exact','none']):
  print(file,mode)
  for j in [1,2,3,4,5]:
   v=[(a,b) for a,b in zip(olddata,data) if a['tag']=='main' and a['j']==j and a['probe']]
   active=[(a,b) for a,b in v if a['target']!=None]
   omit=[(a,b) for a,b in v if a['target']==None]
   print(j,'changes',*[sum(read(val(a,k,mode if mode!='none' else 'exact'),t)!=read(val(b,k,mode),t) for a,b in v) for k in ['neutral','angle','intensity'] for t in [1e-12,1e-10]])
   print('magnitudes',*[max(abs(val(a,k,mode if mode!='none' else 'exact')-val(b,k,mode)) for a,b in active) for k in ['neutral','angle','intensity','delta']])
   if mode=='none':print('sextic-null',*[max(abs(val(b,k,'exact')-val(b,k,mode)) for a,b in active) for k in ['neutral','angle','intensity','delta']])
   if mode=='exact':print('accuracy',*[sum(read(val(b,k,mode),t)==b['target'] for a,b in active) for k in ['neutral','angle','intensity'] for t in [1e-12,1e-10]],'null',*[sum(read(val(b,k,mode))!=None for a,b in omit) for k in ['neutral','angle','intensity']])
 if file=='results.json':
  print('no clock changes',sum(read(val(a,'neutral',''),t)!=read(val(b,'neutral',''),t) for a,b in zip(olddata,data) for t in [1e-12,1e-10] if not a['probe'] and a['tag']=='main' and a['j']>0))
