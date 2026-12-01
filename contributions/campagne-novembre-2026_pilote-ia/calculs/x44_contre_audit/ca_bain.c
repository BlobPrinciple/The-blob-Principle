/* X-44, contre-audit : noyau du bain recode de zero a partir de la lecture ecrite (section 3 du scelle), sans reprendre x44_bain.c.
   Etat : aretes (valence, bain) indexees par paire a<b ; triangles (deux apex) indexes par triplet a<b<c ; pas de table de tetraedres.
   Action S = mu N3 + Somme_e f(n_e), f(n) = -alpha log(1+n) + b (n - d*)^2 pour une arete presente.
   2->3 : triangle uniforme ; 3->2 : arete uniforme ; type a pile ou face ; Hastings N2/(N1+1) et N1/(N2-2) ; Barker.
   Bain : B_e = W[e]*sc. Depot DEP (arete creee) et DEP/3 (aretes de la face) a chaque 2->3 accepte.
   Biais (ajoute au log du rapport) : +lam*moyenne(B face) (2->3) ; s32*lam*B_e (3->2), s32 = -1 lecture, +1 variante d'essai.
   3->2 accepte : bain de l'arete retiree reparti en tiers sur la face (redis=1) ou detruit (redis=0).
   Decroissance : mode 0 paliers (B*=DEC tous les 1000 pas) ; mode 1 B*=DEC^(1/1000) par pas ; mode 2 B*=DEC^(64/(1000 N0)) par pas.
   Generateur : PCG32 (different du noyau audite).
   Usage : ca_bain L mu lam mode redis pas rodage cadence graine [s32] [DEP] [DEC] [alpha] [b]
   Sortie : une ligne JSON, avec erreurs par moyennes de 16 blocs. Contre-auditeur, 1er decembre 2026. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

static int L,N0; static long NN;
static int *val; static double *W; static int *epos; static int *eA,*eB; static int N1=0;
static int *apx; static int *tpos; static long *tl; static int N2=0; static int N3=0;
static uint64_t st_,inc_;
static uint32_t pcg(void){uint64_t o=st_; st_=o*6364136223846793005ULL+inc_; uint32_t x=(uint32_t)(((o>>18)^o)>>27); uint32_t r=o>>59; return (x>>r)|(x<<((-r)&31));}
static double U(void){ return ((((uint64_t)pcg())<<21) ^ (uint64_t)(pcg()>>11)) * (1.0/9007199254740992.0); }
static int RI(int n){ return (int)(U()*n); }

static inline long PE(int a,int b){ return a<b ? (long)a*N0+b : (long)b*N0+a; }
static inline long PT(int a,int b,int c){ int t; if(a>b){t=a;a=b;b=t;} if(b>c){t=b;b=c;c=t;} if(a>b){t=a;a=b;b=t;} return ((long)a*N0+b)*N0+c; }
static void einc(int a,int b){ long p=PE(a,b); if(val[p]++==0){ epos[p]=N1; eA[N1]=a; eB[N1]=b; N1++; if(W[p]!=0.0){fprintf(stderr,"bain perime\n");exit(5);} } }
static void edec(int a,int b){ long p=PE(a,b); if(--val[p]==0){ int i=epos[p]; N1--; if(i!=N1){ eA[i]=eA[N1]; eB[i]=eB[N1]; epos[PE(eA[i],eB[i])]=i; } epos[p]=-1; if(W[p]!=0.0){fprintf(stderr,"bain non vide sur arete disparue\n");exit(5);} } }
static void tadd(int a,int b,int c,int x){ long k=PT(a,b,c); if(apx[2*k]<0&&apx[2*k+1]<0){ tpos[k]=N2; tl[N2++]=k; apx[2*k]=x; } else if(apx[2*k]<0) apx[2*k]=x; else if(apx[2*k+1]<0) apx[2*k+1]=x; else {fprintf(stderr,"3 apex\n");exit(5);} }
static void trem(int a,int b,int c,int x){ long k=PT(a,b,c); if(apx[2*k]==x) apx[2*k]=-1; else if(apx[2*k+1]==x) apx[2*k+1]=-1; else {fprintf(stderr,"apex?\n");exit(5);}
  if(apx[2*k]<0&&apx[2*k+1]<0){ int i=tpos[k]; N2--; if(i!=N2){ tl[i]=tl[N2]; tpos[tl[i]]=i; } } }
static void addtet(int a,int b,int c,int d){ int v[4]={a,b,c,d}; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++) einc(v[i],v[j]);
  tadd(b,c,d,a); tadd(a,c,d,b); tadd(a,b,d,c); tadd(a,b,c,d); N3++; }
static void deltet(int a,int b,int c,int d){ int v[4]={a,b,c,d}; for(int i=0;i<4;i++)for(int j=i+1;j<4;j++) edec(v[i],v[j]);
  trem(b,c,d,a); trem(a,c,d,b); trem(a,b,d,c); trem(a,b,c,d); N3--; }
static int tri_present(int a,int b,int c){ long k=PT(a,b,c); return apx[2*k]>=0||apx[2*k+1]>=0; }
static double alpha=0.4, bb=0.05, DS;
static inline double f(int n){ return n>0 ? -alpha*log(1.0+n)+bb*(n-DS)*(n-DS) : 0.0; }
static inline double df(int n,int m){ return f(m)-f(n); }
static int site(int x,int y,int z){ x=(x%L+L)%L; y=(y%L+L)%L; z=(z%L+L)%L; return x+L*y+L*L*z; }

int main(int argc,char**argv){
  if(argc<10){fprintf(stderr,"usage\n");return 1;}
  L=atoi(argv[1]); double mu=atof(argv[2]), lam=atof(argv[3]); int mode=atoi(argv[4]), redis=atoi(argv[5]);
  long pas=atol(argv[6]), rod=atol(argv[7]), cad=atol(argv[8]); uint64_t g=strtoull(argv[9],0,10);
  double s32 = argc>10 ? atof(argv[10]) : -1.0; double DEP = argc>11 ? atof(argv[11]) : 1.0; double DEC = argc>12 ? atof(argv[12]) : 0.9;
  if(argc>13) alpha=atof(argv[13]); if(argc>14) bb=atof(argv[14]);
  DS=2*M_PI/acos(1.0/3.0); N0=L*L*L; NN=(long)N0*N0;
  st_=0; inc_=(g<<1)|1u; pcg(); st_+=0x853c49e6748fea9bULL ^ (g*0x9E3779B97F4A7C15ULL); pcg();
  val=calloc(NN,sizeof(int)); W=calloc(NN,sizeof(double)); epos=malloc(NN*sizeof(int)); eA=malloc(NN*sizeof(int)); eB=malloc(NN*sizeof(int));
  long NT=NN*N0; apx=malloc(2*NT*sizeof(int)); for(long i=0;i<2*NT;i++) apx[i]=-1; tpos=malloc(NT*sizeof(int)); tl=malloc(NT*sizeof(long));
  /* depart : six tetraedres de Kuhn par cube, chemins monotones de (x,y,z) a (x+1,y+1,z+1) */
  int ord[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int z=0;z<L;z++)for(int y=0;y<L;y++)for(int x=0;x<L;x++)for(int p=0;p<6;p++){ int c[3]={x,y,z}, v[4]; v[0]=site(c[0],c[1],c[2]);
    for(int k=0;k<3;k++){ c[ord[p][k]]++; v[k+1]=site(c[0],c[1],c[2]); } addtet(v[0],v[1],v[2],v[3]); }
  if(N3!=6*N0||N2!=2*N3||N1!=N0+N3){fprintf(stderr,"depart faux %d %d %d\n",N1,N2,N3);return 2;}
  double sc=1.0, Ws=0.0;
  double dstep = mode==1 ? pow(DEC,1.0/1000.0) : mode==2 ? pow(DEC,64.0/(1000.0*N0)) : 1.0;
  long nm=(pas-rod)/cad; double *sN3=malloc(nm*sizeof(double)),*sN1=malloc(nm*sizeof(double)),*sB=malloc(nm*sizeof(double)),*sT=malloc(nm*sizeof(double)); long k=0;
  long a23=0,a32=0,ad23=0,ad32=0,pr23=0,pr32=0,npm=0; long ba[16]={0}; long bpas[16]={0};
  for(long t=1;t<=pas;t++){
    int mes = t>rod; int acc=0;
    if(U()<0.5){ if(mes) pr23++;
      long kt=tl[RI(N2)]; int c=kt%N0, b=(kt/N0)%N0, a=kt/((long)N0*N0); int d=apx[2*kt], e=apx[2*kt+1];
      if(val[PE(d,e)]==0){ if(mes) ad23++;
        double dS=mu; int fa[3][2]={{a,b},{a,c},{b,c}}; int fv[3]={a,b,c};
        for(int i=0;i<3;i++){ int n=val[PE(fa[i][0],fa[i][1])]; dS+=df(n,n-1); }
        for(int i=0;i<3;i++){ int n=val[PE(d,fv[i])]; dS+=df(n,n+1); n=val[PE(e,fv[i])]; dS+=df(n,n+1); }
        dS+=df(0,3);
        double bias = lam*sc*(W[PE(a,b)]+W[PE(a,c)]+W[PE(b,c)])/3.0;
        double lr = -dS + bias + log((double)N2/(double)(N1+1));
        if(U() < 1.0/(1.0+exp(-lr))){
          deltet(a,b,c,d); deltet(a,b,c,e); addtet(d,e,a,b); addtet(d,e,a,c); addtet(d,e,b,c);
          W[PE(d,e)]+=DEP/sc; for(int i=0;i<3;i++) W[PE(fa[i][0],fa[i][1])]+=DEP/(3.0*sc); Ws+=2.0*DEP/sc;
          if(mes) a23++; acc=1; }
      }
    } else { if(mes) pr32++;
      int i0=RI(N1); int d=eA[i0], e=eB[i0];
      if(val[PE(d,e)]==3){
        int lk[3], m=0; for(int x=0;x<N0&&m<4;x++){ if(x==d||x==e) continue; if(val[PE(d,x)]&&val[PE(e,x)]&&tri_present(d,e,x)) { if(m<3) lk[m]=x; m++; } }
        if(m!=3){fprintf(stderr,"lien %d\n",m);return 4;}
        int a=lk[0],b=lk[1],c=lk[2];
        if(!tri_present(a,b,c)){ if(mes) ad32++;
          double dS=-mu; int fa[3][2]={{a,b},{a,c},{b,c}};
          for(int i=0;i<3;i++){ int n=val[PE(fa[i][0],fa[i][1])]; dS+=df(n,n+1); }
          for(int i=0;i<3;i++){ int n=val[PE(d,lk[i])]; dS+=df(n,n-1); n=val[PE(e,lk[i])]; dS+=df(n,n-1); }
          dS+=df(3,0);
          long pde=PE(d,e); double bias = s32*lam*sc*W[pde];
          double lr = -dS + bias + log((double)N1/(double)(N2-2));
          if(U() < 1.0/(1.0+exp(-lr))){
            double v=W[pde]; W[pde]=0.0;
            if(redis){ for(int i=0;i<3;i++) W[PE(fa[i][0],fa[i][1])]+=v/3.0; } else Ws-=v;
            deltet(d,e,a,b); deltet(d,e,a,c); deltet(d,e,b,c); addtet(a,b,c,d); addtet(a,b,c,e);
            if(mes) a32++; acc=1; }
        }
      }
    }
    if(mode==0){ if(t%1000==0) sc*=DEC; } else sc*=dstep;
    if((t&65535)==0){ for(int i=0;i<N1;i++) W[PE(eA[i],eB[i])]*=sc; Ws*=sc; sc=1.0; }
    if(mes){ int bl=(int)(((t-rod-1)*16)/(pas-rod)); ba[bl]+=acc; bpas[bl]++; npm++;
      if((t-rod)%cad==0 && k<nm){ sN3[k]=N3; sN1[k]=N1; sB[k]=Ws*sc/N1; sT[k]=Ws*sc; k++; } }
  }
  /* controle final : bain recompte, invariants */
  double Wr=0; for(int i=0;i<N1;i++) Wr+=W[PE(eA[i],eB[i])]; long nz=0; for(long p=0;p<NN;p++) if(val[p]==0 && W[p]!=0) nz++;
  int ok = (N2==2*N3) && (N1==N0+N3) && nz==0 && fabs(Wr-Ws)<=1e-6*fabs(Ws)+1e-9;
  double *arr[4]={sN3,sN1,sB,sT}; double mo[4],er[4];
  for(int q=0;q<4;q++){ double bm[16]={0}; long bc[16]={0}; double s=0; for(long i=0;i<k;i++){ s+=arr[q][i]; int bl=(int)((i*16)/k); bm[bl]+=arr[q][i]; bc[bl]++; }
    mo[q]=s/k; double v=0; for(int j=0;j<16;j++){ bm[j]/=bc[j]; v+=(bm[j]-mo[q])*(bm[j]-mo[q]); } er[q]=sqrt(v/15.0/16.0); }
  double acc=(double)(a23+a32)/npm, ve=0; for(int j=0;j<16;j++){ double x=(double)ba[j]/bpas[j]-acc; ve+=x*x; } double eacc=sqrt(ve/15.0/16.0);
  double Kd = mode==0 ? 1000.0*(DEC/(1.0-DEC)+0.5) : 1.0/(1.0-dstep);
  printf("{\"L\":%d,\"mu\":%g,\"lambda\":%g,\"mode\":%d,\"redis\":%d,\"s32\":%g,\"DEP\":%g,\"DEC\":%g,\"graine\":%llu,\"pas\":%ld,\"rodage\":%ld,\"cadence\":%ld,\"mesures\":%ld,",
    L,mu,lam,mode,redis,s32,DEP,DEC,(unsigned long long)g,pas,rod,cad,k);
  printf("\"N3\":%.3f,\"err_N3\":%.3f,\"N1_sur_N0\":%.4f,\"err_N1_sur_N0\":%.4f,\"bain_par_arete\":%.5f,\"err_bain\":%.5f,\"bain_total\":%.3f,\"err_bain_total\":%.3f,",
    mo[0],er[0],mo[1]/N0,er[1]/N0,mo[2],er[2],mo[3],er[3]);
  printf("\"acceptation\":%.5f,\"err_acc\":%.5f,\"a23\":%.6f,\"a32\":%.6f,\"bilan_2DEPaK\":%.3f,\"admissibles_par_pas\":%.5f,\"adm23_sur_prop23\":%.5f,\"adm32_sur_prop32\":%.5f,\"acc_par_admissible\":%.5f,\"invariants_ok\":%s,\"N3_final\":%d}\n",
    acc,eacc,(double)a23/npm,(double)a32/npm,2.0*DEP*((double)a23/npm)*Kd,(double)(ad23+ad32)/npm,(double)ad23/pr23,(double)ad32/pr32,(double)(a23+a32)/(ad23+ad32),ok?"true":"false",N3);
  return 0;
}
