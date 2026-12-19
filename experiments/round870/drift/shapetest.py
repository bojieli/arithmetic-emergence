from cancel import *
q=np.load('shape_mixed_0.125.npz')
ref=tuple(q[k][0] for k in ['z','norm','phase'])
vars=[tuple(q[k][i]-q[k][0] for k in ['z','norm','phase']) for i in (1,2)]
def omega(z,l,h):
 w=slope(t[l:h+1],ref[2][l:h+1]);u=t[l:h+1]-t[l:h+1].mean();v=z[l:h+1]
 H=np.hanning(len(u))
 for _ in range(6):
  a=H*np.exp(-1j*w*u);b=-1j*u
  F=a@v;G=(a*b)@v;J=(a*b*b)@v
  w-=np.vdot(F,G).real/(np.vdot(F,J).real+np.vdot(G,G).real)
 return w
delay=-.0031655*120*np.sum(np.loadtxt('weights.txt'))
print('delay',delay)
for l,h in [(800,4320),(4320,8640),(800,8640)]:
 w=omega(ref[0],l,h)
 carriers=np.array([(omega(v[0]+ref[0],l,h)/w-1)*1e6 for v in vars])
 print(l,h,'positive,reverse,odd,even',np.round([*carriers,(carriers[0]-carriers[1])/2,carriers.mean()],6))
 odd=tuple((a-b)*.5 for a,b in zip(*vars))
 raw=harm(ref,odd,704,l,h)
 corrected=tuple(a-delay*CubicSpline(t,x)(t,1) for a,x in zip(odd,ref))
 adj=harm(ref,corrected,704,l,h)
 for name,r in [('raw',raw),('corrected',adj)]:
  print(name,'gain phase norm age amp',np.round([r[1],r[2],np.hypot(*r[1:3]),r[5]],7))
