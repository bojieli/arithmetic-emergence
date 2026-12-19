from pathlib import Path
s=Path('../../round1274/ladder/ladder.cu').read_text()
s=s.replace('int exponent=atoi(argv[5]),energy=atoi(argv[6]);','double strength=atof(argv[5]);int energy=1;')
s=s.replace('6,7,9,10','8,9,10,11,12,13').replace('int mode=h/4','int mode=3').replace('js[h%4]','js[h/4]').replace('pow(10.,-exponent)','strength*1e-6')
s=s.replace('  for(int r=1;r<R-2;r++){','  if(j>1)for(int turn=0;turn<h%4;turn++){double tmp=re;re=-im;im=tmp;}\n  for(int r=1;r<R-2;r++){')
s=s.replace(' for(int t=0;', ''' int steps=lround(T/dt);
 double *trace;
 CK(cudaMalloc(&trace,sizeof(double)*B*steps));
 for(int t=0;''')
s=s.replace('  evolve<<<','  if(t) CK(cudaMemcpyAsync(trace+(t-1)*B,tot,B*sizeof(double),cudaMemcpyDeviceToDevice));\n  evolve<<<')
s=s[:s.index('  if(t>0&&')] + r''' }
 std::vector<double> history(steps*B);
 CK(cudaMemcpy(history.data(),trace,steps*B*sizeof(double),cudaMemcpyDeviceToHost));
 CK(cudaMemcpy(pk,peak,sizeof(pk),cudaMemcpyDeviceToHost));
 for(int h=0;h<B;h+=4){
  double mean=0,alt=0,original=0;
  for(int t=0;t<steps;t++){
   double* z=history.data()+t*B+h;
   for(int j=0;j<4;j++)if(!isfinite(z[j])||init[h+j]!=init[h])return 2;
   double even=z[0]+z[2],odd=z[1]+z[3];
   mean=fmax(mean,fabs(even+odd)*.25);
   alt=fmax(alt,fabs(even-odd)*.25);
   original=fmax(original,fabs(z[0]));
  }
  if(original!=pk[h])return 3;
  printf("%d %.8g %.8g %d %.17g %.17g %.17g\n",N,dt,strength,js[h/4],original/init[h],mean/init[h],alt/init[h]);
 }
}
'''
Path('phase.cu').write_text(s)
