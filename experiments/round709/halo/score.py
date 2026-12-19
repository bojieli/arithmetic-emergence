from pathlib import Path
import numpy as np
def load(tag,on):
    path=Path(f'{tag}{on}.txt')
    lines=path.read_text().splitlines()
    def matrix(label):
        return np.array([list(map(float,row.split()[1:])) for row in lines if row.startswith(label+' ')])
    E,F=matrix('E'),matrix('F')
    if E.shape!=(2601,6+(on==1200)) or F.shape!=(14*6*(2+(on==1200)),13):
        raise ValueError(f'{path} incomplete E={E.shape} F={F.shape}')
    assert np.isfinite(E).all() and np.isfinite(F).all()
    assert np.all(E[:,0]==np.arange(0,1300001,500))
    if on==400:
        old=np.loadtxt('../../round669/rotation/'+tag+'_1e-05_.05.txt',max_rows=len(E))
        for m in [201,len(E)]:print('archive max delta E150 to',E[m-1,0],abs(E[:m,2]-old[:m,7]*4*np.pi).max())
    return E,F

def score(E,F,on):
    def endpoint(t):
        return E[(E[:,0]>t-50000)&(E[:,0]<=t+50000)].mean(0)
    losses=endpoint(250000)-endpoint(1250000)
    print('endpoint losses E100 E150 E400 [E1200]',losses[1:-2])
    print('radius Hann total main second above below R692 residual endpoint_exact_minus_total')
    output={}
    for radius in ([150,400,1200] if on==1200 else [150,400]):
        for taper in [0,1]:
            A=F[(F[:,0]>=250000)&(F[:,1]<=1250000)&(F[:,2]==radius)&(F[:,3]==taper)]
            def energy(z,col):
                B=A[A[:,4]==z]
                assert len(B)==10 and np.all(B[:,0]==np.arange(250000,1250000,100000))
                return 1e5*B[:,col].sum()
            tot=energy(0,6)
            sec=energy(0,7)
            carrier=energy(1,7)
            H,L,J=energy(0,8),energy(0,9),energy(2,8)
            col={150:2,400:3,1200:4}[radius]
            exact=E[500,col]-E[2500,col]
            print(radius,taper,*['%.8g'%x for x in [tot,carrier,sec,H,L,J,tot-sec-carrier,exact-tot]])
            if not taper and radius==400:output=dict(H=H,L=L,J=J,E=losses[2])
    return output

def main():
    D={}
    for tag in ('npair','nsel'):
        for on in (400,1200):
            print(tag,on)
            E,F=load(tag,on)
            D[tag,on]=score(E,F,on)
    checks=[]
    for on in (400,1200):
        a,b=D['npair',on],D['nsel',on]
        checks.append(bool(a['H']>.10 and a['H']>3*abs(b['H']) and a['H']>100*abs(a['J'])))
        print('gate 1 onset',on,checks[-1])
    a,b=D['npair',400],D['npair',1200]
    checks.append(bool(a['L']>.10 and abs(b['L'])<.5*a['L']))
    print('gate 2',checks[-1])
    checks.append(bool(0<b['E']<=.85*a['E'] and max(D['nsel',on]['E'] for on in (400,1200))<.1))
    print('gate 3',checks[-1])
    print('joint',all(checks))
if __name__=='__main__':main()
