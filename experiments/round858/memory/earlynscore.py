from analyze import *
X=np.array([np.load(f'earlyn_{q}_1.0_0.125_900.npz')['ages'] for q in tags])
gap=X[1]-X[0]
x=np.loadtxt('early_trajectory.txt')[:,4]
old=series(load('*_1.0_0.125_1100_10000_145'))[3][120:1021]
for q,y in [('curvature',x),('positive',gap[1]),('odd',(gap[1]-gap[2])/2),('old shifted',old)]:
 print(q, np.round([slope(y[l:l+181],np.arange(181)) for l in (420,540)],4),'ages',np.round(y[[420,540,600,720]],2),'RMS vs curvature over 420–720',rms((x-y)[420:721]))
