 auto read=[&](int n){
  if(n!=1176)return;
  fwrite(&peak,8,1,stdout);
  for(int j=-36;j<=36;j++)fwrite(u[B+j].data(),8,125,stdout);
 };
 nt=atoi(argv[19]);
