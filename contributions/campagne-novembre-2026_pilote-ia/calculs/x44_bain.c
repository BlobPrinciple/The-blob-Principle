/* X-44 : le noyau du BAIN de l'auteur (master V346, tome V344, section 5, et addendum a V344), lecture du pilote.
   Socle : les structures et le controle de variete du moteur independant de X-41 (x41_contre_audit/moteur_independant.c),
   repris tels quels (lignes 8 a 79). Seule la boucle principale est nouvelle.
   Noyau sans bain : secteur 2<->3 sur le tore T3, N0 = L^3 fixe, action mu N3 - alpha Somme log(1+n_e) + b Somme (n_e - d*)^2,
   tirage a parts egales (2->3 sur un triangle uniforme, 3->2 sur une arete uniforme), Hastings, acceptation de Barker r/(1+r).
   Bain (lecture) : un champ B_e par arete.
     - a chaque 2->3 accepte : depot DEP sur l'arete creee, DEP/3 sur chacune des trois aretes de la face ;
     - biais : le logarithme du rapport d'acceptation recoit +lambda * (moyenne de B sur les trois aretes de la face) pour un 2->3,
       et -lambda * B_e pour un 3->2 sur l'arete e ;
     - a chaque 3->2 accepte, le bain de l'arete qui disparait est reparti en tiers sur les trois aretes de la face qui la remplace
       (redis = 1), ou detruit (redis = 0, bras temoin) ;
     - decroissance : mode 0, par paliers : B *= DEC tous les 1000 pas (noyau d'origine de V344) ;
                      mode 1, continue par pas : B *= DEC^(1/1000) a chaque pas (correction de l'addendum) ;
                      mode 2, continue par balayage : B *= DEC^(1/(1000 N0/64)) a chaque pas (variante du pilote : meme demi-vie
                      en balayages qu'a L = 4, ou un balayage vaut 64 pas). Ce mode n'est pas ecrit par l'auteur.
   A lambda = 0 le bain est depose mais n'agit pas : la chaine est celle du moteur independant de X-41 (meme graine, memes tirages).
   Depart chaud facultatif : pas_chauffe pas sans bain a mu_chauffe, avant le pas 1.
   Usage : x44_bain L mu pas graine alpha b lambda DEP DEC mode redis cadence rodage geo [mu_chauffe pas_chauffe]
     cadence : pas entre deux mesures ; rodage : pas ecartes avant la premiere mesure ; geo : une distance moyenne toutes les geo mesures (0 : aucune)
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

#define NV 4096
static inline int KE(int a,int b){return a<b ? a*N0+b : b*N0+a;}
/* distance moyenne entre sommets dans le graphe des aretes (toutes les paires, parcours en largeur) */
static double distance_moyenne(void){
  static int *dist=NULL,*file=NULL; if(!dist){dist=malloc(sizeof(int)*N0);file=malloc(sizeof(int)*N0);}
  double tot=0; long np=0;
  for(int s0=0;s0<N0;s0++){ for(int i=0;i<N0;i++)dist[i]=-1; int h=0,t=0; dist[s0]=0; file[t++]=s0;
    while(h<t){int u=file[h++]; const int *row=ev+(size_t)u*N0; for(int v=0;v<N0;v++) if(row[v]>0 && dist[v]<0){dist[v]=dist[u]+1; file[t++]=v;} }
    for(int i=0;i<N0;i++) if(i!=s0){ if(dist[i]<0) return -1; tot+=dist[i]; np++; } }
  return tot/np;
}
int main(int argc,char**argv){
  if(argc<15){fprintf(stderr,"usage : x44_bain L mu pas graine alpha b lambda DEP DEC mode redis cadence rodage geo [mu_chauffe pas_chauffe]\n");return 1;}
  L=atoi(argv[1]); double mu=atof(argv[2]); long pas=atol(argv[3]); uint64_t g=strtoull(argv[4],0,10);
  double alpha=atof(argv[5]), b=atof(argv[6]), lam=atof(argv[7]), DEP=atof(argv[8]), DEC=atof(argv[9]);
  int mode=atoi(argv[10]), redis=atoi(argv[11]); long cad=atol(argv[12]), rod=atol(argv[13]); int geo=atoi(argv[14]);
  double muc = argc>16 ? atof(argv[15]) : 0; long pc = argc>16 ? atol(argv[16]) : 0;
  if(cad<1||rod<0||rod>=pas||mode<0||mode>2){fprintf(stderr,"arguments\n");return 1;}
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
  double *Bt=calloc((size_t)N0*N0,sizeof(double)); double sc=1.0, St=0.0;   /* B_e = Bt[e]*sc ; bain total = St*sc */
  double dstep = mode==1 ? pow(DEC,1.0/1000.0) : (mode==2 ? pow(DEC,1.0/(1000.0*N0/64.0)) : 1.0);
  long attendu=(pas-rod)/cad; float *ser=malloc(sizeof(float)*(attendu+2)); long ns=0;
  double sN3=0,sN1=0,sB=0,sT=0,sD=0,sDa=0,sDb=0,detruit=0; long nD=0,nDa=0,nDb=0,acc23=0,acc32=0,pasm=0,N3ch=-1;
  for(long st=1-pc; st<=pas; st++){
    double mu_c = st<=0 ? muc : mu, lam_c = st<=0 ? 0.0 : lam; int m = st>rod;
    if(st==1) N3ch=N3;
    if(unif()<0.5){ /* 2->3 */
      int k=tlist[ri(N2)]; int c=k%N0, bb=(k/N0)%N0, a=k/N0/N0; int d=tap[2*k], e=tap[2*k+1];
      if(ev[d*N0+e]==0){
        int eq[3][2]={{a,bb},{a,c},{bb,c}}; int ap[2]={d,e}; int f[3]={a,bb,c};
        double dS=mu_c;
        if(alpha!=0||b!=0){
          for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
          for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
          dS+= -alpha*log(4.0) + b*(3-DST)*(3-DST);
        }
        double biais = lam_c!=0 ? lam_c*sc*(Bt[KE(a,bb)]+Bt[KE(a,c)]+Bt[KE(bb,c)])/3.0 : 0.0;
        double r=exp(-dS + biais + log((double)N2/(N1+1)));
        if(unif()< r/(1+r)){
          tet_rem(a,bb,c,d); tet_rem(a,bb,c,e);
          tet_add(d,e,a,bb,0); tet_add(d,e,bb,c,0); tet_add(d,e,a,c,0);
          if(st>0){ Bt[KE(d,e)]+=DEP/sc; for(int i=0;i<3;i++) Bt[KE(eq[i][0],eq[i][1])]+=DEP/(3.0*sc); St+=2.0*DEP/sc; }
          if(m) acc23++;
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
          double dS=-mu_c;
          if(alpha!=0||b!=0){
            for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
            for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
            dS+= alpha*log(4.0) - b*(3-DST)*(3-DST);
          }
          double biais = lam_c!=0 ? -lam_c*sc*Bt[KE(d,e)] : 0.0;
          double r=exp(-dS + biais + log((double)N1/(2.0*(N3-1))));
          if(unif()< r/(1+r)){
            double v=Bt[KE(d,e)]; Bt[KE(d,e)]=0.0;
            if(redis){ for(int i=0;i<3;i++) Bt[KE(eq[i][0],eq[i][1])]+=v/3.0; } else { St-=v; if(m) detruit+=v*sc; }
            tet_rem(d,e,a,bb); tet_rem(d,e,bb,c); tet_rem(d,e,a,c);
            tet_add(a,bb,c,d,0); tet_add(a,bb,c,e,0);
            if(m) acc32++;
          }
        }
      }
    }
    if(st>0){
      if(mode==0){ if(st%1000==0) sc*=DEC; } else sc*=dstep;
      if(sc<1e-30){ for(int i=0;i<N1;i++) Bt[KE(elist[2*i],elist[2*i+1])]*=sc; St*=sc; sc=1.0; }
    }
    if(m){ pasm++;
      if((st-rod)%cad==0 && ns<attendu){ ser[ns++]=(float)N3; sN3+=N3; sN1+=N1; sB+=St*sc/N1; sT+=St*sc;
        if(geo>0 && ns%geo==0){ double dm=distance_moyenne(); sD+=dm; nD++; if(2*ns<=attendu){sDa+=dm;nDa++;} else {sDb+=dm;nDb++;} } } }
  }
  int okf=controle(cb);
  /* moyennes par moities et par quarts, temps propre integre de N3 (convention de Sokal : tau = 1/2 + somme des correlations, fenetre >= 6 tau) */
  double moy=sN3/ns, var=0; for(long i=0;i<ns;i++){double x=ser[i]-moy; var+=x*x;} var/=ns;
  double q4[4]={0}; long c4[4]={0}; for(long i=0;i<ns;i++){int qq=(int)((4*i)/ns); q4[qq]+=ser[i]; c4[qq]++;}
  double tau=0.5; long W=0; int sature=0;
  if(var>0){ for(long t=1;t<ns/4;t++){ double cc=0; for(long i=0;i+t<ns;i++) cc+=(ser[i]-moy)*(ser[i+t]-moy); cc/=(ns-t); tau+=cc/var; W=t; if(t>=6*tau) break; } if(W>=ns/4-1) sature=1; }
  double a23=(double)acc23/pasm, Kd = mode==0 ? 1000.0*(DEC/(1-DEC)+0.5) : 1.0/(1.0-dstep);
  double Tpred = redis ? 2.0*DEP*a23*Kd : (2.0*DEP*a23 - detruit/pasm)*Kd;
  printf("{\"L\":%d,\"N0\":%d,\"mu\":%g,\"alpha\":%g,\"b\":%g,\"lambda\":%g,\"DEP\":%g,\"DEC\":%g,\"mode\":%d,\"redis\":%d,\"graine\":%llu,\"pas\":%ld,\"rodage\":%ld,\"cadence\":%ld,\"mu_chauffe\":%g,\"pas_chauffe\":%ld,\"N3_apres_chauffe\":%ld,",
    L,N0,mu,alpha,b,lam,DEP,DEC,mode,redis,(unsigned long long)g,pas,rod,cad,muc,pc,N3ch);
  printf("\"mesures\":%ld,\"mesures_attendues\":%ld,\"N3_moyen\":%.3f,\"N3_sur_N0\":%.4f,\"N1_sur_N0\":%.4f,\"valence_moyenne\":%.4f,\"N3_moities\":[%.2f,%.2f],\"N3_quarts\":[%.2f,%.2f,%.2f,%.2f],",
    ns,attendu,moy,moy/N0,sN1/ns/N0,6*sN3/sN1,(q4[0]+q4[1])/(c4[0]+c4[1]),(q4[2]+q4[3])/(c4[2]+c4[3]),q4[0]/c4[0],q4[1]/c4[1],q4[2]/c4[2],q4[3]/c4[3]);
  printf("\"ecart_type_N3\":%.3f,\"tau_mesures\":%.2f,\"tau_pas\":%.0f,\"fenetre\":%ld,\"fenetre_saturee\":%s,\"ESS\":%.1f,\"mesures_sur_8\":%.1f,",
    sqrt(var),tau,tau*cad,W,sature?"true":"false",ns/(2*tau),ns/8.0);
  printf("\"acceptation\":%.5f,\"acceptes_23_par_pas\":%.6f,\"acceptes_32_par_pas\":%.6f,\"bain_par_arete\":%.5f,\"bain_total\":%.3f,\"bain_total_par_le_bilan\":%.3f,\"bain_detruit_par_pas\":%.6f,",
    (double)(acc23+acc32)/pasm,a23,(double)acc32/pasm,sB/ns,sT/ns,Tpred,detruit/pasm);
  printf("\"distance_moyenne\":%.4f,\"distance_moities\":[%.4f,%.4f],\"distances_relevees\":%ld,\"N3_final\":%d,\"N1_final\":%d,\"controle_depart\":%s,\"controle_final\":%s,\"variete_fermee_finale\":%s}\n",
    nD?sD/nD:-1.0,nDa?sDa/nDa:-1.0,nDb?sDb/nDb:-1.0,nD,N3,N1,cdep,cb,okf?"true":"false");
  return 0;
}
