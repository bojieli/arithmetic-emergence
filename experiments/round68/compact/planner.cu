__device__ const unsigned char* plan;
static unsigned char* prepare(const int* table){
    vector<unsigned char> blocks(2*50*25*150*150);
    for(int R:{24,36})for(int i=0;i<50;i++)for(int Y=0;Y<5;Y++)for(int Z=0;Z<5;Z++){
        auto base=blocks.data()+((((R==36?50:0)+i)*5+Y)*5+Z)*150*150;
        auto set=[&](int u,int v,int d){
            if(abs(u)>2*R+1||abs(v)>2*R+1||base[(u+74)*150+v+74])exit(33);
            base[(u+74)*150+v+74]=d;
        };
        for(int side:{1,-1}){
            auto raw=[&](int d){return table[i*25+5*((Y+side*d+150)%5)+Z];};
            auto rect=[&](int d,int outer,int A){
                int h=raw(d),dir=(h==2?1:-1);
                for(int t=-A;t<A;t++){
                    set(t*dir,side*d,h);
                    set(-t*dir,side*outer,3-h);
                }
                for(int k=d;k<outer;k++){
                    set(A*dir,side*k,side==1?4:3);
                    set(-A*dir,side*(k+1),side==1?3:4);
                }
            };
            vector<int> rest;int paired=0;
            for(int d=side<0;d<=R;d++){
                int h=raw(d);
                if(h!=1&&h!=2)continue;
                if(d<R&&raw(d+1)==3-h){
                    rect(d,d+1,R+1);paired=1;d++;
                }else rest.push_back(d);
            }
            int rank=0;
            while(!rest.empty()){
                int d=rest.back();rest.pop_back();rank++;
                rect(d,R+rank,R+rank+paired);
            }
        }
        for(int u=-R;u<=R;u++)for(int v=-R;v<=R;v++){
            int h=table[i*25+5*((Y+v+150)%5)+Z];
            if(base[(u+74)*150+v+74]!=(h<=2?h:0))exit(34);
        }
    }
    unsigned char *ptr;
    CK(cudaMalloc(&ptr,blocks.size()));
    CK(cudaMemcpy(ptr,blocks.data(),blocks.size(),cudaMemcpyHostToDevice));
    CK(cudaMemcpyToSymbol(plan,&ptr,sizeof(ptr)));return ptr;
}
__device__ inline int ring(int x[3],Model m,int a,int n,int t,int*stats){
    int b=(a+1)%3,c=(a+2)%3,M=m.M,R=m.core;
    int u=delta(x[a]-m.ctr[a],M),v=delta(x[b]-m.ctr[b],M),w=delta(x[c]-m.ctr[c],M);
    if(abs(w)>R||abs(u)>2*R+1||abs(v)>2*R+1)return 0;
    int code=((R==36?50:0)+(n+2)*10+t)*25+5*(m.ctr[b]%5)+x[c]%5;
    int g=plan[(code*150+u+74)*150+v+74];
    if(g||abs(u)>R||abs(v)>R)return g;
    g=route(n,t,x[b],x[c],M);
    if(g<=2)return 0;
    int y=v,z=w;
    for(int i=0;i<25;i++){
        int h=route(n,t,m.ctr[b]+y,m.ctr[c]+z,M);
        if(h<3){atomicExch(stats+4,1);return 0;}
        if(h<=4)y+=h==3?-1:1;else z+=h==5?-1:1;
        if(abs(y)>R||abs(z)>R)return 0;
        if(y==v&&z==w)return g;
    }
    atomicExch(stats+4,1);return 0;
}
