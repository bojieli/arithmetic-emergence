function abs(x){return x<0?-x:x}
NR==FNR{n=FNR;nf[n]=NF;for(j=1;j<=NF;j++)v[n,j]=$j;next}
{
 if(nf[FNR]!=NF||$1!=v[FNR,1])exit 1
 for(j=2;j<=NF;j++){
   if(tolower($j)~/nan|inf/)exit 2
   if($1=="F"&&j==13)continue
   tol=($1=="E"?1e-7:1e-11)
   if(abs($j-v[FNR,j])>tol+1e-6*abs(v[FNR,j]))exit 3
 }
}
END{if(FNR!=n||NR!=n*2||n<14)exit 4}
