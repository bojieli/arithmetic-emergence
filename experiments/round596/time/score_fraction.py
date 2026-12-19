from score import *
assert hashlib.sha256((folder/'clock.json').read_bytes()).hexdigest()==(folder/'clockcommitment.txt').read_text().strip()
obs=json.load(open(folder/'clock.json'))['cases']
for k in ['outer','both']:
    errors=[]
    for line in open('fraction_prediction.txt'):
        mode,i,D,L,R,b,y,s,g,q=line.split()
        if mode!=k:continue
        i=int(i);p=cases[i];a=obs[i]
        ref=rows['primary'][i][-2:]
        errors.append([float(s)-a['start'],(float(q)-a['step'])*1e6,float(g)-a['gain'],float(D)-p['distance'],abs(complex(L)-complex(*p['left'])),abs(complex(R)-complex(*p['right'])),float(y)-ref[0],float(b)-ref[0]+ref[1]])
    e=abs(np.array(errors))
    gates=e<np.array([.01,20,.02,1,.02,.02,.025,.025])
    print('fraction',k,e.max(axis=0),'hits',gates.sum(axis=0),'joint',np.sum(np.all(gates,axis=1)))
