from score import *
for k in ['Q0.01_1','Q0.005_1','P0.0','F0.01_1','F0.005_1','F0.0_1']:
 if not Path(k+'.gz').exists():continue
 _,r=load(k)
 c=[x[-2]for x in r[200:1101]]
 w=peak(c,.033);A=abs(spec(c,w))
 v=[x[19]for x in r[300:1201]]
 print(k,A,abs(spec(v,w*2)),abs(spec(v,w*3)))
 for i in [12,21]:
  power=(r[1200][i+3]-r[800][i+3])/800
  action=(r[1200][i+4]-r[800][i+4])/800
  print(i,power,action,power/action,power/A**6)
