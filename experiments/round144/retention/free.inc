   if(linear){
    for(int w=0;w<W;w++){
     Z x=freeR[w];
     Z force=k*((gap+2)*x-freeR[(w+1)%W]-freeR[(w+W-1)%W])+j*(2.*x-freeR[(w+5)%W]-freeR[(w+W-5)%W]);
     freePast[w]=coef*x-freePast[w]-.04*force;
    }
    freeR.swap(freePast);
    continue;
   }
