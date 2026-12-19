from grid import *
for g in [0,25,50,75,100]:
    k,r,z=reduced(500,g)
    print(500,g,k,np.sqrt(k),r,flush=True)
    del z
