from kit import *
start('Can we predict the drift?')
txt(480,167,'Clock error after the wave has passed',38,M)
line(135,235,215,235,C,7); txt(238,235,'Prediction',37,C,anchor='lm')
circle(534,235,9,A);txt(560,235,'Measured',37,A,anchor='lm')
for i,(k,title) in enumerate([('opposed','Opposite pulses'),('wide','One long pulse')]):
 t,y,_,z=np.loadtxt(folder.parents[2]/'round1266/quadratic'/(k+'.csv'),delimiter=',',skiprows=1).T
 t,y,z=[v[:3744].reshape(-1,48).mean(1) for v in (t,y,z)]
 x=161+730*(t-1200)/1872
 base=478+84*i; scale=1100
 txt(160,304+443*i,title,36,W,anchor='lm')
 for a in [0,.1*(-1)**i]:
  Y=base-a*scale
  line(157,Y,900,Y,D,3)
  txt(134,Y,'0' if not a else f'{a:+.1f}',33,M,anchor='rm')
 path(list(zip(x,base-scale*z)),C,6)
 for j in range(0,len(t),3):circle(x[j],base-scale*y[j],7,A,BG,1)
txt(161,520,'1,200',30,M);txt(530,520,'Simulation time',30,M);txt(878,520,'3,072',30,M)
end('Weak pulses helped predict what a\n20× stronger pulse would do.')
save('drift')
