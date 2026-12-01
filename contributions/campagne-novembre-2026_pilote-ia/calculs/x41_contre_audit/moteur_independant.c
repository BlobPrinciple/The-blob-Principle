/* X-41, contre-audit : moteur independant du secteur 2<->3 sur le tore T3 (ecrit sans reprendre x41_moteur_t3.py).
   Structures : matrice dense des valences d'aretes ; tableau dense triangle -> deux sommets opposes ; liste des triangles et
   liste des aretes pour les tirages ; table de hachage tetraedre -> auteur (numero du 4-simplexe qui l'a pose).
   Tirage : avec probabilite q, 2->3 sur un triangle uniforme ; sinon 3->2 sur une arete uniforme.
   Hastings : 2->3 : r_H = (1-q) N2 / (q (N1+1)) ; 3->2 : r_H = q N1 / ((1-q) N2'), N2' = 2 (N3-1).  Barker : r/(1+r).
   Usage : moteur L mu pas graine alpha b q [controle]
   Sortie : une ligne JSON. Contre-audit, 1er decembre 2026. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>

static int N0, L;
static int *ev;            /* valence d'arete, N0*N0 */
static int *eidx;          /* rang dans la liste des aretes, -1 */
static int *elist; static int N1;   /* paires */
static short *tap;         /* 2 apex par triangle, cle a*N0*N0+b*N0+c (a<b<c) */
static int *tidx; static int *tlist; static int N2;
static int N3;
/* hachage des tetraedres */
#define HB 22
static uint32_t *hk; static int *hv; static uint32_t HM;
static const uint32_t VIDE = 0xffffffffu;

static uint64_t s[4];
static inline uint64_t rotl(const uint64_t x, int k){return (x<<k)|(x>>(64-k));}
static uint64_t nxt(void){const uint64_t r=rotl(s[1]*5,7)*9;const uint64_t t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double unif(void){return (nxt()>>11)*0x1.0p-53;}
static int ri(int n){return (int)(unif()*n);}
static void seed(uint64_t g){uint64_t z=g*0x9E3779B97F4A7C15ull+12345;for(int i=0;i<4;i++){z+=0x9E3779B97F4A7C15ull;uint64_t x=z;x=(x^(x>>30))*0xBF58476D1CE4E5B9ull;x=(x^(x>>27))*0x94D049BB133111EBull;s[i]=x^(x>>31);}}

static void tri3(int *v){int t; if(v[0]>v[1]){t=v[0];v[0]=v[1];v[1]=t;} if(v[1]>v[2]){t=v[1];v[1]=v[2];v[2]=t;} if(v[0]>v[1]){t=v[0];v[0]=v[1];v[1]=t;}}
static void tri4(int *v){for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(v[j]<v[i]){int t=v[i];v[i]=v[j];v[j]=t;}}
static int tkey(int a,int b,int c){int v[3]={a,b,c};tri3(v);return (v[0]*N0+v[1])*N0+v[2];}
static uint32_t qkey(int a,int b,int c,int d){int v[4]={a,b,c,d};tri4(v);return ((uint32_t)((v[0]*N0+v[1])*N0+v[2]))*N0+v[3];}
static uint32_t hsh(uint32_t k){k^=k>>16;k*=0x7feb352d;k^=k>>15;k*=0x846ca68b;k^=k>>16;return k&HM;}
static int hfind(uint32_t k){uint32_t i=hsh(k);while(hk[i]!=VIDE){if(hk[i]==k)return (int)i;i=(i+1)&HM;}return -1;}
static void hput(uint32_t k,int v){uint32_t i=hsh(k);while(hk[i]!=VIDE){if(hk[i]==k){fprintf(stderr,"tet double\n");exit(2);}i=(i+1)&HM;}hk[i]=k;hv[i]=v;}
static int hdel(uint32_t k){int p=hfind(k); if(p<0){fprintf(stderr,"tet absent\n");exit(2);} int val=hv[p]; uint32_t i=(uint32_t)p; hk[i]=VIDE;
  uint32_t j=i; for(;;){ j=(j+1)&HM; if(hk[j]==VIDE)break; uint32_t h=hsh(hk[j]);
    if( (j>i && (h<=i || h>j)) || (j<i && (h<=i && h>j)) ){ hk[i]=hk[j]; hv[i]=hv[j]; hk[j]=VIDE; i=j; } }
  return val;}

static void edge_inc(int a,int b){int k=a*N0+b,k2=b*N0+a; if(ev[k]==0){eidx[k]=eidx[k2]=N1; elist[2*N1]=a<b?a:b; elist[2*N1+1]=a<b?b:a; N1++;} ev[k]++; ev[k2]++;}
static void edge_dec(int a,int b){int k=a*N0+b,k2=b*N0+a; ev[k]--; ev[k2]--; if(ev[k]==0){int i=eidx[k]; N1--; if(i!=N1){int x=elist[2*N1],y=elist[2*N1+1]; elist[2*i]=x; elist[2*i+1]=y; eidx[x*N0+y]=eidx[y*N0+x]=i;} eidx[k]=eidx[k2]=-1;}}
static void tri_add(int a,int b,int c,int apex){int k=tkey(a,b,c); if(tap[2*k]<0 && tap[2*k+1]<0){tidx[k]=N2; tlist[N2++]=k;} if(tap[2*k]<0) tap[2*k]=apex; else if(tap[2*k+1]<0) tap[2*k+1]=apex; else {fprintf(stderr,"triangle a trois apex\n");exit(2);}}
static void tri_rem(int a,int b,int c,int apex){int k=tkey(a,b,c); if(tap[2*k]==apex) tap[2*k]=-1; else if(tap[2*k+1]==apex) tap[2*k+1]=-1; else {fprintf(stderr,"apex absent\n");exit(2);}
  if(tap[2*k]<0 && tap[2*k+1]<0){int i=tidx[k]; N2--; if(i!=N2){int m=tlist[N2]; tlist[i]=m; tidx[m]=i;} tidx[k]=-1;}}
static void tet_add(int a,int b,int c,int d,int auteur){int v[4]={a,b,c,d}; hput(qkey(a,b,c,d),auteur); N3++;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)edge_inc(v[i],v[j]);
  tri_add(b,c,d,a);tri_add(a,c,d,b);tri_add(a,b,d,c);tri_add(a,b,c,d);}
static int tet_rem(int a,int b,int c,int d){int v[4]={a,b,c,d}; int au=hdel(qkey(a,b,c,d)); N3--;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)edge_dec(v[i],v[j]);
  tri_rem(b,c,d,a);tri_rem(a,c,d,b);tri_rem(a,b,d,c);tri_rem(a,b,c,d); return au;}

static int idx3(int x,int y,int z){x=((x%L)+L)%L;y=((y%L)+L)%L;z=((z%L)+L)%L;return x+L*(y+L*z);}

/* controle : recompute tout depuis la table des tetraedres */
static int controle(char *buf){
  int *e2=calloc((size_t)N0*N0,sizeof(int)); int nt=0; int bad=0;
  int *tv=calloc(N0,sizeof(int)), *triv=calloc(N0,sizeof(int)), *edv=calloc(N0,sizeof(int)); long *gauss=calloc(N0,sizeof(long));
  for(uint32_t i=0;i<=HM;i++) if(hk[i]!=VIDE){ uint32_t k=hk[i]; int v[4]; v[3]=k%N0; k/=N0; v[2]=k%N0; k/=N0; v[1]=k%N0; v[0]=k/N0; nt++;
    for(int a=0;a<4;a++){tv[v[a]]++; for(int b=a+1;b<4;b++){e2[v[a]*N0+v[b]]++; e2[v[b]*N0+v[a]]++;}}
    for(int o=0;o<4;o++){int f[3],m=0; for(int a=0;a<4;a++) if(a!=o) f[m++]=v[a]; int tk=(f[0]*N0+f[1])*N0+f[2]; if(tap[2*tk]!=v[o] && tap[2*tk+1]!=v[o]) bad|=1;}}
  int ne=0, valmin=1000; for(int a=0;a<N0;a++)for(int b=a+1;b<N0;b++){ if(e2[a*N0+b]!=ev[a*N0+b]) bad|=2; if(e2[a*N0+b]){ne++; if(e2[a*N0+b]<valmin)valmin=e2[a*N0+b]; edv[a]++;edv[b]++; gauss[a]+=6-e2[a*N0+b]; gauss[b]+=6-e2[a*N0+b];}}
  int ntri=0; for(int i=0;i<N2;i++){int k=tlist[i]; if(tap[2*k]<0||tap[2*k+1]<0) bad|=4; ntri++; int c=k%N0, b=(k/N0)%N0, a=k/N0/N0; triv[a]++;triv[b]++;triv[c]++;
    /* les deux apex doivent former des tetraedres presents */
    if(hfind(qkey(a,b,c,tap[2*k]))<0 || hfind(qkey(a,b,c,tap[2*k+1]))<0) bad|=8; if(tap[2*k]==tap[2*k+1]) bad|=16;}
  int sph=1, g12=1; for(int v=0;v<N0;v++){ if(edv[v]-triv[v]+tv[v]!=2) sph=0; if(gauss[v]!=12) g12=0; }
  if(ne!=N1||nt!=N3||ntri!=N2) bad|=32;
  int euler=N0-ne+ntri-nt;
  sprintf(buf,"{\"euler\":%d,\"N1\":%d,\"N2\":%d,\"N3\":%d,\"N2_egal_2N3\":%s,\"valence_min\":%d,\"liens_euler_2\":%s,\"somme_charges_12\":%s,\"incoherences\":%d}",
    euler,ne,ntri,nt,ntri==2*nt?"true":"false",valmin,sph?"true":"false",g12?"true":"false",bad);
  free(e2);free(tv);free(triv);free(edv);free(gauss);
  return euler==0 && bad==0 && sph && g12 && ntri==2*nt && valmin>=3;
}

#define NV 4096
int main(int argc,char**argv){
  if(argc<8){fprintf(stderr,"usage\n");return 1;}
  L=atoi(argv[1]); double mu=atof(argv[2]); long pas=atol(argv[3]); uint64_t g=strtoull(argv[4],0,10); double alpha=atof(argv[5]), b=atof(argv[6]), q=atof(argv[7]);
  int ctrl_every = argc>8 ? atoi(argv[8]) : 0;
  N0=L*L*L; seed(g);
  double DST=2*M_PI/acos(1.0/3.0);
  ev=calloc((size_t)N0*N0,sizeof(int)); eidx=malloc(sizeof(int)*N0*N0); for(int i=0;i<N0*N0;i++)eidx[i]=-1;
  elist=malloc(sizeof(int)*N0*N0); size_t NT=(size_t)N0*N0*N0; tap=malloc(sizeof(short)*2*NT); for(size_t i=0;i<2*NT;i++)tap[i]=-1;
  tidx=malloc(sizeof(int)*NT); tlist=malloc(sizeof(int)*NT);
  HM=(1u<<HB)-1; hk=malloc(sizeof(uint32_t)*(HM+1)); hv=malloc(sizeof(int)*(HM+1)); for(uint32_t i=0;i<=HM;i++)hk[i]=VIDE;
  /* Kuhn : 6 tetraedres par cube, chemins monotones du coin (x,y,z) au coin oppose */
  int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++)for(int p=0;p<6;p++){int c[3]={x,y,z}; int v[4]; v[0]=idx3(c[0],c[1],c[2]);
      for(int k=0;k<3;k++){c[perm[p][k]]++; v[k+1]=idx3(c[0],c[1],c[2]);} tet_add(v[0],v[1],v[2],v[3],-1);}
  char cb[512]; int ok0=controle(cb); char cdep[512]; strcpy(cdep,cb);
  if(!ok0){printf("{\"erreur\":\"depart\",\"controle\":%s}\n",cb);return 3;}
  /* mesures */
  static long cree[NV], detr[NV]; long acc23=0,acc32=0,ref23=0,ref32_val=0,ref32_tri=0,prop23=0,prop32=0;
  long n4=0; int *ouv=malloc(sizeof(int)*(pas+2)); long *ne=malloc(sizeof(long)*(pas+2)); long nouv=0; long *del=malloc(sizeof(long)*(pas+2)); long nf=0;
  double s3=0,s1=0; long nh=0; double qs[4]={0}; long qc[4]={0}; long ctrl_fail=0, nctrl=0;
  long demi=pas/2;
  double lr23=log((1-q)/q);
  for(long st=1; st<=pas; st++){
    int m = st>demi;
    if(unif()<q){ /* 2->3 */
      prop23++;
      int k=tlist[ri(N2)]; int c=k%N0, bb=(k/N0)%N0, a=k/N0/N0; int d=tap[2*k], e=tap[2*k+1];
      if(ev[d*N0+e]>0){ref23++;}
      else{
        int eq[3][2]={{a,bb},{a,c},{bb,c}}; int ap[2]={d,e}; int f[3]={a,bb,c};
        double dS=mu;
        if(alpha!=0||b!=0){
          for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
          for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
          dS+= -alpha*log(4.0) + b*(3-DST)*(3-DST);
        }
        double r=exp(-dS + lr23 + log((double)N2/(N1+1)));
        if(unif()< r/(1+r)){
          if(m){ for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; if(n<NV)detr[n]++;} for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; if(n<NV)cree[n]++;} }
          n4++; acc23++;
          int au1=tet_rem(a,bb,c,d), au2=tet_rem(a,bb,c,e); int au[2]={au1,au2};
          for(int i=0;i<2;i++) if(au[i]>=0){ if(--ouv[au[i]]==0){nouv--; del[nf++]=st-ne[au[i]];} }
          tet_add(d,e,a,bb,(int)n4); tet_add(d,e,bb,c,(int)n4); tet_add(d,e,a,c,(int)n4); ouv[n4]=3; ne[n4]=st; nouv++;
        }
      }
    } else { /* 3->2 */
      prop32++;
      int i0=ri(N1); int d=elist[2*i0], e=elist[2*i0+1];
      if(ev[d*N0+e]!=3){ref32_val++;}
      else{
        int f[3],m3=0; for(int x=0;x<N0 && m3<3;x++){ if(x==d||x==e) continue; if(ev[d*N0+x]>0 && ev[e*N0+x]>0){int k=tkey(d,e,x); if(tap[2*k]>=0||tap[2*k+1]>=0) f[m3++]=x;}}
        if(m3!=3){fprintf(stderr,"lien d'arete de valence 3 incomplet\n");return 4;}
        int k=tkey(f[0],f[1],f[2]);
        if(tap[2*k]>=0||tap[2*k+1]>=0){ref32_tri++;}
        else{
          int a=f[0],bb=f[1],c=f[2]; int eq[3][2]={{a,bb},{a,c},{bb,c}}; int ap[2]={d,e};
          double dS=-mu;
          if(alpha!=0||b!=0){
            for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
            for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
            dS+= alpha*log(4.0) - b*(3-DST)*(3-DST);
          }
          double r=exp(-dS - lr23 + log((double)N1/(2.0*(N3-1))));
          if(unif()< r/(1+r)){
            if(m){ for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; if(n<NV)cree[n]++;} for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; if(n<NV)detr[n]++;} }
            n4++; acc32++;
            int au[3]; au[0]=tet_rem(d,e,a,bb); au[1]=tet_rem(d,e,bb,c); au[2]=tet_rem(d,e,a,c);
            for(int i=0;i<3;i++) if(au[i]>=0){ if(--ouv[au[i]]==0){nouv--; del[nf++]=st-ne[au[i]];} }
            tet_add(a,bb,c,d,(int)n4); tet_add(a,bb,c,e,(int)n4); ouv[n4]=2; ne[n4]=st; nouv++;
          }
        }
      }
    }
    if(st%1000==0){ int qq=(int)((4*(st-1))/pas); if(qq>3)qq=3; qs[qq]+=N3; qc[qq]++; if(m){s3+=N3; s1+=N1; nh++;} }
    if(ctrl_every && st%ctrl_every==0){ nctrl++; if(!controle(cb)) ctrl_fail++; }
  }
  int okf=controle(cb);
  /* mediane des delais */
  int cmp(const void*x,const void*y){long a=*(const long*)x,b2=*(const long*)y;return (a>b2)-(a<b2);}
  qsort(del,nf,sizeof(long),cmp);
  /* n_c bilan */
  double nc=-1; int nmax=0; for(int n=0;n<NV;n++) if(cree[n]||detr[n]) nmax=n;
  for(int n=3;n<nmax;n++){ if(cree[n]+detr[n]==0||cree[n+1]+detr[n+1]==0) continue; double B0=(double)(cree[n]-detr[n])/(cree[n]+detr[n]), B1=(double)(cree[n+1]-detr[n+1])/(cree[n+1]+detr[n+1]);
    if(B0>0 && B1<=0){nc=n+B0/(B0-B1);break;} }
  printf("{\"L\":%d,\"mu\":%g,\"alpha\":%g,\"b\":%g,\"q\":%g,\"graine\":%llu,\"pas\":%ld,\"acceptes\":%ld,\"acceptes_23\":%ld,\"acceptes_32\":%ld,\"refus_23_arete_existe\":%ld,\"refus_32_valence\":%ld,\"refus_32_triangle\":%ld,\"propositions_23\":%ld,\"propositions_32\":%ld,",
    L,mu,alpha,b,q,(unsigned long long)g,pas,n4,acc23,acc32,ref23,ref32_val,ref32_tri,prop23,prop32);
  printf("\"ouverts\":%ld,\"fermes\":%ld,\"part_fermes\":%.5f,\"delai_median\":%ld,\"N3_final\":%d,\"N1_final\":%d,\"N3_moyen\":%.2f,\"N1_moyen\":%.2f,\"aretes_par_sommet\":%.3f,\"valence_moyenne\":%.4f,\"rho\":%.4f,\"n_c\":%.4f,",
    nouv,nf,(double)nf/n4,nf?del[nf/2]:-1,N3,N1,s3/nh,s1/nh,s1/nh/N0,6*s3/s1,(s1/nh)/(N0*(N0-1)/2.0),nc);
  printf("\"N3_quarts\":[%.1f,%.1f,%.1f,%.1f],\"plus_un\":{",qs[0]/qc[0],qs[1]/qc[1],qs[2]/qc[2],qs[3]/qc[3]);
  int first=1; for(int n=0;n<NV;n++) if(cree[n]){printf("%s\"%d\":%ld",first?"":",",n,cree[n]);first=0;} printf("},\"moins_un\":{"); first=1;
  for(int n=0;n<NV;n++) if(detr[n]){printf("%s\"%d\":%ld",first?"":",",n,detr[n]);first=0;}
  printf("},\"controle_depart\":%s,\"controle_final\":%s,\"variete_fermee_finale\":%s,\"controles_intermediaires\":%ld,\"controles_echoues\":%ld}\n",cdep,cb,okf?"true":"false",nctrl,ctrl_fail);
  return 0;
}
