from pathlib import Path
s=Path('mode.py').read_text().split(' for N in (1,')[0]
exec(s+"""
 prepare(tmp,1.084)
 for h in (.5,.25,.125,.0625,.03125):
  for R in (240,360,480):
   x,y=1.075,1.095
   for it in range(7):
    X=solve(x,R,h,.032,1);Y=solve(y,R,h,.032,1)
    if it==0:print('bracket',*X);print('bracket',*Y);assert X[8]*Y[8]<0
    if abs(Y[8]/h)<1e-11:break
    x,y=y,y-(y-x)*Y[8]/(Y[8]-X[8])
   print('wall',*Y);print('open',*solve(y,R,h,Y[5],0),flush=True)
""")
