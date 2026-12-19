"""Optional harmonic-coordinate body control. Incident is still the original one."""
from generate import fork
import sys
def coordfork(path):
 s=fork(path)
 i=s.index('                    r=np.hypot')
 j=s.index('                for direction',i)
 s=s[:i]+'''                    block=slice(5*m,5*m+5)
                    xi=h*(chi[:,block]-offset[block]).T
                    body=fields
                    for j in range(5):
                        sel=np.flatnonzero(abs(z-center+xi[j])<96.)
                        r=np.hypot(rho,z[sel]-center+xi[j,sel])
                        q=r/(c*.02)
                        lo=q.astype(int)
                        frac=q-lo
                        t=np.clip((96-r)/16,0.,1.)
                        win=t**3*(10+t*(-15+6*t))
                        for k in range(2):
                            row=U[k,m,j]
                            body[k,j][:,sel]=((1-frac)*row[lo]+frac*row[lo+1])*win
                fields=np.zeros_like(body)
'''+s[j:]
 return '\n'.join(line for line in s.splitlines() if 'body[:,:,:,1:-1]+=' not in line)
if __name__=='__main__':print(coordfork(sys.argv[1]))
