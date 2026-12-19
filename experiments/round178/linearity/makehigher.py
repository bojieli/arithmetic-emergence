from pathlib import Path
s=Path('solver.cpp').read_text().replace('vector<Field> U(N)','vector<Field> W2(N),V2(N),U(N)').replace('vector<R> mu(N)','vector<R> m3(N),p3(N),S3(N),src3(N),mu(N)').replace('vector<Z> W(N)','vector<Z> W4(N),V4(N),W(N)')
s=s.replace('m+=mu[l][j]','m+=mu[l][j]+m3[l][j]').replace('norm(W[l])+2*product(W[l],dW[l])','norm(W[l])+2*product(W[l],dW[l]+W4[l])+norm(dW[l])')
s=s.replace('  // Compute the mean source', '''  for(int l=0;l<N;l++)for(int j=0;j<M;j++){
   double s=gn*(mu[l][j]-lap(mu,l,j)/C);
   S[l][j]=s;
   S3[l][j]=gn*(m3[l][j]-lap(m3,l,j)/C)-.5*s*s*s;
  }
  // Compute the mean source''')
s=s.replace('    S[l][j]=gn*(mu[l][j]-lap(mu,l,j)/C);','')
s=s.replace('    src[l][j]=gamma*.25*gn*k*den;', '''    src[l][j]=gamma*.25*gn*k*den;
    double s=S[l][j],b=0;
    auto term=[&](int m,int i,Z t,double weight){
      double other=S[m][i],q=(s-other)/gn;
      Z t2=t*t;
      double cross=product(U[l][j]-t*U[m][i],dU[l][j]-t*dU[m][i])+product(psi[j]*W[l]-t2*psi[i]*W[m],W2[l][j]-t2*W2[m][i]);
      b+=weight*((s+other)*q+.5*gn*(q*q+cross));
    };
    for(auto a:E[j])term(l,a.j,a.z,1.);
    for(int d:{-1,1,-4,4})term(w(l+d),j,1.,abs(d)==1?.8:.2);
    src3[l][j]=gamma*k*(b-.375*gn*s*s*den);''')
s=s.replace('   Z proj{};', '   Z proj{},proj4{};')
s=s.replace('    proj+=conj(psi[j])*z;', '''    proj+=conj(psi[j])*z;
    Z lc{},corr{};
    auto add=[&](int m,int i,Z t,double weight,bool lap){
      Z diff=W2[l][j]-t*t*W2[m][i];
      if(lap)lc+=diff;
      corr+=weight*((s+S[m][i])*diff+(S3[l][j]+S3[m][i])*(psi[j]*W[l]-t*t*psi[i]*W[m]));
    };
    for(auto a:E[j])add(l,a.j,a.z,1.,true);
    for(int d:{-1,1,-4,4})add(w(l+d),j,1.,abs(d)==1?.8:.2,abs(d)==1);
    proj4+=conj(psi[j])*corr;
    V2[l][j]+=kick*(k*(gamma*z-lc)-h*(2.*W2[l][j]-W2[w(l+5)][j]-W2[w(l-5)][j]));
    p3[l][j]+=kick*(src3[l][j]-lap(src3,l,j)/C-lap(m3,l,j));''')
s=s.replace('   V[l]-=kick*L(W);','   V4[l]+=kick*(gamma*k*proj4/normpsi-L(W4));V[l]-=kick*L(W);')
s=s.replace('   W[l]+=drift*V[l];','   W4[l]+=drift*V4[l];W[l]+=drift*V[l];')
s=s.replace('mu[l][j]+=drift*pi[l][j];','mu[l][j]+=drift*pi[l][j];m3[l][j]+=drift*p3[l][j];W2[l][j]+=drift*V2[l][j];')
Path('higher.cpp').write_text(s)
