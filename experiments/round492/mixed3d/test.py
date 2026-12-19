#!/usr/bin/env python3
# Round 410 formation solver: R404 smooth limit, y,w-independent sector (25 comps) or w-independent (125 comps).
# box X = grad V ; revised rule f_new=[f(X)+T f(TX)]/2 ; periodic cube ; 4th order FD ; leapfrog. See protocol.md.
import sys, os, json, time, argparse
sys.path.insert(0, os.environ.get('R410PY', '/tmp/r410/py'))
import numpy as np
import cupy as cp
import cupyx.scipy.ndimage as ndi

ap = argparse.ArgumentParser()
ap.add_argument('--N', type=int, default=128); ap.add_argument('--dx', type=float, default=2.0)
ap.add_argument('--dt', type=float, default=0.4); ap.add_argument('--T', type=float, default=1000.)
ap.add_argument('--NY', type=int, default=1)
ap.add_argument('--rule', default='rev', choices=['rev', 'orig'])
ap.add_argument('--freeze', type=int, default=0)          # 1: noattr control (local cell mean frozen)
ap.add_argument('--pin', type=int, default=0)             # 1: k=0 uniform mode pinned
ap.add_argument('--ic', default='gas')                    # gas | cold | ball:<file>[:n] | two:<file>:<sep>
ap.add_argument('--rho0', type=float, default=1e-4); ap.add_argument('--sigv', type=float, default=0.15)
ap.add_argument('--seed', type=int, default=1); ap.add_argument('--noise', type=float, default=1e-4)
ap.add_argument('--ynoise', type=float, default=-1)       # NY=5: noise in y-dependent comps (default = noise)
ap.add_argument('--light', type=float, default=10.); ap.add_argument('--full', type=float, default=100.)
ap.add_argument('--proj', type=float, default=1000.)
ap.add_argument('--out', default='run'); ap.add_argument('--dumpX', type=int, default=0)
ap.add_argument('--kick', type=float, default=0.)          # ball: velocity kick (not used)
ap.add_argument('--ckpt', type=float, default=0.)
ap.add_argument('--exterior',choices=['center','mean','cut'],required=True)
ap.add_argument('--perturb',type=float,required=True)
ap.add_argument('--ymode',type=int,required=True)
ap.add_argument('--mixed',type=str,default='')
ap.add_argument('--odd',action='store_true')
a = ap.parse_args()
assert a.NY==5 and a.rule=='orig' and a.noise==0
N, dx, dt, NY = a.N, a.dx, a.dt, a.NY
C = 25 * NY; N3 = N ** 3; L = N * dx
m2gap = None

src = r'''
#define NY %d
#define C (NY*25)
__device__ void force(const double*x,double*f,double*V){
 double b[C],v=0;
 for(int c=0;c<C;c++)b[c]=x[c]*x[c];
 for(int y=0;y<NY;y++){int yp=(y+1)%%NY,ym=(y+NY-1)%%NY;
  for(int q=0;q<5;q++)for(int z=0;z<5;z++){
   int c=(y*5+q)*5+z;
   double g=(4*b[c]-b[(y*5+(q+1)%%5)*5+z]-b[(y*5+(q+4)%%5)*5+z]-b[(yp*5+q)*5+(z+q)%%5]-b[(ym*5+q)*5+(z+5-q)%%5])/8;
   v+=b[c]*g/8;f[c]=x[c]*g/2;
  }}
 *V=v/C;
}
__device__ void flip(const double*x,double*y){
 const double T[5]={1.,0.30901699437494745,-0.8090169943749475,-0.8090169943749475,0.30901699437494745};
 for(int i=0;i<C;i+=5)for(int j=0;j<5;j++){
  double s=0;for(int k=0;k<5;k++)s+=T[(j-k+5)%%5]*x[i+k];
  y[i+j]=x[i+j]-.8*s;
 }
}
__device__ double fullforce(const double*x,double*f,int rev){
 double V;force(x,f,&V);
 if(rev){double tx[C],tf[C],V2;flip(x,tx);force(tx,tf,&V2);flip(tf,tx);
  for(int c=0;c<C;c++)f[c]=.5*(f[c]+tx[c]);V=.5*(V+V2);}
 return V;
}
__device__ double lap(const double*X,long o,long i,long j,long k,int N,double w){
 long N2=(long)N*N;
 #define AT(a,b,c) X[o+((a+N)%%N)*N2+((b+N)%%N)*N+((c+N)%%N)]
 return w*(-AT(i-2,j,k)-AT(i+2,j,k)-AT(i,j-2,k)-AT(i,j+2,k)-AT(i,j,k-2)-AT(i,j,k+2)
  +16*(AT(i-1,j,k)+AT(i+1,j,k)+AT(i,j-1,k)+AT(i,j+1,k)+AT(i,j,k-1)+AT(i,j,k+1))-90*AT(i,j,k));
}
extern "C" __global__ void kick(const double*X,double*P,int N,double dt,double w,int rev,int freeze){
 long idx=blockIdx.x*(long)blockDim.x+threadIdx.x,N3=(long)N*N*N;if(idx>=N3)return;
 long k=idx%%N,j=(idx/N)%%N,i=idx/((long)N*N);
 double x[C],f[C];
 for(int c=0;c<C;c++)x[c]=X[c*N3+idx];
 fullforce(x,f,rev);
 double mean=0;
 for(int c=0;c<C;c++){f[c]=lap(X,c*N3,i,j,k,N,w)-f[c];mean+=f[c];}
 mean=freeze?mean/C:0;
 for(int c=0;c<C;c++)P[c*N3+idx]+=dt*(f[c]-mean);
}
extern "C" __global__ void diag(const double*X,const double*P,double*O,int N,double w,int rev){
 long idx=blockIdx.x*(long)blockDim.x+threadIdx.x,N3=(long)N*N*N;if(idx>=N3)return;
 long k=idx%%N,j=(idx/N)%%N,i=idx/((long)N*N);
 const double S1[5]={0.,0.9510565162951535,0.5877852522924731,-0.5877852522924731,-0.9510565162951535};
 const double S2[5]={0.,0.5877852522924731,-0.9510565162951535,0.9510565162951535,-0.5877852522924731};
 double x[C],p[C],f[C];
 for(int c=0;c<C;c++){x[c]=X[c*N3+idx];p[c]=P[c*N3+idx];}
 double e=fullforce(x,f,rev)*C,n1=0,n2=0,r2=0,yv=0;
 for(int c=0;c<C;c++)e+=.5*p[c]*p[c]-.5*x[c]*lap(X,c*N3,i,j,k,N,w);
 for(int g=0;g<C;g+=5)for(int z=0;z<5;z++){
  double a1=0,a2=0;
  for(int q=0;q<5;q++){a1+=S1[(z-q+5)%%5]*x[g+q];a2+=S2[(z-q+5)%%5]*x[g+q];}
  a1*=.2;a2*=.4;n1+=a1*p[g+z];n2+=a2*p[g+z];r2+=a2*a2;
 }
 #if NY>1
 for(int c=0;c<25;c++){double mm=0;for(int y=0;y<NY;y++)mm+=x[y*25+c];mm/=NY;
  for(int y=0;y<NY;y++){double d=x[y*25+c]-mm;yv+=d*d;}}
 #endif
 O[idx]=e/C;O[N3+idx]=n1/C;O[2*N3+idx]=n2/C;O[3*N3+idx]=r2/C;O[4*N3+idx]=yv/C;
}
''' % NY
mod = cp.RawModule(code=src)
kick_k = mod.get_function('kick'); diag_k = mod.get_function('diag')
drift = cp.ElementwiseKernel('float64 p, float64 dt', 'float64 x', 'x += dt*p', 'drift')
blk = (256,); grd = ((N3 + 255) // 256,)
wl = 1.0 / (12 * dx * dx); rev = int(a.rule == 'rev')

def kick(X, P, h):
    kick_k(grd, blk, (X, P, np.int32(N), np.float64(h), np.float64(wl), np.int32(rev), np.int32(a.freeze)))
    if a.pin:
        P -= P.mean()

# ---------- linear modes (25-cell) ----------
xs = np.arange(5); U = np.roll(np.eye(5), 1, axis=1)
def Mr(r): return (np.diag(4 - 2 * np.cos(2 * np.pi * r * xs / 5)) - U - U.T) / 8
W = []; mu = []; grp = []
zs = np.arange(5)
for r in [0, 1, 2]:
    ev, vec = np.linalg.eigh(Mr(r))
    for jj in range(5):
        v = vec[:, jj]
        if r == 0:
            W.append(np.outer(v, np.ones(5)) / np.sqrt(5)); mu.append(ev[jj]); grp.append(0 if jj == 0 else 1)
        else:
            for fn in (np.cos, np.sin):
                W.append(np.outer(v, fn(2 * np.pi * r * zs / 5)) * np.sqrt(.4)); mu.append(ev[jj])
                grp.append(4 if r == 1 else (2 if jj == 0 else 3))
W = np.array(W).reshape(25, 25); mu = np.array(mu); mu[0] = 0.; grp = np.array(grp)
assert np.allclose(W @ W.T, np.eye(25))
ev2, vec2 = np.linalg.eigh(Mr(2)); m = float(np.sqrt(ev2[0])); e2 = vec2[:, 0] * np.sqrt(5); e2 *= np.sign(e2.sum())
evB, vecB = np.linalg.eigh(Mr(0)); evB[0] = 0.
GN = ['massless', 'neutral_massive', 'pair2_low', 'pair2_high', 'pair1']

kf = 2 * np.pi * cp.fft.fftfreq(N, dx)
def keff2_1d():
    return (30 - 32 * cp.cos(kf * dx) + 2 * cp.cos(2 * kf * dx)) / (12 * dx * dx)
ke = keff2_1d(); K2e = ke[:, None, None] + ke[None, :, None] + ke[None, None, :]
K2 = kf[:, None, None] ** 2 + kf[None, :, None] ** 2 + kf[None, None, :] ** 2
Kabs = cp.sqrt(K2)
shell = cp.rint(Kabs * L / (2 * np.pi)).astype(cp.int32)
NSH = 33
shell_c = cp.minimum(shell, NSH).ravel()
shell_cnt = cp.bincount(shell_c, minlength=NSH + 1)
kmaxbin = float(Kabs.max())
lbins = np.geomspace(2 * np.pi / L * 0.99, np.pi / dx * 1.74, 25)
lb = cp.digitize(Kabs.ravel(), cp.asarray(lbins)).astype(cp.int32)   # 0..25
lb_cnt = cp.bincount(lb, minlength=26)

def cellview(X):
    """25-component y-average, shape (5,5,N,N,N) [x,z]"""
    if NY == 1: return X.reshape(5, 5, N, N, N)
    return X.reshape(NY, 5, 5, N, N, N).mean(0)

def relax_neutral(X, iters=3, skip_massless=False):
    """static neutral response: add dY (z-uniform, y-uniform) so that z-mean acceleration vanishes (k!=0)."""
    vB = cp.asarray(vecB)
    for it in range(iters):
        A = cp.zeros_like(X)
        kick_k(grd, blk, (X, A, np.int32(N), np.float64(1.), np.float64(wl), np.int32(rev), np.int32(0)))
        Az = cellview(A).mean(1)                       # (5,N,N,N) x-components
        res = float(cp.sqrt((Az ** 2).mean()))
        Ak = cp.fft.fftn(Az, axes=(1, 2, 3))
        Aj = cp.einsum('xj,xabc->jabc', vB, Ak)
        for jj in range(5):
            den = K2e + evB[jj]
            if evB[jj] == 0:
                den[0, 0, 0] = 1.
                Aj[jj] /= den; Aj[jj, 0, 0, 0] = 0
                if skip_massless: Aj[jj] = 0
            else:
                Aj[jj] /= den
        dY = cp.fft.ifftn(cp.einsum('xj,jabc->xabc', vB, Aj), axes=(1, 2, 3)).real
        Xv = X.reshape(NY, 5, 5, N, N, N)
        Xv += dY[None, :, None]
        print('relax', it, res, flush=True)
        del A, Ak, Aj, dY

def make_ic():
    rng = cp.random.default_rng(a.seed)
    X = cp.ones((C, N, N, N)); P = cp.zeros((C, N, N, N))
    Xv = X.reshape(NY, 5, 5, N, N, N); Pv = P.reshape(NY, 5, 5, N, N, N)
    cz = cp.asarray(np.cos(4 * np.pi * zs / 5)); sz = cp.asarray(np.sin(4 * np.pi * zs / 5)); e2c = cp.asarray(e2)
    def put(psi, psit):
        # X += sqrt2 e2_x Re[psi e^{i 4 pi z/5}]
        for q in range(5):
            for z in range(5):
                Xv[:, q, z] += np.sqrt(2) * e2[q] * (psi.real * float(cz[z]) - psi.imag * float(sz[z]))
                Pv[:, q, z] += np.sqrt(2) * e2[q] * (psit.real * float(cz[z]) - psit.imag * float(sz[z]))
    kind = a.ic.split(':')[0]
    nbar = a.rho0 / m
    if kind=='native':
        d=np.load(a.ic.split(':')[1])
        grid=(cp.arange(N)-N//2)*dx
        r=cp.sqrt(grid[:,None,None]**2+grid[None,:,None]**2+grid[None,None,:]**2)
        w=cp.clip((L/2-r)/(L/2-0.31*L),0,1)
        w=w*w*(3-2*w)
        for q in range(5):
            for z in range(5):
                for key,v in [('X',Xv),('P',Pv)]:
                    dat=d[key][:,q,z]-(key=='X')
                    v[:,q,z]+=w*cp.interp(r.ravel(),cp.asarray(d['r']),cp.asarray(dat)).reshape(r.shape)
        harmonic=cp.cos(4*cp.pi*cp.arange(5)/5)
        A=.4*cp.tensordot(harmonic,Xv[0],axes=(0,1))
        if a.mixed:
            mdata=np.load(a.mixed)
            assert abs(float(mdata['w'])-float(d['w']))<1.e-8
            for q in range(5):
                for y in range(5):
                    for z in range(5):
                        for key,v in [('X',Xv),('P',Pv)]:
                            dat=mdata[key][:,q,y,z]-(key=='X')
                            v[y,q,z]=int(key=='X')+w*cp.interp(r.ravel(),cp.asarray(mdata['r']),cp.asarray(dat)).reshape(r.shape)
        for y in range(5):
            theta=2*np.pi*a.ymode*y/5
            for z in range(5):
                Xv[y,:,z]+=a.perturb*(np.sin(theta) if a.odd else np.cos(theta))*harmonic[z]*A
        del A
        del r,w
        if a.exterior!='cut':
            center=(N//2,)*3
            den=K2e.copy()
            den[0,0,0]=1.
            for it in range(4):
                acc=cp.zeros_like(X)
                kick_k(grd,blk,(X,acc,np.int32(N),np.float64(1.),np.float64(wl),np.int32(rev),np.int32(0)))
                g=acc.mean(0)
                del acc
                ak=cp.fft.fftn(g)
                ak[0,0,0]=0
                delta=cp.fft.ifftn(ak/den).real
                if a.exterior=='center':
                    delta-=delta[center]
                print("exterior",it,float(g.std()),float(delta[center]),float(delta.mean()),flush=True)
                X+=delta[None]
            del den,delta,ak
    elif kind in ('gas', 'cold'):
        wk = cp.sqrt(m * m + K2e)
        if kind == 'gas':
            k0 = m * a.sigv
            ak = cp.sqrt(cp.exp(-K2 / (2 * k0 * k0)) / wk) * (rng.standard_normal((N, N, N)) + 1j * rng.standard_normal((N, N, N)))
        else:
            ak = cp.zeros((N, N, N), dtype=complex); ak[0, 0, 0] = N3
            kc = 0.25
            ak += 1e-3 * N ** 1.5 * (K2 < kc * kc) * (K2 > 0) * (rng.standard_normal((N, N, N)) + 1j * rng.standard_normal((N, N, N)))
        psi = cp.fft.ifftn(ak); psit = cp.fft.ifftn(-1j * wk * ak)
        n0 = float((-(cp.conj(psi) * psit).imag).mean())
        sc = np.sqrt(nbar / n0); psi *= sc; psit *= sc
        put(psi, psit)
    elif kind in ('ball', 'two', 'multi'):
        parts = a.ic.split(':'); d = np.load(parts[1]); om = float(d['w'])
        g = (cp.arange(N) - N // 2) * dx
        cen = [(0., 0., 0.)]
        if kind == 'two':
            s = float(parts[2]) / 2; cen = [(-s, 0, 0), (s, 0, 0)]
        if kind == 'multi':
            nb = int(parts[2]); r_ = np.random.default_rng(a.seed)
            cen = []
            while len(cen) < nb:
                c0 = r_.uniform(-L / 2, L / 2, 3)
                if all(np.linalg.norm((c0 - np.array(c1) + L / 2) % L - L / 2) > float(parts[3]) for c1 in cen): cen.append(tuple(c0))
        for ic_, (cx, cy, cz_) in enumerate(cen):
            gx = (g - cx + L / 2) % L - L / 2; gy = (g - cy + L / 2) % L - L / 2; gz = (g - cz_ + L / 2) % L - L / 2
            r = cp.sqrt(gx[:, None, None] ** 2 + gy[None, :, None] ** 2 + gz[None, None, :] ** 2)
            ph = 0. if ic_ == 0 else float(np.random.default_rng(a.seed + ic_).uniform(0, 2 * np.pi))
            if kind == 'two' and len(parts) > 3: ph = float(parts[3]) * ic_
            taper = cp.clip((L / 2 - r) / (L / 2 - 50.), 0, 1) ** 2
            for q in range(5):
                u = cp.interp(r.ravel(), cp.asarray(d['r']), cp.asarray(d['u'][q])).reshape(N, N, N) * (r < L / 2)
                Y = cp.interp(r.ravel(), cp.asarray(d['r']), cp.asarray(d['Y'][q])).reshape(N, N, N)
                for z in range(5):
                    th = 4 * np.pi * z / 5 - ph
                    Xv[:, q, z] += (Y - 1) * taper + np.sqrt(2) * u * np.cos(th)
                    Pv[:, q, z] += np.sqrt(2) * u * om * np.sin(th)
        nbar = None
    else:
        raise SystemExit('bad ic')
    if kind!='native': relax_neutral(X, 4 if kind in ('gas', 'cold') else 12, skip_massless=bool(a.freeze))
    if a.noise > 0:
        X += a.noise * rng.standard_normal((1, N, N, N)) * 0  # placeholder keeps rng stream simple
        amp = a.noise * (np.sqrt(a.rho0 / m / m) if kind in ('gas', 'cold') else 0.1)
        for c in range(25):
            X.reshape(NY, 25, N, N, N)[:, c] += amp * rng.standard_normal((N, N, N))
        if NY > 1:
            ya = amp if a.ynoise < 0 else a.ynoise * (np.sqrt(a.rho0 / m / m) if kind in ('gas', 'cold') else 0.1)
            for c in range(C):
                X[c] += ya * rng.standard_normal((N, N, N))
    return X, P

# ---------- analysis ----------
def diag(X, P):
    O = cp.empty((5, N, N, N))
    diag_k(grd, blk, (X, P, O, np.int32(N), np.float64(wl), np.int32(rev)))
    # local gradient energy: kernel used -x lap(x)/2 = |grad x|^2/2 - lap(x^2)/4 ; add the total-derivative term back
    S = (X.reshape(C, N, N, N) ** 2).mean(0)
    O[0] += 0.25 * cp.fft.ifftn(-K2e * cp.fft.fftn(S)).real
    return O

def tophat(R):
    x = Kabs * R; x[0, 0, 0] = 1.
    w = 4 * np.pi * R ** 3 * (cp.sin(x) - x * cp.cos(x)) / x ** 3
    w[0, 0, 0] = 4 * np.pi * R ** 3 / 3
    return w / dx ** 3 * dx ** 3
gauss = cp.exp(-K2 * 64 / 2)
TH = {R: tophat(R) for R in (15, 25, 40, 50)}
state = {'nbar': None}

def light(t, X, P, O=None):
    if O is None: O = diag(X, P)
    vol = dx ** 3
    n = O[1] + O[2]
    E = float(O[0].sum()) * vol; N1 = float(O[1].sum()) * vol; N2 = float(O[2].sum()) * vol
    if state['nbar'] is None: state['nbar'] = (N1 + N2) / L ** 3
    Xc = cellview(X); Pc = cellview(P)
    Y0 = float(Xc.mean()); Y0d = float(Pc.mean())
    nk = cp.fft.fftn(n)
    pw = cp.bincount(shell_c, weights=(nk.real ** 2 + nk.imag ** 2).ravel(), minlength=NSH + 1) / shell_cnt / (N3 * float(n.mean())) ** 2
    ns = cp.fft.ifftn(nk * gauss).real
    nm = float(n.mean())
    r = dict(t=round(t, 6), E=E, N1=N1, N2=N2, Y0=Y0, Y0d=Y0d, C2=float((n * n).mean()) / nm ** 2,
             C2s=float((ns * ns).mean()) / nm ** 2, nmax=float(n.max()), nsmax=float(ns.max()), nsmin=float(ns.min()),
             rho2=float(O[3].mean()), yvar=float(O[4].mean()), smin=float(Xc.mean((0, 1)).min()),
             pw=[float(v) for v in pw[1:17].get()])
    return r, O, nk, ns

def full(t, X, P):
    r, O, nk, ns = light(t, X, P)
    vol = dx ** 3; nbar = state['nbar']
    n = O[1] + O[2]
    # spatial entropy of charge
    for cube in (32, 64):
        b = int(round(cube / dx))
        if N % b: continue
        Ni = cp.abs(n.reshape(N // b, b, N // b, b, N // b, b).sum((1, 3, 5)))
        p = Ni / Ni.sum(); p = p[p > 0]
        r['Sc%d' % cube] = float(-(p * cp.log(p)).sum()) - 3 * np.log(N // b)
    # mode occupation
    Xc = cellview(X).reshape(25, N, N, N); Pc = cellview(P).reshape(25, N, N, N)
    Y0 = r['Y0']
    S = np.zeros(5); SB = np.zeros(5); NQ = np.zeros(5); En = np.zeros(5); spec = np.zeros((5, 26)); espec = np.zeros((5, 26))
    Wc = cp.asarray(W / 5.)
    for al in range(25):
        qa = cp.tensordot(Wc[al], Xc, axes=(0, 0)); pa = cp.tensordot(Wc[al], Pc, axes=(0, 0))
        if al == 0: qa = qa - qa.mean()
        qk = cp.fft.fftn(qa); pk = cp.fft.fftn(pa)
        w = cp.sqrt(K2e + mu[al] * Y0 * Y0)
        if al == 0:
            w[0, 0, 0] = 1.
            nk_ = (pk.real ** 2 + pk.imag ** 2) / w
            nk_[0, 0, 0] = nk_[0, 0, 1]
        else:
            nk_ = ((pk.real ** 2 + pk.imag ** 2) + w * w * (qk.real ** 2 + qk.imag ** 2)) / (2 * w)
        nk_ *= vol / N3
        g = grp[al]
        S[g] += float(cp.log(nk_ + 1e-300).sum()); SB[g] += float(((nk_ + 1) * cp.log1p(nk_) - nk_ * cp.log(nk_ + 1e-300)).sum()); NQ[g] += float(nk_.sum()); En[g] += float((w * nk_).sum())
        spec[g] += (cp.bincount(lb, weights=nk_.ravel(), minlength=26) / cp.maximum(lb_cnt, 1)).get()
        espec[g] += cp.bincount(lb, weights=(w * nk_).ravel(), minlength=26).get()
        del qa, pa, qk, pk, w, nk_
    r['S'] = S.tolist(); r['SB'] = SB.tolist(); r['NQ'] = NQ.tolist(); r['Emode'] = En.tolist(); r['spec'] = spec[:, 1:25].tolist(); r['espec'] = espec[:, 1:25].tolist()
    # lumps
    hw = int(round(24 / dx))
    mx = ndi.maximum_filter(ns, size=2 * hw + 1, mode='wrap')
    J = {R: cp.fft.ifftn(nk * TH[R]).real for R in TH}
    ek = cp.fft.fftn(O[0])
    mid=(N//2,)*3
    for radius in (15,40,50,25):
        field=cp.fft.ifftn(ek*TH[radius]).real
        r['Ec'+str(radius)]=float(field[mid])
        r['Em'+str(radius)]=float(field.max())
    E25=field
    r['imax25']=[int(i) for i in np.unravel_index(int(E25.argmax()),E25.shape)]
    del ek
    n2s = cp.fft.ifftn(cp.fft.fftn(O[2]) * gauss).real; r2s = cp.fft.ifftn(cp.fft.fftn(O[3]) * gauss).real
    ssm = cp.fft.ifftn(cp.fft.fftn(cellview(X).mean((0, 1))) * gauss).real
    for thr, key in ((8., 'lumps'),):
        sel = (ns == mx) & (ns > thr * nbar) & (J[25] >= 10)
        idx = cp.argwhere(sel)
        if len(idx) > 4000:
            o = cp.argsort(-ns[sel])[:4000]; idx = idx[o]
        ii = (idx[:, 0], idx[:, 1], idx[:, 2])
        cols = [idx.get() * dx, ns[ii].get(), J[15][ii].get(), J[25][ii].get(), J[40][ii].get(), E25[ii].get(),
                (n2s[ii] / r2s[ii]).get(), ssm[ii].get()]
        r[key] = [[round(float(v), 6) if not isinstance(v, np.ndarray) else None for v in row] for row in []]
        r[key] = [list(map(float, cols[0][q])) + [float(c[q]) for c in cols[1:]] for q in range(len(idx))]
    r['F'] = sum(l[5] for l in r['lumps']) / (nbar * L ** 3) if nbar else 0
    r['nl'] = len(r['lumps'])
    # peaks above 3 nbar regardless of J (for hot gas statistics)
    r['npk3'] = int(((ns == mx) & (ns > 3 * nbar)).sum())
    return r, ns

def main():
    t0 = time.time()
    X, P = make_ic()
    print('ic done', time.time() - t0, 'm', m, flush=True)
    fl = open(a.out + '.light.jsonl', 'w'); ff = open(a.out + '.full.jsonl', 'w')
    json.dump(vars(a), open(a.out + '.args.json', 'w'))
    nsteps = int(round(a.T / dt)); il = max(1, int(round(a.light / dt))); iF = max(1, int(round(a.full / dt)))
    ip = max(1, int(round(a.proj / dt)))
    projs = []; ptimes = []
    kick(X, P, dt / 2)                # P at half step ahead
    stride=int(round(2/dt))
    samples=cp.empty((1+nsteps//stride,125))
    for s in range(nsteps + 1):
        if s%stride==0:
            samples[s//stride]=X[:,N//2,N//2,N//2]
            if s%int(round(1000/dt))==0 or s==nsteps:
                np.save(a.out+'.tmp.npy',samples[:1+s//stride].get())
                os.replace(a.out+'.tmp.npy',a.out+'.npy')
        t = s * dt
        if s % il == 0 or s % iF == 0:
            kick(X, P, -dt / 2)       # synchronize
            if s % iF == 0:
                r, ns = full(t, X, P)
                ff.write(json.dumps(r) + '\n'); ff.flush()
                rl = {k: v for k, v in r.items() if k not in ('lumps', 'spec', 'espec')}
                if s % ip == 0:
                    projs.append(ns.mean(2).astype(cp.float32).get()); ptimes.append(t)
                    np.savez_compressed(a.out + '.proj.npz', t=np.array(ptimes), p=np.array(projs))
                print('t %.1f E %.6f N2 %.6f N1 %.3e Y0 %.5f C2s %.3f nl %d F %.4f Sc %.4f Sm %.1f wall %.0f' % (
                    t, r['E'], r['N2'], r['N1'], r['Y0'], r['C2s'], r['nl'], r['F'], r.get('Sc32', 0), r['S'][0], time.time() - t0), flush=True)
                del ns
            else:
                rl = light(t, X, P)[0]
            fl.write(json.dumps(rl) + '\n'); fl.flush()
            kick(X, P, dt / 2)
            if not np.isfinite(rl['E']): print('NaN stop', flush=True); break
        if s == nsteps: break
        drift(P, dt, X)
        kick(X, P, dt)
    if a.dumpX:
        kick(X, P, -dt / 2)
        cp.save(a.out + '.X.npy', X); cp.save(a.out + '.P.npy', P)
    print('done', time.time() - t0, flush=True)

if __name__ == '__main__':
    main()
