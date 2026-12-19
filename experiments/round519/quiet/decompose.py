import numpy as np,glob
for name in sorted(glob.glob('piece1*.npz')):
 w=name.split('_')[2];S=int(name.split('_')[1][3:])
 def value(f):
    d=np.load(f)
    return -(d['W'][:,1]/d['W'][:,0]).imag
 total=value(name.replace('piece1','p') if S!=700 else name.replace('piece1_new700','g_700d100'))
 a=value(name);b=value(name.replace('piece1','piece2'));c=total-a-b
 print(w,S,*[round(q[-1],6) for q in [a,b,c,total]],'peak',*[round(max(abs(q)),6) for q in [a,b,c,total]])
