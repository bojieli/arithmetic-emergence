from run import *
def preview(n):
    f=next(Path('.').glob('tmp*/stream'))
    size=36*256*61*7
    L={};T={}
    with f.open('rb') as file:
        for q in (1,2,0,4)[:min(n,f.stat().st_size//(size*16))]:
            A=array('d');B=array('d');A.fromfile(file,size);B.fromfile(file,size)
            L[q],T[q],g=group(q,A,B)
            print('q',q,g['rms'],g['worst'],g['score']['1e-09']['1']['read'])
            if q!=1:print(summarize(profiles(L[q],L[1])))
    return L,T
if __name__=='__main__':preview(4)
