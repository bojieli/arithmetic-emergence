s=open('mesh.py').read().split(" print(label,h,residual")[0]
exec(s+'''
 JJ=(2-2*np.cos(2*np.pi/5))/8
 W=H+JJ/2*((X**2)[:,:,None]*I+T@((X**2)[:,:,None]*I)@T)
 print(label,h,count(W,h,1e-7),np.min(X),np.min(np.linalg.eigvalsh(W)),flush=True)
for label in ['1.0','1.2']:
 for h in [.5,.25,.1]:solve_mesh(label,h)
''')
