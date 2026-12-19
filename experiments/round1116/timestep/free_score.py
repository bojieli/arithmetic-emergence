from score import *
def signal(h,dt,v):
 return np.load('free/'+str(h)+'_'+str(dt)+'_'+str(v)+'.npy')
def phase(q):return -np.unwrap(np.angle(q))
def records(h,dt,v,i):
 r=phase(signal(h,dt,0)[i]);z=phase(signal(h,dt,v)[i])
 slope=1e6*(fit(z)/fit(r)/np.sqrt(1-v*v)-1)
 age=inverse(r,z)
 return slope,age
def main():
 for v in [.2,.3]:
  for i in [0,1,2]:
   a,y=records(0,0,v,i)
   print('v,R,continuum slope',v,i*10,a)
   for h,dt in [(0,.1),(0,.05),(1,0),(1,.1),(1,.05),(.5,0),(.5,.1)]:
    b,z=records(h,dt,v,i)
    shift=z-y; step=int(np.ceil(1000/np.sqrt(1-v*v)))
    e=np.max(abs(shift[2000+step:]-shift[2000:-step]))*1e6/(step*np.sqrt(1-v*v))
    print(h,dt,'slope error & max 1000 interval shift',b-a,e)
 c=read(base)
 for h,dt in [(1,.1),(1,.05),(1,0),(0,0)]:
  trial=c+np.array([phase(signal(h,dt,v)[1])-phase(signal(1,.1,v)[1]) for v in [0,.2]])
  measure('add transfer '+str(h)+' '+str(dt),trial)
if __name__=='__main__':main()
