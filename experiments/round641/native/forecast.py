from loss import *
for i,rng in enumerate([0,620,646,647,648,649]):
 for noise in (['full','even','odd'] if rng==646 else ['full']):
  pts=[]
  for j,mode in enumerate(probes[1:]):
   a=np.load('blind_mixed_1_0.05_'+mode+'.npz')
   skip=(noise=='even' and mode[0]=='1') or (noise=='odd' and mode[0]=='0')
   c=abs(a['coeff'][0 if skip else i]);power=np.sum(a['power'])*c*c
   gamma=a['z'].real
   pts.append([power,gamma])
  pts=np.array(pts)
  def loss(t):return pts[:,0]*np.expm1(2*pts[:,1]*t)/(2*pts[:,1])/18.038
  times=[brentq(lambda x:loss(x).sum()-level,0,5e6) for level in [.0001,.001,.01,.1]]
  print(rng,noise,*[round(x) for x in times],*np.round(loss(times[2])/.01,5))
