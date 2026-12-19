"""Build probe.cu from the R372 canonical solver core.cu (round392/core, species 1 or 2).

Adds the round413 section 4.6 helicity-2 probe terms and nothing else:

  H = sum_i (1+4 Phi_i) P_i^2/2 + E_G(Q) + sum_a sum_l (w_l/1250000) sum_i (1-Phi_i-Phi_j) (F_i-F_j)^2

Derivation of the dressed mass operator used in the kernel.  With
  E_M = sum_a sum_l (w_l/1250000) sum_i (1 - Phi_i - Phi_{s(i)}) (F_i - F_{s(i)})^2
and s = sigma_a^l a bijection, each undirected link appears once, so

  dE_M/dF_j = sum_l (w_l/625000) sum_{n in 6 nbrs at l} (1 - Phi_j - Phi_n)(F_j - F_n)   ... (*)

At Phi = 0 the inner sum is (6 F_j - sum6_l(F)) and (*) is exactly core.cu's lap(F) (check:
6*78125/625000 = 0.75 = 6/8).  Expanding the Phi terms with sum_l (w_l/625000) sum6_l(g) = 0.75 g_j - lap(g)_j,

  (*) = (1 - Phi_j) lap(F)_j + F_j lap(Phi)_j - lap(Phi F)_j

which needs only two stencil evaluations per step plus one static array lap(Phi).  The force on Q is
X_j * (*) because F is elementwise.  Phi = 0 gives lap(F) through exactly the original instruction sequence,
so the Phi = 0 output is bit for bit identical to R372 (validation gate V1).

New trailing arguments (all optional, defaults reproduce R372 exactly):
  15 A      source strength, Phi -> -A/r far field
  16 D      source offset along +w from the box centre, in sites
  17 rc     softening ball radius (Phi is exactly -A/r outside it)
  18 unif   uniform additive offset added to Phi everywhere
  19 pmode  0 both multipliers, 1 mass term only, 2 kinetic term only
  20 env    1 = uniform envelope and no exterior tail (plane-wave validation mode)
"""
from pathlib import Path
import sys

r = sys.argv[1]
s = Path('core%s.cu' % r).read_text()


def edit(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b, n)


# ---- 1. three-dimensional stencil helpers for Phi (Phi has no counter dependence, so the
#         twisted north step acts trivially on it and lap3 is the same operator as lap)
edit('''__device__ inline double psi(''', '''__device__ inline int idx3(int x,int y,int w,int N){return (x*N+y)*N+w;}
template<int J>__device__ __forceinline__ T sum6_3(const T*q,int x,int y,int w,int N){
 return q[idx3(wrap(x+J,N),y,w,N)]+q[idx3(wrap(x-J,N),y,w,N)]+q[idx3(x,wrap(y+J,N),w,N)]+q[idx3(x,wrap(y-J,N),w,N)]+q[idx3(x,y,wrap(w+J,N),N)]+q[idx3(x,y,wrap(w-J,N),N)];
}
__device__ __forceinline__ T lap3(const T*q,int x,int y,int w,int N,int i){
 return (T(6)*q[i]-(T(73920)*sum6_3<1>(q,x,y,w,N)+T(13860)*sum6_3<4>(q,x,y,w,N)-T(9240)*sum6_3<6>(q,x,y,w,N)-T(2464)*sum6_3<9>(q,x,y,w,N)+T(2016)*sum6_3<11>(q,x,y,w,N)+T(264)*sum6_3<14>(q,x,y,w,N)-T(231)*sum6_3<16>(q,x,y,w,N))/T(78125))/T(8);
}
__global__ void mkphi(T*phi,int N,double A,double D,double rc,double unif){
 long j=(long)blockIdx.x*blockDim.x+threadIdx.x; if(j>=(long)N*N*N)return;
 int x=j/(N*N),y=(j/N)%N,w=j%N;
 double dx=x-N/2,dy=y-N/2,dw=double(w-N/2)-D;
 double rr=sqrt(dx*dx+dy*dy+dw*dw);
 double val=(rr>=rc)?(-A/rr):(-A*(3*rc*rc-rr*rr)/(2*rc*rc*rc));
 phi[j]=T(val+unif);
}
__global__ void mklphi(const T*phi,T*lphi,int N){
 long j=(long)blockIdx.x*blockDim.x+threadIdx.x; if(j>=(long)N*N*N)return;
 int x=j/(N*N),y=(j/N)%N,w=j%N;
 lphi[j]=lap3(phi,x,y,w,N,int(j));
}
__device__ inline double psi(''')

# ---- 2. init: uniform-envelope option and the Phi*F companion array
edit('__global__ void init(T*q,T*p,T*v,T*b,T*qq,T*vv,double*pr,int N,int R,T fac,T amp,int free_mode,int bc,T seed,double K,double ratio){',
     '__global__ void init(T*q,T*p,T*v,T*b,T*qq,T*vv,double*pr,int N,int R,T fac,T amp,int free_mode,int bc,T seed,double K,double ratio,T*vg,T*vvg,const T*phi,T pmf,T pkf,int env,int pfx){')
# pfx = 2: place the packet RE-SOLVED in the background instead of placing the Phi = 0 packet.  For a uniform
# Phi the exact continuum solution is Q(x,t) = Q0(x/alpha, t/tau) with alpha = mu^(-1/2) and tau = (lambda mu)^(-1/2),
# so the bound state of the background is the Phi = 0 profile DILATED by alpha, with its momentum scaled by
# sqrt(mu/lambda).  Dilating is the part a lattice cannot do exactly; it is accurate to O((h/R)^2) for a packet of
# radius R >> h, which is why this is run at three spacings.  pfx = 1 scales the momentum only (exact for the
# kinetic multiplier alone, where alpha = 1); pfx = 0 places the packet unchanged.
edit(''' double rr=sqrt(double(dx*dx+dy*dy+dw*dw)),m=dprof[0];''',
     ''' double rr=sqrt(double(dx*dx+dy*dy+dw*dw)),m=dprof[0];
 if(pfx==2) rr*=sqrt(T(1)-T(2)*pmf*phi[idx3(x,y,w,N)]);''')
edit(''' if(bc==2){double k=fmin(1.,fmax(0.,(rr-(N*.5-R))/R));s*=.5*(1+cos(M_PI*k));}''',
     ''' if(bc==2){double k=fmin(1.,fmax(0.,(rr-(N*.5-R))/R));s*=.5*(1+cos(M_PI*k));}
 if(env){U=1;s=0;}''')
# The Phi = 0 profile stores (Q0, P0) with dQ0/dt = P0.  The equation of motion here is dQ/dt = (1+4Phi) P,
# so placing the profile unchanged gives dQ/dt = (1+4Phi) P0, i.e. a state whose internal velocity is wrong by
# 4Phi.  For a UNIFORM Phi the lattice has an exact symmetry that fixes this: with lambda = 1+4Phi and mu the
# mass multiplier, substituting t = s/sqrt(lambda) and P = Ptilde/sqrt(lambda) turns
#     dQ/dt = lambda P,  dP/dt = -(mu M + G)
# into
#     dQ/ds = Ptilde,    dPtilde/ds = -(mu M + G),
# which is the lambda = 1 system exactly.  Hence omega(lambda, mu) = sqrt(lambda) omega(1, mu) EXACTLY on the
# lattice, for any state, provided the initial momentum is mapped as P -> P0/sqrt(lambda).  Two consequences
# that are then exact lattice identities rather than continuum approximations:
#     Z(kinetic only) = 2 exactly, and  Z(both) = 2 + Z(mass only) exactly.
# pfx = 1 applies the mapping; pfx = 0 keeps the unmapped initial condition (and, with Phi = 0, the factor is
# exactly 1, so the Phi = 0 bit-for-bit identity of gate V1 is preserved either way).
edit(''' q[i]=qq[i]=t;p[i]=m*ratio*qi;v[i]=vv[i]=free_mode?t:t+T(.5)*t*t;
 b[i]=0;''',
     ''' T pfac=pfx?sqrt((pfx==2?(T(1)-T(2)*pmf*phi[idx3(x,y,w,N)]):T(1))/(T(1)+T(4)*pkf*phi[idx3(x,y,w,N)])):T(1);
 q[i]=qq[i]=t;p[i]=m*ratio*qi*pfac;T vn=free_mode?t:t+T(.5)*t*t;v[i]=vv[i]=vn;
 vg[i]=vvg[i]=(pmf*phi[idx3(x,y,w,N)])*vn;
 b[i]=0;''')

# ---- 3. step: the two new site multipliers
edit('template<bool linear,bool save>__global__ void step(const T* __restrict__ q,const T* __restrict__ p,const T* __restrict__ v,T* __restrict__ qq,T* __restrict__ pp,T* __restrict__ vv,T* __restrict__ loss,T* __restrict__ en,int N,T ro,T width,T damp,T dt,int first,int bc){',
     'template<bool linear,bool save>__global__ void step(const T* __restrict__ q,const T* __restrict__ p,const T* __restrict__ v,T* __restrict__ qq,T* __restrict__ pp,T* __restrict__ vv,T* __restrict__ loss,T* __restrict__ en,int N,T ro,T width,T damp,T dt,int first,int bc,const T* __restrict__ vg,T* __restrict__ vvg,const T* __restrict__ phi,const T* __restrict__ lphi,T pmf,T pkf){')
edit(''' T lambda=lap(v,x,y,z,w,N,i);
 Rows G=rows(q,v,i,x,y,w,N);''',
     ''' int p3=idx3(x,y,w,N);T ph=phi[p3],phm=pmf*ph,phk=pkf*ph;
 T lambda=lap(v,x,y,z,w,N,i);
 lambda=(T(1)-phm)*lambda+g*(pmf*lphi[p3])-lap(vg,x,y,z,w,N,i);
 Rows G=rows(q,v,i,x,y,w,N);''')
edit(' T shift=1;', ' T shift=1;T mult=T(1)+T(4)*phk;')
edit(' if(save) en[i]=T(.5)*(pavg*pavg+g*lambda+G.b);',
     ' if(save) en[i]=T(.5)*(pavg*pavg*mult+g*lambda+G.b);')
edit(''' T out=a+dt*pu;
 qq[i]=out;pp[i]=pu;vv[i]=linear?out:out+T(.5)*out*out;''',
     ''' T out=a+dt*(pu*mult);
 T vn=linear?out:out+T(.5)*out*out;
 qq[i]=out;pp[i]=pu;vv[i]=vn;vvg[i]=phm*vn;''')

# ---- 4. main: allocate, build Phi, pass it through
edit(''' auto buf=alloc<Stat>(nb),tmp=alloc<Stat>(2048),ans=alloc<Stat>(1);''',
     ''' auto vg=alloc<T>(n),vvg=alloc<T>(n);
 size_t n3=size_t(N)*N*N;auto phi=alloc<T>(n3),lphi=alloc<T>(n3);
 double Asrc=argc>15?atof(argv[15]):0.,Dsrc=argc>16?atof(argv[16]):0.,rcore=argc>17?atof(argv[17]):24.,unif=argc>18?atof(argv[18]):0.;
 int pmode=argc>19?atoi(argv[19]):0,env=argc>20?atoi(argv[20]):0,pfx=argc>21?atoi(argv[21]):0;
 T pmf=(pmode==2)?T(0):T(1),pkf=(pmode==1)?T(0):T(1);
 {int g3=int((n3+255)/256);mkphi<<<g3,256>>>(phi,N,Asrc,Dsrc,rcore,unif);CK(cudaGetLastError());CK(cudaDeviceSynchronize());
  mklphi<<<g3,256>>>(phi,lphi,N);CK(cudaGetLastError());CK(cudaDeviceSynchronize());}
 auto buf=alloc<Stat>(nb),tmp=alloc<Stat>(2048),ans=alloc<Stat>(1);''')
edit(' init<<<grid,block>>>(q,p,v,b,qq,vv,pr,N,R,1,amp,lin,bc,seed,atof(argv[13]),atof(argv[14]));',
     ' init<<<grid,block>>>(q,p,v,b,qq,vv,pr,N,R,1,amp,lin,bc,seed,atof(argv[13]),atof(argv[14]),vg,vvg,phi,pmf,pkf,env,pfx);')
edit('  #define UPDATE(A,B) step<A,B><<<grid,block>>>(q,p,v,qq,pp,vv,b,e,N,N/2-16,width,damp,dt,k==0,bc)',
     '  #define UPDATE(A,B) step<A,B><<<grid,block>>>(q,p,v,qq,pp,vv,b,e,N,N/2-16,width,damp,dt,k==0,bc,vg,vvg,phi,lphi,pmf,pkf)')
edit('  swap(p,pp);swap(q,qq);swap(v,vv);', '  swap(p,pp);swap(q,qq);swap(v,vv);swap(vg,vvg);')
# allow the small boxes used by the plane-wave validation
edit(' assert(N%10==0&&N<740&&N>40);', ' assert(N%10==0&&N<1100&&N>=40);')

Path('probe%s.cu' % r).write_text(s)
print('wrote probe%s.cu' % r, len(s))
