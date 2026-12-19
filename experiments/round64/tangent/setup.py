from pathlib import Path
s=Path('source.cu').read_text()
# Independent target trajectories use exactly two nonzero rotations.
Path('truth.cu').write_text(s.replace('jphase=0;jphase<5','jphase=1;jphase<=2').replace('jphase?2:0','jphase==1?0:2'))
s=s.replace('double dt,H;', 'double dt,H;const double* base=nullptr;')
s=s.replace('double z=.1*log', '''if(base){
     double a=base[i]*base[i];
     return s+(-1+(a>1e-100?.2:0)+.1*log(fmax(a,1e-100)))*q;
   }
   double z=.1*log''')
s=s.replace('u[5*k+r]=a+d*cos','u[5*k+r]=(eps?0:a)+d*cos')
s=s.split(' for(int t=-age;')[0]+'''
 for(int t=-age;t<=T;t++){
   measure(t,0,ua[0],pa[0]);
   if(t==0){
     extract<<<nb,256>>>(graph,ua[1],mode);
     extract<<<nb,256>>>(graph,pa[1],before);
     apply<<<nb,256>>>(graph,ua[0],mode,ua[1],U,centers+age,8,0,0,1);
     apply<<<nb,256>>>(graph,pa[0],before,pa[1],P,centers+age,8,0,0,1);
   }
   if(t>=0)readtag<<<1,1>>>(graph,ua[1],centers+age+t,&data[age+t].tag);
   if(t<T){
     Graph j=graph;j.base=ua[0];
     update<<<(N+255)/256,256>>>(j,ua[1],pa[1],N);
     update<<<(N+255)/256,256>>>(graph,ua[0],pa[0],N);
     for(int k=0;k<2;k++)std::swap(ua[k],pa[k]);
   }
 }
 CHECK(cudaGetLastError());CHECK(cudaDeviceSynchronize());
 std::vector<Sample> records(frames);
 CHECK(cudaMemcpy(records.data(),data,records.size()*sizeof(Sample),cudaMemcpyDeviceToHost));
 for(int j=0;j<frames;j++){
   Sample r=records[j];
   printf("%.1f %.17g %.17g %.17g %.17g %.17g %.17g\\n",.2*(j-age),.2*r.x,.2*r.w,r.re,r.im,r.tag.x,r.tag.y);
 }
}
'''
Path('spatial.cu').write_text(s)
