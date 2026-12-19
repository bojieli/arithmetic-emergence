extern "C" void residual(int nt,int delta,int stride,double factor,int*D,double*b,double*g,double*x,double*v,double*wt,double*dd,double*R,double*J,int n){
    for(int a=0;a<nt;a++)for(int k=delta;k<12500;k+=stride){
        int row=(a/n)*(12500/stride)+k/stride;
        double *grad=J+20*row;
        double *y=x+a*12500,*u=v+a*12500;
        double f=.75*y[k]*y[k],ds=0,dg=0;
        for(int l=0;l<42;l++){
            int j=D[k*48+l];
            f-=b[l]*y[j]*y[j];
            grad[j/625]+=wt[a]*y[k]*b[l]*y[j]*u[j];
        }
        for(int l=0;l<6;l++){
            int j=D[k*48+42+l];
            ds+=g[l]*(y[k]-y[j]);
            dg+=g[l];
            grad[j/625]+=wt[a]*factor*g[l]*u[j];
        }
        R[row]+=(.5*y[k]*f+factor*ds)*wt[a]+dd[a]*y[k];
        grad[k/625]-=(wt[a]*(.5*f+.75*y[k]*y[k]+factor*dg)+dd[a])*u[k];
    }
}
