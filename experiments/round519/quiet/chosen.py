from run import *
w=float(sys.argv[1]);S,D=map(int,sys.argv[2].split('d'))
T=2*S+D+120;L=T//2+230
for v in [0,.016,.024]:
 start=time.time()
 run([0],S,w,D if v else 0,v,1,.05,L,T,style='chosen' if v else 'rest')
 print(w,S,D,v,time.time()-start,flush=True)
