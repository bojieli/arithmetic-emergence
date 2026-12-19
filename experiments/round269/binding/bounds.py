from solve import *
def test(row):
 e=1/row['n'];r=row['r'];p=row['p']
 w,v,H,c=coeff(r,e,p);m,_,R,_=coeff(r,e,[0,0,0])
 beta=hypot(*v)/c;gamma=1/sqrt(1-beta**2)
 T=deform(unit(v),gamma)
 def relative(M):
  return spectrum(matrix(lambda i,j:M[i][j]/sqrt(R[i][i]*R[j][j])))[0]
 # Reconstruct the normalized on-shell vertex from the original stress.
 P=mode(r,0,e,mul(p,.2*e))
 S=kernel(r,0,e,P,mul(P,-1))[0]
 scale=[1,c,c,c];sig=[1,-1,-1,-1]
 X=[[x/S[0][0]/scale[i]/scale[j]for j,x in enumerate(y)]for i,y in enumerate(S)]
 contraction=2*sum(sig[i]*sig[j]*x*x for i,y in enumerate(X)for j,x in enumerate(y))-sum(sig[i]*X[i][i]for i in range(4))**2
 # Each inverse kinetic form gives an extremal bound under isotropic dilation.
 out={}
 for name,b,Q in [('tensor',gamma*(w/m)**2*(1-beta**2)**2,mm(mm(T,H),T)),('instant',(w/m)**2*(1-beta**2)**2,H),('energy',gamma*(w/m)**2,mm(mm(T,H),T))]:
  d=relative(Q)
  low=gamma*b*b/max(d);high=gamma*b*b/min(d)
  assert low-1e-9<=row[name]['binding']<=high+1e-9
  out[name]=[low,high]
 return dict(r=r,n=row['n'],v0=row['v0'],axis=row['axis'],kernel_error=abs(contraction*gamma**4-1),**out)
z=[test(x)for x in json.load(open('results.json'))]
for n in (8,32,128,512):
 a=[x for x in z if x['n']==n]
 print(n,max(x['kernel_error']for x in a),min(x['tensor'][0]for x in a),max(x['tensor'][1]for x in a))
for v in (.4,.8,.9):
 a=[x for x in z if x['n']==512 and x['v0']==v]
 print(v,[(l,min(x[l][0]for x in a),max(x[l][1]for x in a))for l in ['tensor','instant','energy']])
Path('bounds.json').write_text(json.dumps(z,indent=1))
