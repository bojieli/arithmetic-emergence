from scores import *
import csv
rows=list(csv.DictReader(open('../../round1079/scan/main.csv')))
head='x450 x960 overlap raw fixed unit unitPct first second firstH secondH'.split()
print('predicted minus measured',' '.join(head))
sim=[]
for row in rows:
    if float(row['dt'])!=.02:continue
    q=row['q'];w=int(row['d'])
    if w not in [80,100,140,160]:continue
    z,B=load(dict(l='weak',m='mixed',p='pure')[q],w,1)
    avg=z[880:].mean(0);mid=z[450]
    C=avg[0]+.046*avg[1]
    M=mid[0]+.046*mid[1]
    pred=np.array([mid[5],z[-1,5],avg[2],avg[0],C,avg[3],100*(C/avg[3]-1),M-B/2,C-M-B/2,mid[1],avg[1]-mid[1]])
    error=pred-np.array([float(row[k])for k in head])
    sim.append(error)
    print(q,w,*np.round(error,6))
if sim:print('rms',len(sim),*np.round(np.mean(np.array(sim)**2,0)**.5,6))
else:print('No measured records yet for these widths')
