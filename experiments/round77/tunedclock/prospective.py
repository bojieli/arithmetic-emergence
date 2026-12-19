from diffraction import *
import subprocess,time,sys
def specs():
 out=[]
 for q,width in [(.16,9.5),(.23,12.5),(0.,12.5)]:
  for r in (1,2):
   c=dict(**design(r,q),amp=.15,m=420,n=1000,steps=480,width=width)
   out.append(dict(c=c,p=predict(c)))
 return out
if __name__=='__main__':
 Path('holdout.json').write_text(json.dumps(specs(),indent=2)+'\n')
