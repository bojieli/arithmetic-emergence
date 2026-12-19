import numpy as np
for q in ['W','M','P','414']:
    def load(path):
        return np.array([[float(v) for v in line.split()[7:]] for line in open(q+path)])
    x=load('.evo')
    c=load('.cut')
    print(q,'early S−E, I−E, S−I',x[4,:3],'late',x[5,:3],'cut',c[0,:3])
    print('S−I step change',abs(x[0,2]-x[2,2]),'grid',abs(x[2,2]-x[4,2]),'grid cut',abs(x[6,2]-c[0,2]))
    print('cut contributions S−I',-c[0,5],-4*c[0,6]/3,-c[0,7],'res',c[0,3]-c[0,4])
    assert abs(c[0,2]+c[0,5]+4*c[0,6]/3+c[0,7]-c[0,3]+c[0,4])<1.e-8
