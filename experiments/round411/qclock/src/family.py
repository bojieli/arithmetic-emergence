# rest-frame family: omega(N), E(N) for continuation parameter b (run before any moving-clock measurement)
import numpy as np
exec(open('solve406.py').read().split('for amp in [')[0].replace("source2/profile20.bin","profile20.bin").replace("sol%.1f.npz","sol%.2f.npz"))
import sys
for a in [float(s) for s in sys.argv[1:]]:
    solve(300,1e-9,a)
