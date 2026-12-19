from pathlib import Path
s=Path('trace.cpp').read_text()
i=s.index(' for(int a=0;a<num;a++){\n  double wave')
tail=s[i:]
s=s[:i].replace('int num=atoi(argv[5]);','int num=1;')
s=s.replace('double wave=a?(a+1)*.05:0','double wave=0')
rest=s+''' cout<<setprecision(17);
 for(int n=0;n<T;n++)for(int z=0;z<N;z++){
  Z u=A[0][z]*S[n*N+z];
  Z j=z?conj(A[0][z])*A[0][z-1]*J[n*N+z]:Z{};
  cout<<n<<" "<<q(z)<<" "<<u.real()<<" "<<u.imag()<<" "<<j.real()<<" "<<j.imag()<<"\\n";
 }
}
'''
Path('rest.cpp').write_text(rest)
s=s.replace('double wave=0','double wave=atof(argv[5])').replace('Z U=X[i]*X[j]*Z(re,im);','Z U=X[i]*X[j]*Z(re,im)*A[0][z];')
Path('launch.cpp').write_text(s+''' cout<<setprecision(17);
 for(int n=0;n<T;n++){
  Z mom{},sig{},cont{};
  for(int z=1;z<N;z++)mom+=J[n*N+z];
  double pos=arg(mom)*L/(2*pi),j=floor(pos/dt),f=pos/dt-j;
  for(int z=0;z<N;z++){
    sig+=S[n*N+z]*polar(1.,j*dt*q(z))*((1-f)+polar(f,dt*q(z)));
    cont+=S[n*N+z]*polar(1.,pos*q(z));
  }
  cout<<n<<" "<<pos<<" "<<arg(sig)<<" "<<arg(cont)<<" "<<abs(sig)<<"\\n";
 }
}
''')
