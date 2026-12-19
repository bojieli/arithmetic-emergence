from detector import *
def score(label,scale,step):
    b=np.load(label+'.npz')
    x=np.stack([np.loadtxt(f'{q}_{label}_{scale}_{step}.txt') for q in 'lp'])
    odd=(x[:,0]-x[:,1])/(2*float(scale))
    d=x[0]-x[1]
    gap=odd[0]-odd[1]
    goal=b['pred'][0]-b['pred'][1]
    print(label,scale,step,'corrected signed gaps',d[:,1],'raw and corrected rescaled odd gap',gap,'forecast',goal,'relative error',gap[1]/goal-1)
    print('per clock scaled raw/corrected odd',odd,'forecast',b['pred'])
for label,scale,step in [('free','1',.0625),('free','.25',.0625),('null','1',.0625),('free','1',.04),('null','1',.04)]:
    if all(Path(f'{q}_{label}_{scale}_{step}.txt').exists() for q in 'lp'):score(label,scale,step)
for q in 'lp':
    z=np.load(f'../../round1008/joint/loaded_{q}_0.0625.npz')
    print('R1008',q,'odd',(read(q,z['1.0'],z['0.0'])-read(q,z['-1.0'],z['0.0']))*5.e5)
