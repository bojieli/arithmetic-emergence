import trial,json
from math import sqrt,pi
def group(v):
 d=open('trial.py').read().split('if __name__')[0]
 d=d.replace('for v in [(0.,0.,0.),(2*pi/5,-4*pi/5,2*pi/5)]:','for v in ['+str(v)+']:')
 ctx={}
 exec(d,ctx)
 return [ctx['grid'](n)for n in (16,32,64,128,256,512)]
if __name__=='__main__':print(json.dumps([group(v)for v in [(0.,0.,0.),(2*pi/5,-4*pi/5,0),(2*pi/5,-4*pi/5,2*pi/5)]],indent=1))
