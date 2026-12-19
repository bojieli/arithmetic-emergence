from score import *
from calibrate import modes,angle,remap
def slope_test(case):
 print(case)
 for receiver,q in [('W','l'),('M','m')]:
  ref=modes(paths('round862/reference','isolated',q,724))
  p=[read(case,j,q) for j in [1,-1]]
  onset=541 if case=='return' else 540
  print(receiver,'max |late x|',max(np.max(abs(x[0][:,onset:])) for x in p))
  for s in ['plus','minus','odd','even']:
   raws=parity([z[1][1] for z in p],s)*1e6
   pred=parity([point(case,j)[1] for j in [1,-1]],s)
   vals=[]
   for j,sign in enumerate([1,-1]):
    m=modes(paths(*profiles[case][2*j:2*j+2],q))
    u=t+point(case,sign)[1]
    ctrl=remap(ref,u,.4,15)
    d=(angle(m)-angle(ctrl))/np.gradient(angle(ref)[:721])
    vals.append(d)
   y=parity(vals,s)*1e6
   a,b=onset,onset+60
   print(s,'raw slope, aligned slope, raw change of 30-sample mean, aligned change, calibrated mean and min above point',*np.round([slopes(raws,a),slopes(y,a),raws[-30:].mean()-raws[a:a+30].mean(),y[-30:].mean()-y[a:a+30].mean(),y[a:].mean(),y[a:].min()],4))
if __name__=='__main__':
 for case in profiles:
  try:slope_test(case)
  except FileNotFoundError as e:print('pending',case,e)
