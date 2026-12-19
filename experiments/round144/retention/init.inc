  R kern(161);kern[80]=1;
  for(int pass=0;pass<16;pass++){
   R tmp(161);
   for(int i=0;i<161;i++)for(int l=max(i-5,0);l<=min(i+5,160);l++)tmp[i]+=kern[l]/11;
   kern.swap(tmp);
  }
  bool linear=argc>5;
  U freeR(W),freePast(W),light(W);
  for(int w=0;w<W;w++){
   light[w]=root(W/2-w);
   if(linear)for(int m=0;m<25;m++){
    freeR[w]+=u[25*w+m].r*conj(psi[m])/zeta;
    freePast[w]+=past[25*w+m].r*conj(psi[m])/zeta;
   }
  }
