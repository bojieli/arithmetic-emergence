from evaluate import *
from collections import defaultdict
dct=defaultdict(dict)
for row in csv.DictReader(open('table.csv')):
    tag,kind,h,dt,j,i=(row[k] for k in ['tag','kind','h','dt','j','side'])
    dct[(tag,kind,h,dt,int(i))][int(j),int(row['R']),int(row['N']),int(row['step'])]=np.array([float(row[k]) for k in ['me','kinetic','external','isolated','residual','subtracted']])
print('means, SDs, shifts N16,N32,step2,Rlo,Rhi')
for (tag,kind,h,dt,i),values in sorted(dct.items()):
    if kind=='rest':continue
    js=[0] if tag=='aa' else list(range(-2,3))
    r0,lo,hi=(88,80,96) if tag[i]=='a' else (108,100,112)
    if (-2,r0,64,1) not in values and tag=='ab':continue
    if any((j,r0,64,1) not in values for j in js):continue
    def vals(r=r0,n=64,s=1):
        return np.array([values[j,r,n,s] for j in js])
    z=vals()
    print(tag,kind,h,dt,i)
    print('mean',*['%.3f'%q for q in z.mean(axis=0)])
    print('sd',*['%.3f'%q for q in z.std(axis=0)])
    print('residual by j',*['%.3f'%q for q in z[:,4]])
    print('shift',*['%.4g'%np.max(abs(arr[:,4]-z[:,4])) for arr in [vals(n=16),vals(n=32),vals(s=2),vals(lo),vals(hi)]])
    print('subtracted shift',*['%.4g'%np.max(abs(arr[:,5]-z[:,5])) for arr in [vals(lo),vals(hi)]])
