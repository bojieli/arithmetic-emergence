from pathlib import Path
s=Path('../../round1270/refine/refine.cu').read_text()
s=s.replace('T+700','T+1100').replace('int divs[4]={1,2,64,128};','int divs[4]={1,2,1,2}; double width=atof(argv[5]);')
s=s.replace('double A=.009208151015845567/divs[h];','double A=.009208151015845567/divs[h]*(h<2?1.:pow(70./width,1.5));').replace('/4900.','/(width*width)')
s=s.replace('  evolve<<<grid,128>>>(a,b,g,K,R,dt,t==0,1./(dr*dr));std::swap(a,b);','').replace('if(t>0&&(t%lround(100/dt)==0||t==lround(T/dt)))','if(t%lround(5/dt)==0)')
s=s[:s.index('   for(int h=0;h<B;h++){if') if '   for(int h=0;h<B;h++){if' in s else s.index('   for(int h=0;h<B;h++){\n    if(!isfinite')] + r'''   CK(cudaMemcpy(x.data(),a,bytes,cudaMemcpyDeviceToHost));
   for(int h=0;h<B;h++){
    double total=0,extra=0,upper=0,top=0,maxamp=0;
    std::vector<double> accum(R);
    for(int r=1;r<R-2;r++){
     double local=0;
     for(int j=1;j<=K;j++){
      Z z=x[h*L+r*(K+1)+j]; double y=z.x*z.x+z.y*z.y;
      local+=y;if(j>1)extra+=y;if(j>K/2)upper+=y;if(j==K)top+=y;
     }
     maxamp=fmax(maxamp,2*sqrt(local)/r);
     total+=local;accum[r]=total;
    }
    if(!(total>0)||!isfinite(total)||!isfinite(pk[h]))return 2;
    int i=1;while(accum[i]<total*.5)i++;
    double radius=dr*(i-.5+(total*.5-accum[i-1])/(accum[i]-accum[i-1]));
    printf("%d %d %.8g %.8g %.8g %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",N,int(round(t*dt)),dt,dr,width,h,pk[h]/init[h],signed_total[h]/init[h],maxamp,radius,extra/total,upper/total,top/total,total*dr*dr*dr);
   }
   fflush(stdout);
  }
  evolve<<<grid,128>>>(a,b,g,K,R,dt,t==0,1./(dr*dr));std::swap(a,b);
 }
}
'''
Path('focus.cu').write_text(s)
