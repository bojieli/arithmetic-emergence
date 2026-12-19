from proof import *
for nw in [1,5]:
    M,C=make(nw)
    M.tofile('native%d.bin'%len(M))
    np.ascontiguousarray(C).tofile('comp%d.bin'%len(M))
    graph(nw)[1].T.astype(np.int32).tofile('idx%d.bin'%len(M))
