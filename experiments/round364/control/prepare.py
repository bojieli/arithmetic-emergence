from pathlib import Path
path=Path('../exterior')
s=(path/'build.py').read_text().replace('n=int(L*','mode=sys.argv[7];beta=float(sys.argv[8])\nn=int(L*')
s=s.replace(' X=D(x)', ''' if mode!='twist':E=np.exp(2j*np.pi*r*(mode=='constant')/5)*np.ones(5)
 X=beta*D(x)''').replace('diag=6+', 'diag=6*beta+').replace('-2*D(z)', '-2*beta*D(z)').replace('diag[:,None]-2*(', 'diag[:,None]-2*beta*(')
s=s.replace('b=np.sqrt(a[:,j])','b=np.sqrt(np.maximum(a[:,j],0))').replace("np.column_stack",'''if mode=='gapless':
 # Remove the strictly zero mode. Also remove it in matched gapped controls.
 assert np.sum(b<1e-7)==1
keep=(m!=0).any(1)
if mode!='twist':
 exact=T(p[:,0])+T(p[:,1])+T(p[:,2])+beta*(6-2*(D(p[:,0])+D(p[:,1])*np.exp(2j*np.pi*(mode=='constant')/5)+D(p[:,2])).real)
 assert abs(exact-b*b).max()<1e-12
r=0
assert abs(matrix(p).sum(axis=2)[:,0].real-(beta*(6-2*D(p).real.sum(1))+T(p).sum(1))).max()<1e-12
A[~keep]=0; A/=np.linalg.norm(A)
m,b,A,Z=m[keep],b[keep],A[keep],Z[keep]
np.column_stack''')
Path('build.py').write_text(s)
s=(path/'kernel.cpp').read_text().replace('double sym(double p){return 2.08-2*(.12*cos(4*p)+.96*cos(p)-.08*cos(6*p)+.04*cos(5*p));}', '''double beta0;
double sym(double p){return beta0*(2-2*(.12*cos(4*p)+.96*cos(p)-.08*cos(6*p)))+.08*(1-cos(5*p));}''').replace(' double L=atof',' beta0=atof(argv[7]);double L=atof')
assert 'double beta0;' in s
Path('kernel.cpp').write_text(s)
