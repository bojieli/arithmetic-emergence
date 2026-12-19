from calibrate import *
launches=json.loads(Path('launches.json').read_text())
keys=('main','weak','off','half','reverse','large','fine','fineweak','finehalf','early','front','late','veryearly','tail','halfsource','other')
def params(key):
 assert key in keys
 d=2 if key.startswith('fine') else 1
 g={'weak':.001,'off':0.,'fineweak':.001,'reverse':-.032}.get(key,.032)
 T={'veryearly':12,'early':24,'front':36,'tail':44,'late':68}.get(key,56)
 return (700 if key=='large' else 600)*d,d,g,T,.025 if key=='halfsource' else .05,.005 if key in ('half','finehalf') else .01
def trials(key):
 n,d,g,T,a,b=params(key)
 dist=36 if key=='other' else 30
 modes=[0,1,2] if key in ('main','fine','half','finehalf','weak','fineweak','other','early','front','late','veryearly','tail') else [0,1]
 speeds=[0,25,-25,50,-50,99]
 if key in ('early','front','late','veryearly','tail','halfsource','other'):speeds=[0,99]
 if key in ('finehalf','fineweak'):speeds=[0,50,-50,99]
 out=[]
 for r in (1,2):
  for pct in speeds:
   z=launches[f'{d}/{r}/{pct}']
   for m in modes:
    for sign in (1,-1):
     out.append((f'{r}/{pct}',(5*dist*d,m,sign,int(pct==99),5,z['re'],z['im'],r,z['p'],z['velocity'])))
 return out
if __name__=='__main__':
 key=sys.argv[1]
 n,d,g,T,a,b=params(key)
 _,_,_,_,ac=design(1,False)
 _,_,_,_,bc=design(2,False)
 ar,ai,_=wave(0,d,1,False)
 br,bi,_=wave(0,d,2,False)
 rows=trials(key)
 print(n,int(d==2),d)
 print(T*5*d,len(rows),a,g,b,ar,ai,br,bi,*ac,*bc,*[q for _,row in rows for q in row])
