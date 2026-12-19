from contrast import *
import csv
def read(n,name):
    rows=list(csv.DictReader(open(f'../../round{n}/compact/timing.csv')))
    return np.array([float(a['calibrated']) for a in rows if a['name']==name]).reshape(5,3)
for label,a,b,h,c in [('axial',read(540,'mirror'),read(544,'minus'),read(544,'half'),read(540,'cut')),('model',p,n,load('../../round544/tide/amp_0.5_140_'),z)]:
    est=-.5*a+b/6+4*h/3
    print(label,'mean estimate',est.mean(0),'actual',c.mean(0),'error rms',np.sqrt(np.mean((est-c)**2,axis=0)),'avg error',np.mean(est-c,axis=0),'max',np.max(abs(est-c),axis=0))
