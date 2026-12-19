from pathlib import Path
root=Path('..')
t=(root/'free.cpp').read_text().replace('vector<Z> line(T*n)','vector<Z> line(T*n),pline(T*n)').replace('line[idx*n+a]+=coef*f;', 'line[idx*n+a]+=coef*f;pline[idx*n+a]+=coef*p;')
a=t.index('    cout<<tick')
t=t[:a]+'''    if(time<26.999||time>42.001)continue;
    cout<<"L "<<tick;
    int r=round(4.5/h);
    for(int a=-r;a<=r;a++){
       Z y{},v{};
       for(int i=0;i<n;i++){Z z=polar(1.,q[i]*h*a);y+=line[j*n+i]*z;v+=pline[j*n+i]*z;}
       cout<<" "<<real(y)<<" "<<imag(y)<<" "<<real(v)<<" "<<imag(v);
    }
    cout<<"\\n";
  }
}
'''
Path('local.cpp').write_text(t)
t=(root/'clock.cu').read_text()
a=t.index('__global__ void signal')
t=t[:a]+'''__global__ void screen(Config r,const Z*u,const Z*p,const Z*S,Z*out,double g,double gp){
 int a=blockIdx.x*256+threadIdx.x,m=r.m;if(a>=m)return;
 Z U{},P{};
 for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){
   int i=(a*m+(y+m)%m)*m+(x+m)%m;
   auto z=obs(r,i,u,p,S,g,gp);
   U=U+(y?chi:1.)*z.u;P=P+(y?chi:1.)*z.p;
 }
 double w=1./(5*(1+4*chi*chi));
 out[2*a]=w*U;out[2*a+1]=w*P;
}
'''+t[a:]
t=t.replace('int mid=a==0?', 'int mid=cp<0?(a+cp+m)%m:a==0?')
t=t.replace('cudaMalloc(x,16ULL*m)','cudaMalloc(x,32ULL*m)').replace('hw(m),sig(m)','hw(m),sig(m),det(2*m)')
a=t.index('    printf("\\n");fflush(stdout);')
b=a+len('    printf("\\n");fflush(stdout);')
t=t[:b]+'''
    if(time>26.999&&time<42.001){
       int reach=lround(4.5/h),range=lround(4/h),D=2*range+1;
       screen<<<(m+255)/256,256>>>(r,u,p,S,sensor,g,gp);
       OK(cudaMemcpy(det.data(),sensor,32ULL*m,cudaMemcpyDeviceToHost));
       if(D*nball>nb*m||D>m)exit(12);
       ball<<<dim3(nball,D),256>>>(r,u,p,S,part,g,gp,centers,-range);
       sumrows<<<D,256>>>(part,out,nball);
       OK(cudaMemcpy(rows.data(),out,sizeof(Row)*D,cudaMemcpyDeviceToHost));
       printf("L %d",t);
       for(int a=-reach;a<=reach;a++){
           Z y=det[2*((a+m)%m)],v=det[2*((a+m)%m)+1];
           printf(" %.17g %.17g %.17g %.17g",y.x,y.y,v.x,v.y);
       }
       for(int a=0;a<D;a++)printf(" %.17g %.17g",rows[a].y[0]/total.y[0],rows[a].y[1]/total.y[1]);
       printf("\\n");
    }
'''+t[b:]
Path('clock.cu').write_text(t)
t=(root/'submit.py').read_text().replace('from settings import *','import sys\nfrom pathlib import Path\nsys.path.insert(0,str(Path("..").resolve()))\nfrom settings import *').replace('/tmp/moving209.','/tmp/local209.')
Path('send.py').write_text(t)
