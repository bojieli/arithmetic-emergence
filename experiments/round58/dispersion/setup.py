from pathlib import Path
s=Path('base.cu').read_text().replace('argc!=4','argc!=5').replace(' int age=',' int early=atoi(argv[4]);int age=').replace('for(int R:{4,6,8})','for(int R:{4,5,6,8,10})')
s=s.replace(' for(int t=-age;t<=T;t++){',' for(int t=-age;t<=(early?0:T);t++){')
s=s.replace('for(int i=0;i<2;i++)measure(t,i,ua[i],pa[i]);','for(int i=0;i<(early?1:2);i++)measure(t,i,ua[i],pa[i]);')
s=s.replace('if(t<T)for(int j=0;j<2;j++){','if(t<T)for(int j=0;j<(early?1:2);j++){')
s=s.replace(' for(int R:{4,5,6,8,10}){',''' if(early){
  std::vector<Sample> records(age+1);
  CHECK(cudaMemcpy(records.data(),data,records.size()*sizeof(Sample),cudaMemcpyDeviceToHost));
  for(int i=0;i<=age;i++)printf("%.1f %.17g %.17g\\n",.2*i,.2*records[i].x,.2*records[i].w);
  return 0;
 }
 for(int R:{4,5,6,8,10}){''')
Path('clock.cu').write_text(s)
