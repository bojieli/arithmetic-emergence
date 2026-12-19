from score import *
x=load('main')
speed=np.genfromtxt('exact.csv',names=True,delimiter=',')
y=np.genfromtxt('scores.csv',names=True,delimiter=',',dtype=None,encoding='utf-8')
for j in range(6):
    m=speed[j*8:j*8+8]
    print(j,*[tuple(np.round([min(m[k]),max(m[k])],6))for k in ['c0','gap','gaprms']])
for z in ['acc','shared','halfNoise']:
    for r in [8,16]:
        print(z,r,'to',40 if r==8 else 32,'rho',spearmanr(y[z][r:48-r],speed['gap'][r:48-r]).statistic)
print('max residual',max(speed['residual']))
