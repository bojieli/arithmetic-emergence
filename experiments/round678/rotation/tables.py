from expanded import *
for folder in ['.','../../round681/rotation']:
    rows=list(csv.DictReader(open(folder+'/predictions.csv')))
    with open(folder+'/table.txt','w') as f:
        for i in range(0,len(rows),2):
            data=[]
            for r in rows[i:i+2]:
                c=np.array([complex(float(r['re'+str(j)]),float(r['im'+str(j)])) for j in range(5)])
                e,o,g,d,*_=calculate(c)
                data.append([e,o,max(o,max(abs(qorbit().conj()@U@c)**2)/12.5**2),d])
            print('|',i//2+1,'|',' | '.join([f'{a:.{digits}f} / {b:.{digits}f}' for (a,b),digits in zip(zip(*data),[4,3,3,5])]),'|',file=f)
