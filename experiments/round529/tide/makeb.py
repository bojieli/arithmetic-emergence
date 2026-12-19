src=open('source.cpp').read()
i=src.index('   for(int i=0;i<=lround')
j=src.index('  for(int i=1;i<N;i++)',i)
src=src[:i]+'''   for(int i=lround(60/h);i<=lround(340/h);i++)for(int mode=0;mode<M;mode++){
    float vals[25];for(int j=0;j<25;j++)vals[j]=now[25*M*i+mode*25+j]/(i*h);
    fwrite(vals,4,25,stdout);
   }
  }
'''+src[j:]
open('emit.cpp','w').write(src)
