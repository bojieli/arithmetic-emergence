pairs=[]
for k in [800,1000,1250,1600,2200,3200]:
 a,b=[[float(line.split()[8])for line in open(f'train{k}-{d}.dat')if float(line.split()[0])>=2400]for d in (1,-1)]
 print(k,min(a),max(a),min(b),max(b))
 pairs.append((min(a)>.15 and max(b)<.05,min(a)-max(b),k))
print(max(pairs))
open('chosen.txt','w').write(str(max(pairs)[-1])+'\n')
