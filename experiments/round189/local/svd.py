import os
for k in ['VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from ctypes import CDLL,c_int,c_double,byref as ref
from ctypes.util import find_library
dgesvd=CDLL(find_library('Accelerate')or find_library('lapack')).dgesvd_
def svd(rows):
 m,n=len(rows),len(rows[0]);r=min(m,n)
 a=(c_double*(m*n))(*(z for col in zip(*rows)for z in col))
 s=(c_double*r)();u=(c_double*(m*r))();vt=(c_double*(r*n))()
 lwork=256*(m+n+r);work=(c_double*lwork)();info=c_int()
 cm,cn,cr,cl=map(c_int,(m,n,r,lwork))
 dgesvd(b'S',b'S',ref(cm),ref(cn),a,ref(cm),s,u,ref(cm),vt,ref(cr),work,ref(cl),ref(info))
 assert info.value==0
 return list(s),[list(u[i*m:i*m+m])for i in range(r)],[list(vt[i::r])for i in range(r)]
