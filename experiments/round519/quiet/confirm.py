from run import *
w=float(sys.argv[1])
S,D=700,100
for v in [0,.016]:
 start=time.time()
 run([0],S,w,D if v else 0,v,1,.025,1040,1620,style='chosen' if v else 'rest')
 print(w,v,time.time()-start,flush=True)
