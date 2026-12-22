// Coordinate-sweep local search over positive integer weights (strict order required: no ties).
// Usage: sw k seconds seed [init weights...]  -> prints improvements "k score : w1..wk"
#include <bits/stdc++.h>
using namespace std; typedef long long L; int k; mt19937_64 rng;
static vector<pair<L,int>> A_,B_;
int ev(const vector<L>&w){ auto&a=A_;auto&b=B_; a.assign(1,{0,0}); for(int i=0;i<k;i++){int m=a.size();b.resize(2*m);int p=0,q=0;for(int t=0;t<2*m;t++){ if(q>=m||(p<m&&a[p].first<a[q].first+w[i]))b[t]=a[p++]; else {b[t]={a[q].first+w[i],a[q].second|1<<i};q++;}} swap(a,b);} 
 int c=0; for(size_t i=0;i+1<a.size();i++){ if(a[i].first==a[i+1].first) return -1; c+=!(a[i].second&a[i+1].second);} return c;}
int main(int c,char**v){k=atoi(v[1]);double T=atof(v[2]);rng.seed(atoll(v[3]));vector<L> w; for(int i=4;i<c;i++)w.push_back(atoll(v[i]));
 auto el=[t0=chrono::steady_clock::now()]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 uniform_real_distribution<double>U(0,1);
 if((int)w.size()!=k){ w.resize(k); for(auto&x:w) x=1000000+rng()%1000000; }
 for(auto&x:w) x=2*x+1; // odd => doubled scale; sums of different parity sets differ... keep strictness check anyway
 int cur=ev(w), best=cur; vector<L> bw=w; double lastimp=0;
 printf("start %d\n",cur); fflush(stdout);
 while(el()<T){
   int i=rng()%k; // candidate values: differences of random subset sums of the other weights
   vector<L> cand; L S=0; for(L x:w)S+=x;
   for(int r=0;r<150;r++){ L a=0,b=0; for(int j=0;j<k;j++) if(j!=i){int z=rng()%3; if(z==1)a+=w[j]; else if(z==2)b+=w[j];} L t=llabs(a-b); if(t<=0)continue; cand.push_back(t+1); cand.push_back(t-1); }
   for(int r=0;r<20;r++){ L t=w[i]+(L)((U(rng)-.5)*w[i]*pow(10,-4*U(rng))); if(t>0) cand.push_back(t|1);}
   int bc=-2; L bt=w[i]; auto x=w;
   for(L t:cand){ if(t<=0) continue; x[i]=t; int e=ev(x); if(e>bc||(e==bc&&U(rng)<.3)){bc=e;bt=t;} }
   double temp=0.6*max(0.0,1-(el()-lastimp)/200.0)+0.05;
   if(bc>=cur || U(rng)<exp((bc-cur)/temp)){ w[i]=bt; cur=bc; }
   if(cur>best){best=cur;bw=w;lastimp=el(); printf("%d %d :",k,best); for(L y:bw)printf(" %lld",y); puts(""); fflush(stdout);}
   if(el()-lastimp>120){ w=bw; cur=best; lastimp=el(); // restart around best with perturbation
     for(int j=0;j<2;j++){int ii=rng()%k; w[ii]=(L)(w[ii]*(1+0.02*(U(rng)-.5)))|1;} cur=ev(w);}
 }
 printf("final %d %d :",k,best); for(L y:bw)printf(" %lld",y); puts("");}
