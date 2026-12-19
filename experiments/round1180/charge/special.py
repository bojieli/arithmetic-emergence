from generate import *
with open('input.bin','rb')as f:
 a=f.read()
ang=2*np.pi/5
v=np.array(G)[:,2]
with open('special.bin','wb')as f:
 f.write(a[:-4*125*8])
 for k in [1,2]:
    np.cos(ang*k*v).tofile(f)
    (np.sin(ang*k*v)*np.sin(k*np.pi/5)/np.sqrt(2)).tofile(f)
