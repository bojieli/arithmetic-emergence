from pathlib import Path
s=Path('../../round1002/restore/adj.cpp').read_text()
s=s.replace('obs(6*N','obs(1*N').replace('pulls[6]','pulls[1]').replace('j<6','j<1').replace('q[l+i]=-x[l+i]','q[l+i]=n?-x[l+i]:dt*x[l+i]')
s=s[:s.index('                B[j][n]+=')] + '''
            }
        }
    }
    // Transpose of the imposed displacement H/(2r) and velocity b/(2r).
    auto &o=pulls[0];
    for(auto p:{&o.x,&o.q})for(int i=0;i<L;i++){
        double v=0;
        if(i>0&&i<L-2)for(int k=0;k<N;k++)v+=(*p)[k*L+i]/(2.*i);
        fwrite(&v,8,1,stdout);
    }
}
'''
s=s.replace('B[j][n+1]+=y[k];','').replace('o.z[i]-=fac*G[l+i]*X[i];','').replace('graph(F,base);','').replace('for(int i=0;i<N*L;i++)G[i]=.5*mass[i]+(1.+F[i])*base[i];','')
Path('adj.cpp').write_text(s)
