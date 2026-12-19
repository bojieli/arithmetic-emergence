from run import *
w=float(sys.argv[1])
for style,v in [('weak',.002)]:
    run([0],5000,w,120,v,1,.05,500,3675,style=style)
    print(w,style,flush=True)
