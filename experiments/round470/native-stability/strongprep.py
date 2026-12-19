from launch import *
from balance import Grid,newton
for w in [.391,.3882,.3853364,.38,.375,.37]:
 init(np.load('strong_'+str(w)+'_4.npz'),.25,200,'temp.bin')
 np.fromfile('temp.bin')[2:].tofile('s'+str(w)+'.bin')
G=Grid(3,500,.25)
Y,u=np.load('fine_0.394591845_1.npz')['X'].transpose(2,0,1)
for w in np.linspace(.394591845,.34,32):
 t=newton(G,Y,u,w=w)
 assert t
 Y,u=t['Y'],t['u']
print(t['J'])
init(dict(X=np.stack([Y,u],axis=2),r=G.r,w=w),.25,200,'temp.bin')
np.fromfile('temp.bin')[2:].tofile('positive.bin')
