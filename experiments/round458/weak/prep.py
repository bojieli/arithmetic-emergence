from radial import *
G=Grid(3,1000,.125)
d=np.load('sol1.0.npz')
Y,u=[np.array([np.interp(G.r,d['r'],a) for a in d[key]]).T for key in ['Y','u']]
prev=d['w']
for w in [.407,.4085,.4089,.410,.412,.414]:
 scale=np.sqrt((m-w)/(m-prev))
 Y,u=[np.array([np.interp(G.r*scale,G.r,a) for a in arr.T]).T for arr in (Y,u)]
 Y,u=1+(Y-1)*scale**2,u*scale**2
 state=newton(G,Y,u,w=w,tol=2e-11)
 assert state is not None and abs(state['u']).max()>1e-5
 Y,u,prev=state['Y'],state['u'],w
 print(w,state['J'],state['E'],1-state['E']/(m*state['J']))
 for h in [1.,.5]:
  r=np.arange(round(1000/h)+2)*h
  def interp(x):return np.array([np.interp(r,G.r,y) for y in x.T]).T[:,:,None]
  z=np.arange(5)*4*np.pi/5
  q=interp(Y)-1+np.sqrt(2)*interp(u)*np.cos(z)
  p=np.sqrt(2)*interp(u)*w*np.sin(z)
  np.r_[w,state['E'],q.ravel(),p.ravel()].tofile(f'i{w}_{h}.bin')
