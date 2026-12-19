from pathlib import Path
for d in ['.','amp']:
 s=(Path(d)/'breath.cpp').read_text()
 start=s.index('    if(s)for')
 end=s.index('    if(s%',start)
 s=s[:start]+'''    if(s){
      for(int c=0;c<C;c++)for(int i=1;i<N;i++){
        p[c][i]+=.5*dt*a[c][i];if(tangent)q[c][i]+=.5*dt*b[c][i];
      }
      auto damp=[&](row *Y){
          row m={};
          for(int c=0;c<C;c++)for(int i=N-int(200/h);i<N;i++)m[i]+=Y[c][i];
          for(int c=0;c<C;c++)for(int i=N-int(200/h);i<N;i++)Y[c][i]+=((D[i]*D[i])-1)*(Y[c][i]-m[i]/C);
      };
      damp(p);if(tangent)damp(q);
    }
    auto bc=[&](row *Y){
      double y0=0,y1=0,y2=0;
      for(int c=0;c<C;c++){
        y0+=Y[c][N]; y1+=Y[c][N-1]; y2+=Y[c][N-2];
        
      }
      double next=(y0-dt*(3*y0-4*y1+y2)/(2*h))/C;
      for(int c=0;c<C;c++){Y[c][N]=next;Y[c][N+1]=(3*y0-3*y1+y2)/C;}
    };
''' +s[end:]
 s=s.replace('D[i]*p[c][i]','p[c][i]').replace('D[i]*q[c][i]','q[c][i]')
 s=s.replace('    for(int c=0;c<C;c++)for(int i=1;i<N;i++){\n       p','    bc(u);if(tangent)bc(v);\n    for(int c=0;c<C;c++)for(int i=1;i<N;i++){\n       p')
 
 (Path(d)/'outgoing.cpp').write_text(s)
