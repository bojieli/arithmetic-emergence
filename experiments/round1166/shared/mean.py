from score import *
def run(v=.5,h=.5):
 def check(paths,names):
  err=[]
  for i,p in enumerate(paths):
   for k in names:
    x=D[k][i][0]
    r=480-160-abs(p[480:]-x[:-480])
    err.append(min(r))
  print('minimum steering slack',min(err))
  assert min(err)>0
 for key,b in [('trim',None),('mean',.5),('threequarters',.75)]:
  paths=[T*0,T*v] if b==None else [(1-b)*D['L'][i][0]+b*D['W'][i][0] for i in [0,1]]
  if b:check(paths,'LW')
  y,u=measure(paths,key)
  if 'S' in y:print('W-S',scan(y['W']-y['S']+u,u,1000))
if __name__=='__main__':run()
