from measure import parts
from radial import *
base=parts(np.loadtxt('../../round682/charge/main.txt'))
def radial(tag):
 z=list(run(Path(tag+'.txt')))[1]
 return z[[1,2,3,4,5,7,8,9]]
ref=radial('sel_4_.25')
print('test E S/E-1 endpoint stress residual Q/E-1 A/E-1 Gauss')
for tag in ['sel_3.2_.25','sel_2.5_.25','sel_4_.125','rnd_4_.25']:
    y=base[:8]+radial(tag)-ref
    print(tag,*y)
