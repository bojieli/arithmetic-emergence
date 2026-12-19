from satellite import *
import satellite
masses=[m,np.sqrt(e[0]),np.sqrt(e[1])]
shifts=[]
for O in masses:
 satellite.O=O
 lam,_=operator(1,.03,270,10)
 shifts.append(-lam[0]*m/O/b)
print(masses,shifts)
rows=[]
for a in csv.DictReader(open('beat.csv')):
 name=a['name']
 if not name.startswith(('long16','long20','longfine16','longdouble16','longsoft16','longwide16')):continue
 cfg=json.loads(Path(name+'.json').read_text());h=cfg['args'][2];R=cfg['args'][1]
 B=np.fromfile(f'profile{R}.bin',count=3)[2]
 f=[];obs=[];s=[]
 for i,k in enumerate(('base','low','high')):
  mass=masses[i];wh=2*np.arcsin(h*mass/2)/h
  d=np.sqrt(1-(h*mass/2)**2)
  pred=wh-shifts[i]/(B*d);u=float(a[k+'freq'])
  obs.append(u);f.append(pred);s.append((wh-u)*B*d)
 o=dict(name=name,R=R,base=s[0],low=s[1],high=s[2],base_pred=shifts[0],low_pred=shifts[1],high_pred=shifts[2],beat=float(a['beatfreq']),beat_pred=2*f[0]-f[2],lowerbeat=float(a['lowerbeatfreq']),lowerbeat_pred=2*f[0]-f[1])
 rows.append(o)
 print(name,*['%.7g'%o[k]for k in ('base','low','high','beat','beat_pred','lowerbeat','lowerbeat_pred')])
write(rows,'frequencies.csv')
