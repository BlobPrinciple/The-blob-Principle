/* X-46 : le coureur du tome V343, rejoue par un programme du pilote avec les conventions retrouvees
   (relecture/COUREUR_V343_CONVENTIONS_RETROUVEES_2026-12-01.md). Ce n'est pas le source de l'auteur : c'est le noyau de x45_bain.c
   (meme texte, sans le bain), avec le comptage du paroxysme tel que le coureur du tome le fait.
     - action mu*N3 - alpha*somme log(1+n_e) + b*somme (n_e - d*)^2, alpha = 0.4 et b = 0.05 par defaut ; tirage 2->3 / 3->2 a parts egales,
       triangle uniforme, arete uniforme ; acceptation logistique avec les facteurs de proposition ;
     - le premier cinquieme du tour n'est pas compte ; ensuite, tous les 50 pas, chaque arete est ajoutee a l'exposition de sa classe de valence ;
     - a chaque mouvement accepte, chaque arete dont la valence change de +1 (resp. -1) est comptee "creee" (resp. "detruite") dans la classe
       de sa valence d'avant le mouvement ; l'arete de valence 3 qui disparait est comptee a part ;
     - n_c : premiere classe q >= 3, d'exposition >= 2000 ainsi que q+1, ou le rapport detruit/cree passe de < 1 a >= 1 ;
       interpolation lineaire dans ce rapport : n_c = q + (1 - r_q)/(r_{q+1} - r_q).
   Usage : x46_coureur L mu pas graine [alpha b]
   Sortie : une ligne JSON. Pilote IA, 1er decembre 2026. */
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

int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage : x46_coureur L mu pas graine [alpha b]\n");return 1;}
  L=atoi(argv[1]); double mu=atof(argv[2]); long pas=atol(argv[3]); uint64_t g=strtoull(argv[4],0,10);
  double alpha = argc>6 ? atof(argv[5]) : 0.4, b = argc>6 ? atof(argv[6]) : 0.05;
  if(L<3||L>6||pas<10){fprintf(stderr,"arguments (L de 3 a 6 : la cle des tetraedres tient sur 32 bits jusqu'a L = 6)\n");return 1;}
  N0=L*L*L; seed(g);
  double DST=2*M_PI/acos(1.0/3.0);
  ev=calloc((size_t)N0*N0,sizeof(int)); eidx=malloc(sizeof(int)*N0*N0); for(int i=0;i<N0*N0;i++)eidx[i]=-1;
  elist=malloc(sizeof(int)*N0*N0); size_t NT=(size_t)N0*N0*N0; tap=malloc(sizeof(short)*2*NT); for(size_t i=0;i<2*NT;i++)tap[i]=-1;
  tidx=malloc(sizeof(int)*NT); tlist=malloc(sizeof(int)*NT);
  HM=(1u<<HB)-1; hk=malloc(sizeof(uint32_t)*(HM+1)); hv=malloc(sizeof(int)*(HM+1)); for(uint32_t i=0;i<=HM;i++)hk[i]=VIDE;
  int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++)for(int p=0;p<6;p++){int c[3]={x,y,z}; int v[4]; v[0]=idx3(c[0],c[1],c[2]);
      for(int k=0;k<3;k++){c[perm[p][k]]++; v[k+1]=idx3(c[0],c[1],c[2]);} tet_add(v[0],v[1],v[2],v[3],-1);}
  char cb[512]; int ok0=controle(cb); char cdep[512]; strcpy(cdep,cb);
  if(!ok0){printf("{\"erreur\":\"depart\",\"controle\":%s}\n",cb);return 3;}
  double expo[40]={0}, cree[40]={0}, detr[40]={0}; long disp3=0, acc23=0, acc32=0, acc23f=0, acc32f=0, releves=0; double sN3=0, sN1=0;
  const long debut=pas/5;
  for(long st=1; st<=pas; st++){
    int m = st>debut;
    if(m && st%50==0){ for(int i=0;i<N1;i++){int q=ev[elist[2*i]*N0+elist[2*i+1]]; if(q<40) expo[q]+=1.0;} releves++; sN3+=N3; sN1+=N1; }
    if(unif()<0.5){ /* 2->3 */
      int k=tlist[ri(N2)]; int c=k%N0, bb=(k/N0)%N0, a=k/N0/N0; int d=tap[2*k], e=tap[2*k+1];
      if(ev[d*N0+e]==0){
        int eq[3][2]={{a,bb},{a,c},{bb,c}}; int ap[2]={d,e}; int f[3]={a,bb,c};
        double dS=mu;
        for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
        for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
        dS+= -alpha*log(4.0) + b*(3-DST)*(3-DST);
        double r=exp(-dS + log((double)N2/(N1+1)));
        if(unif()< r/(1+r)){
          if(m){ for(int i=0;i<3;i++){int q=ev[eq[i][0]*N0+eq[i][1]]; if(q<40) detr[q]+=1.0;}
                 for(int i=0;i<2;i++)for(int j=0;j<3;j++){int q=ev[ap[i]*N0+f[j]]; if(q<40) cree[q]+=1.0;} acc23f++; }
          tet_rem(a,bb,c,d); tet_rem(a,bb,c,e);
          tet_add(d,e,a,bb,0); tet_add(d,e,bb,c,0); tet_add(d,e,a,c,0);
          acc23++;
        }
      }
    } else { /* 3->2 */
      int i0=ri(N1); int d=elist[2*i0], e=elist[2*i0+1];
      if(ev[d*N0+e]==3){
        int f[3],m3=0; for(int x=0;x<N0 && m3<3;x++){ if(x==d||x==e) continue; if(ev[d*N0+x]>0 && ev[e*N0+x]>0){int k=tkey(d,e,x); if(tap[2*k]>=0||tap[2*k+1]>=0) f[m3++]=x;}}
        if(m3!=3){fprintf(stderr,"lien d'arete de valence 3 incomplet\n");return 4;}
        int k=tkey(f[0],f[1],f[2]);
        if(!(tap[2*k]>=0||tap[2*k+1]>=0)){
          int a=f[0],bb=f[1],c=f[2]; int eq[3][2]={{a,bb},{a,c},{bb,c}}; int ap[2]={d,e};
          double dS=-mu;
          for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
          for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
          dS+= alpha*log(4.0) - b*(3-DST)*(3-DST);
          double r=exp(-dS + log((double)N1/(2.0*(N3-1))));
          if(unif()< r/(1+r)){
            if(m){ disp3++; for(int i=0;i<3;i++){int q=ev[eq[i][0]*N0+eq[i][1]]; if(q<40) cree[q]+=1.0;}
                   for(int i=0;i<2;i++)for(int j=0;j<3;j++){int q=ev[ap[i]*N0+f[j]]; if(q<40) detr[q]+=1.0;} acc32f++; }
            tet_rem(d,e,a,bb); tet_rem(d,e,bb,c); tet_rem(d,e,a,c);
            tet_add(a,bb,c,d,0); tet_add(a,bb,c,e,0);
            acc32++;
          }
        }
      }
    }
  }
  int okf=controle(cb);
  double nc=-1; int qc=-1;
  for(int q=3;q<20;q++){ if(expo[q]<2000||expo[q+1]<2000) continue;
    double r1=cree[q]>0 ? detr[q]/cree[q] : 0, r2=cree[q+1]>0 ? detr[q+1]/cree[q+1] : 0;
    if(r1<1 && r2>=1){ nc=q+(1.0-r1)/(r2-r1); qc=q; break; } }
  printf("{\"L\":%d,\"N0\":%d,\"mu\":%g,\"alpha\":%g,\"b\":%g,\"graine\":%llu,\"pas\":%ld,\"debut_du_comptage\":%ld,\"releves\":%ld,\"n_c\":%.5f,\"classe_de_l_inversion\":%d,",
    L,N0,mu,alpha,b,(unsigned long long)g,pas,debut,releves,nc,qc);
  printf("\"rapports_detruit_sur_cree\":["); for(int q=3;q<13;q++){ printf("%s%.5f",q>3?",":"",cree[q]>0?detr[q]/cree[q]:0.0);} printf("],");
  printf("\"expositions\":["); for(int q=3;q<13;q++){ printf("%s%.0f",q>3?",":"",expo[q]);} printf("],");
  printf("\"crees\":["); for(int q=3;q<13;q++){ printf("%s%.0f",q>3?",":"",cree[q]);} printf("],");
  printf("\"detruits\":["); for(int q=3;q<13;q++){ printf("%s%.0f",q>3?",":"",detr[q]);} printf("],");
  printf("\"disparitions_a_valence_3\":%ld,\"N3_moyen\":%.3f,\"N1_moyen\":%.3f,\"valence_moyenne\":%.5f,\"acceptes_23\":%ld,\"acceptes_32\":%ld,\"acceptes_23_comptes\":%ld,\"acceptes_32_comptes\":%ld,",
    disp3, releves?sN3/releves:-1.0, releves?sN1/releves:-1.0, releves?6*sN3/sN1:-1.0, acc23, acc32, acc23f, acc32f);
  printf("\"N3_final\":%d,\"N1_final\":%d,\"controle_depart\":%s,\"controle_final\":%s,\"variete_fermee_finale\":%s}\n",N3,N1,cdep,cb,okf?"true":"false");
  return 0;
}
