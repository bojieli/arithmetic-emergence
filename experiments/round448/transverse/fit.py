import glob,math
for f in sorted(glob.glob('nout*')):
 data=[tuple(map(float,l.split())) for l in open(f)]
 assert data[-1][0]==150
 print(f,'L2 final/initial',data[-1][1]/data[0][1])
 for a,b in [(60,100),(100,140),(60,140)]:
  x=[(t-(a+b)/2,math.log(v)) for t,v in data if a<=t<=b]
  print(a,b,sum(i*j for i,j in x)/sum(i*i for i,j in x))
