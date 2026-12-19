from pathlib import Path
s=Path('../../round1267/scale/scale.cu').read_text().replace('[102]','[160]')
s=s.replace('__global__ void torque','__device__ double power_s[302];\n__global__ void torque')
s=s.replace('j-k,K,inv);','j-k,K,inv)*power_s[abs(k)+abs(j-k)-j];',1)
s=s.replace('p+conjz(q)','p+conjz(q)*power_s[n-2*j]')
s=s.replace('j-k,K,inv)+conjz(l)*get(a+i-j,j+k,K,inv);','j-k,K,inv)*power_s[k+abs(j-k)-j]+conjz(l)*get(a+i-j,j+k,K,inv)*power_s[j+k>K?n-2*j:2*k];')
s=s.replace('isfinite(t)?','isfinite(t)&&isfinite(peak[h])?')
s=s[:s.index('seed=atoi')] + '''B=4,L=R*(K+1);double dt=atof(argv[3]),scale=atof(argv[4]);
 if(N>301||N%2==0)return 1;
 double m[160]={},ps[302]={1};
 for(int j=1;j<=N;j++)ps[j]=ps[j-1]*scale;
 CK(cudaMemcpyToSymbol(power_s,ps,sizeof(ps)));
 for(int j=1;j<=K;j++)m[j]=(5-sqrt(5.))/16*pow(sin(M_PI*j/N)/sin(M_PI/N),2);
 CK(cudaMemcpyToSymbol(lam,m,sizeof(m)));
 std::vector<Z> x(B*L),v(B*L);double init[4]={},pk[4];
 for(int h=0;h<B;h++){
  double A=.009208151015845567/(32<<h);
  for(int r=1;r<R-2;r++){
   int i=h*L+r*(K+1)+1;double f=A*.5*r*exp(-.5*r*r/4900.);
   x[i]={f/scale,0};v[i]={0,-(f/scale)*sqrt(m[1])};init[h]+=sqrt(m[1])*f*f;
  }
 }
''' + s[s.index(' Z *a,*b'):]
s=s[:s.index('if(!isfinite(pk')] + '''if(!isfinite(pk[h])||pk[h]<=0)return 2;
    printf("%d %d %.8g %.8g %d %.17g %.17g\\n",N,T,dt,scale,32<<h,pk[h],log10(pk[h]/init[h])+N*log10(scale));}fflush(stdout);
  }
 }
}
'''
Path('large.cu').write_text(s)
