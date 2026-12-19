from forecast import *
import hashlib
rms=lambda x:np.sqrt(np.mean(abs(x)**2))
for row in open('projection.sha256'):
 h,path=row.split()
 assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h
for label,name in zip(settings,['single','mix']):
 p=[np.load(f'../../tide/{name}_{j}.npz') for j in range(5)]
 a=[np.load(f'data/b_260_{j}_{label}_2_0.05_1100.npz') for j in J]
 rows=list(csv.DictReader(open('scores.csv')))
 net=np.array([float(row['measured']) for row in rows if row['label']==label]).reshape(5,3)
 pred=np.array([q['net'] for q in p])
 print(label,'mean obs pred, SD obs pred, mean error, centered rms',net.mean(0),pred.mean(0),net.std(0),pred.std(0),(net-pred).mean(0),(net-pred).std(0))
 print('R88',net[:,1],pred[:,1])
 for k in ['x','v']:
    y=np.array([q[k] for q in a]);z=np.array([q[k] for q in p])
    print(k,'rms obs pred, rel err, normalized overlap',rms(y),rms(z),rms(y-z)/rms(y),np.mean(y*z)/rms(y)/rms(z))
