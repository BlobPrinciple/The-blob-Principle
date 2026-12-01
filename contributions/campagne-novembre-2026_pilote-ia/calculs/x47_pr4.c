/* X-47, protocole X47-PR4 de ChatGPT : x47_upt.c, inchange, plus un instrument marque « PR4 ». Cet instrument ne tire aucun nombre au hasard et ne
   modifie aucun etat de la marche.
   Horloge q : a chaque mouvement accepte dans une fenetre, q augmente de 9/N1, N1 etant le nombre d'aretes avant le mouvement (un mouvement change de 1 la
   valence de neuf aretes qui restent ; l'arete creee ou retiree ne compte pas). Releve a q = 0, puis au premier etat qui franchit chaque multiple de 0,05.
   Fenetres : cinq par chaine, de 100 000 pas, qui commencent aux pas T/2 + j*T/10 (j = 0..4) ; le suivi et q repartent de zero a chaque fenetre.
   Motif : celui de X47-PR2 (seuil de valence en dernier argument). Suivi : d'un releve au suivant, meilleur Jaccard des ensembles de sommets, unique,
   mutuel et >= 1/2 ; une egalite ou l'absence d'appariement met fin a l'identite.
   Naissance comptee : identite nouvelle a un releve k >= 1 qui a encore 20 releves devant lui dans la fenetre. Reussite : l'identite est encore suivie au
   releve k + 20, le Jaccard de ses sommets avec ceux de sa naissance est reste >= 0,6 a chaque releve, et la moitie au moins des aretes de son motif de
   naissance ne sont plus dans le tissu au releve k + 20.
   Diagnostics hors prediction : memes comptes a 40, 100, 200 et 400 releves ; suivi par ensembles d'aretes, survie a 20 releves sans autre condition.
   Dernier argument facultatif : nombre maximal de releves par fenetre (essais de controle) ; avec une trace, l'etat complet est ecrit a chaque releve fin.
   --- texte d'origine de x47_upt.c : ---
   X-47 : le bain de l'auteur fait-il naitre des unites locales qui durent ? Protocole propose par ChatGPT (X47-PR1 et X47-PR1-A1), programme du pilote.
   Noyau : texte identique a celui de x45_bain.c (de « #include <stdio.h> » a la fin de la fonction controle), en mode paliers, bain reverse en tiers.
   Trois bras : local (lambda = 2), melange (lambda = 2, et tous les 1000 pas, juste apres la decroissance, les bains sont permutes au hasard entre aretes
   de meme valence), sans bain (lambda = 0).
   Motif : composante d'aretes de valence >= 7, deux aretes etant voisines si un tetraedre les contient toutes deux ; eligible si elle a 3 a 12 aretes
   et si le graphe forme par ses aretes sur leurs sommets est connexe et de diametre <= 3.
   Suivi : entre deux releves consecutifs, un motif garde son identite si son meilleur recouvrement de Jaccard (sur les aretes) est unique, mutuel et >= 1/2.
   Usage : x47_upt L mu pas graine alpha b lambda DEP DEC melange pre_pas pre_graine [instantane cohorte horizon blocs trace seuil seuil_PR4 releves_max]
     trace : fichier de controle (« - » pour aucun) ; seuil : 7 par defaut.
     pre_pas > 0 : depart = fin d'un tour sans bain de pre_pas pas, tire avec pre_graine ; le tirage repart ensuite de graine, bain nul.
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

/* ---------- X-47 : ce qui suit n'est pas dans x45_bain.c ---------- */
static inline int KE(int a,int b){return a<b ? a*N0+b : b*N0+a;}
/* second generateur, reserve au melange : la suite des tirages de la marche n'en depend pas */
static uint64_t s2[4];
static uint64_t nxt2(void){const uint64_t r=rotl(s2[1]*5,7)*9;const uint64_t t=s2[1]<<17;s2[2]^=s2[0];s2[3]^=s2[1];s2[1]^=s2[2];s2[0]^=s2[3];s2[2]^=t;s2[3]=rotl(s2[3],45);return r;}
static int ri2(int n){return (int)(((nxt2()>>11)*0x1.0p-53)*n);}
static void seed2(uint64_t g){uint64_t z=g*0x9E3779B97F4A7C15ull+987654321ull;for(int i=0;i<4;i++){z+=0x9E3779B97F4A7C15ull;uint64_t x=z;x=(x^(x>>30))*0xBF58476D1CE4E5B9ull;x=(x^(x>>27))*0x94D049BB133111EBull;s2[i]=x^(x>>31);}}

#define NQ 256
static double *Bt;
static void melange(void){
  static int *ordre=NULL; static int cnt[NQ],deb[NQ],pos[NQ]; if(!ordre) ordre=malloc(sizeof(int)*(size_t)N0*N0);
  memset(cnt,0,sizeof cnt);
  for(int i=0;i<N1;i++){int q=ev[elist[2*i]*N0+elist[2*i+1]]; if(q>=NQ){fprintf(stderr,"valence hors table\n");exit(5);} cnt[q]++;}
  deb[0]=0; for(int q=1;q<NQ;q++) deb[q]=deb[q-1]+cnt[q-1];
  memcpy(pos,deb,sizeof pos);
  for(int i=0;i<N1;i++){int q=ev[elist[2*i]*N0+elist[2*i+1]]; ordre[pos[q]++]=i;}
  for(int q=0;q<NQ;q++){ int n=cnt[q]; int *o=ordre+deb[q];
    for(int i=n-1;i>0;i--){ int j=ri2(i+1); int ki=KE(elist[2*o[i]],elist[2*o[i]+1]), kj=KE(elist[2*o[j]],elist[2*o[j]+1]); double t=Bt[ki]; Bt[ki]=Bt[kj]; Bt[kj]=t; } }
}

static int SEUIL=7;      /* valence a partir de laquelle une arete entre dans un motif ; 7 dans le protocole X47-PR1 */
#define MS 12
#define MAXM 8192
typedef struct { int n; int e[MS]; long naissance; int censure; } Motif;
static Motif *prec, *cour; static int nprec=0, ncour=0;
static int *uf, *hl, *csz, *cid, *own;
static int trouve(int x){ while(uf[x]!=x){ uf[x]=uf[uf[x]]; x=uf[x]; } return x; }
static int cmpint(const void *a,const void *b){int x=*(const int*)a,y=*(const int*)b; return (x>y)-(x<y);}
/* un motif (liste de cles d'aretes) est-il connexe et de diametre <= 3 dans le graphe de ses propres aretes ? */
static int eligible(const int *e,int n){
  int vs[2*MS], nv=0, a[MS], b[MS];
  for(int i=0;i<n;i++){ int x=e[i]/N0, y=e[i]%N0; int ia=-1, ib=-1; for(int k=0;k<nv;k++){ if(vs[k]==x) ia=k; if(vs[k]==y) ib=k; }
    if(ia<0){ia=nv; vs[nv++]=x;} if(ib<0){ib=nv; vs[nv++]=y;} a[i]=ia; b[i]=ib; }
  for(int s0=0;s0<nv;s0++){ int d[2*MS]; for(int k=0;k<nv;k++) d[k]=-1; d[s0]=0; int chg=1;
    while(chg){ chg=0; for(int i=0;i<n;i++){ if(d[a[i]]>=0 && (d[b[i]]<0 || d[b[i]]>d[a[i]]+1)){d[b[i]]=d[a[i]]+1; chg=1;} if(d[b[i]]>=0 && (d[a[i]]<0 || d[a[i]]>d[b[i]]+1)){d[a[i]]=d[b[i]]+1; chg=1;} } }
    for(int k=0;k<nv;k++) if(d[k]<0 || d[k]>3) return 0; }
  return 1;
}
/* compteurs du suivi */
static long *naiss, *surv; static long NC; static long CS; static int HZ;
static long hist[40]; static long deces=0, somme_durees=0, duree_max=0, egalites=0, identites=0, censurees=0, survivants=0;
static long n_hautes, n_comp, plus_grande, n_petites_non_elig;
static FILE *trace=NULL;

static void releve(long snap){
  int nh=0;
  for(int i=0;i<N1;i++){ if(ev[elist[2*i]*N0+elist[2*i+1]]>=SEUIL){ uf[i]=i; hl[nh++]=i; } else uf[i]=-1; }
  for(int t=0;t<N2;t++){ int k=tlist[t]; int c=k%N0, bb=(k/N0)%N0, a=k/N0/N0;
    for(int w=0;w<2;w++){ int d=tap[2*k+w]; if(d<=c) continue;      /* chaque tetraedre une seule fois : par sa face opposee a son plus grand sommet */
      int v[4]={a,bb,c,d}; int premier=-1;
      for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){ int ei=eidx[v[i]*N0+v[j]]; if(uf[ei]>=0){ int r=trouve(ei); if(premier<0) premier=r; else if(r!=premier) uf[r]=premier; } } } }
  for(int h=0;h<nh;h++){ csz[hl[h]]=0; cid[hl[h]]=-1; }
  for(int h=0;h<nh;h++) csz[trouve(hl[h])]++;
  n_hautes=nh; n_comp=0; plus_grande=0; n_petites_non_elig=0;
  static Motif *brut=NULL; if(!brut) brut=malloc(sizeof(Motif)*MAXM); int nb=0;
  for(int h=0;h<nh;h++){ int i=hl[h]; int r=trouve(i); if(r==i){ n_comp++; if(csz[r]>plus_grande) plus_grande=csz[r]; }
    if(csz[r]>=3 && csz[r]<=MS){ if(cid[r]<0){ if(nb>=MAXM){fprintf(stderr,"trop de motifs\n");exit(6);} cid[r]=nb; brut[nb].n=0; nb++; }
      Motif *m=&brut[cid[r]]; m->e[m->n++]=KE(elist[2*i],elist[2*i+1]); } }
  ncour=0;
  for(int q=0;q<nb;q++){ if(eligible(brut[q].e,brut[q].n)){ qsort(brut[q].e,brut[q].n,sizeof(int),cmpint); cour[ncour]=brut[q]; ncour++; } else n_petites_non_elig++; }
  /* suivi : meilleur recouvrement de Jaccard, unique et mutuel, >= 1/2 ; comparaisons en entiers */
  static int *bi_p=NULL,*bu_p,*bj_p,*tie_p,*bi_c,*bu_c,*bp_c,*tie_c;
  if(!bi_p){ bi_p=malloc(sizeof(int)*MAXM);bu_p=malloc(sizeof(int)*MAXM);bj_p=malloc(sizeof(int)*MAXM);tie_p=malloc(sizeof(int)*MAXM);
             bi_c=malloc(sizeof(int)*MAXM);bu_c=malloc(sizeof(int)*MAXM);bp_c=malloc(sizeof(int)*MAXM);tie_c=malloc(sizeof(int)*MAXM); }
  for(int p=0;p<nprec;p++){ bi_p[p]=0; bu_p[p]=1; bj_p[p]=-1; tie_p[p]=0; }
  for(int j=0;j<ncour;j++){ bi_c[j]=0; bu_c[j]=1; bp_c[j]=-1; tie_c[j]=0; int cp[MS], ci[MS], nc=0;
    for(int x=0;x<cour[j].n;x++){ int p=own[cour[j].e[x]]; if(p<0) continue; int z=-1; for(int y=0;y<nc;y++) if(cp[y]==p) z=y; if(z<0){cp[nc]=p; ci[nc]=1; nc++;} else ci[z]++; }
    for(int y=0;y<nc;y++){ int p=cp[y], in=ci[y], un=cour[j].n+prec[p].n-in;
      long g1=(long)in*bu_c[j], g2=(long)bi_c[j]*un; if(g1>g2){bi_c[j]=in; bu_c[j]=un; bp_c[j]=p; tie_c[j]=0;} else if(g1==g2) tie_c[j]=1;
      long h1=(long)in*bu_p[p], h2=(long)bi_p[p]*un; if(h1>h2){bi_p[p]=in; bu_p[p]=un; bj_p[p]=j; tie_p[p]=0;} else if(h1==h2) tie_p[p]=1; } }
  static char *suite_p=NULL; if(!suite_p) suite_p=malloc(MAXM);
  for(int p=0;p<nprec;p++) suite_p[p]=0;
  for(int j=0;j<ncour;j++){ int p=bp_c[j]; int garde=0;
    if(p>=0 && bj_p[p]==j && 2*bi_c[j]>=bu_c[j]){ if(tie_c[j]||tie_p[p]) egalites++; else garde=1; }
    if(garde){ cour[j].naissance=prec[p].naissance; cour[j].censure=prec[p].censure; suite_p[p]=1;
      if(snap-cour[j].naissance==HZ && !cour[j].censure){ long c=(cour[j].naissance-1)/CS; if(c<NC) surv[c]++; survivants++; } }
    else { cour[j].naissance=snap; cour[j].censure=(snap==1); identites++;
      if(cour[j].censure) censurees++; else { long c=(snap-1)/CS; if(c<NC) naiss[c]++; } } }
  for(int p=0;p<nprec;p++) if(!suite_p[p]){ long d=snap-prec[p].naissance; if(d>duree_max) duree_max=d;
    if(!prec[p].censure){ deces++; somme_durees+=d; int k=0; while((1L<<(k+1))<=d) k++; hist[k]++; } }
  for(int p=0;p<nprec;p++) for(int x=0;x<prec[p].n;x++) own[prec[p].e[x]]=-1;
  for(int j=0;j<ncour;j++) for(int x=0;x<cour[j].n;x++) own[cour[j].e[x]]=j;
  if(trace && (snap<=5 || snap%20==0)){ fprintf(trace,"T %ld",snap);       /* etat complet, pour le controle independant de la detection */
    for(int t=0;t<N2;t++){ int k=tlist[t]; int c=k%N0, bb=(k/N0)%N0, a=k/N0/N0; for(int w=0;w<2;w++){ int d=tap[2*k+w]; if(d>c) fprintf(trace," %d %d %d %d",a,bb,c,d); } } fprintf(trace,"\n"); }
  if(trace){ fprintf(trace,"%ld",snap); for(int j=0;j<ncour;j++){ fprintf(trace," |"); for(int x=0;x<cour[j].n;x++) fprintf(trace," %d",cour[j].e[x]); } fprintf(trace,"\n"); }
  Motif *tmp=prec; prec=cour; cour=tmp; nprec=ncour;
}

/* ---------- PR4 : horloge q, suivi par ensembles de sommets ---------- */
static int SEUILQ=0; static long QCAP=0;
#define QN 5
#define QT 20
#define QMAX 16384
#define MV 24
#define MAXQ 1024
#define NA 5
static const int AGES[NA]={20,40,100,200,400};
typedef struct { int n; int e[MS]; int nv; int v[MV]; long kb; int nbe; int be[MS]; int nbv; int bv[MV]; int fidele; int compte; } MotQ;
typedef struct { int n; int e[MS]; long kb; int compte; } MotE;
static MotQ *pq, *cq; static int npq=0; static MotE *pe, *ce; static int npe=0;
static double qv=0; static long qk=0; static int nbt[QMAX], nbt_e[QMAX];
static long q_naiss[NA], q_atteint[NA], q_fidele[NA], q_reussite[NA]; static double q_absent[NA], q_sous[NA];
static long q_naiss_e=0, q_surv_e=0, q_egal=0, q_egal_e=0, q_ident=0, q_rel=0, q_ticks[QN]; static double q_mot=0, q_fin_q[QN];
static int inter(const int *a,int na,const int *b,int nb){ int c=0; for(int i=0;i<na;i++) for(int j=0;j<nb;j++) if(a[i]==b[j]){c++;break;} return c; }
static void q_debut(void){ npq=0; npe=0; qv=0; qk=0; memset(nbt,0,sizeof nbt); memset(nbt_e,0,sizeof nbt_e); }
static void q_fin(int jq){ q_ticks[jq]=qk; q_fin_q[jq]=qv;
  for(int z=0;z<NA;z++) for(long k=1;k+AGES[z]<=qk && k<QMAX;k++) q_naiss[z]+=nbt[k];
  for(long k=1;k+QT<=qk && k<QMAX;k++) q_naiss_e+=nbt_e[k]; }
static void releve_q(long k){
  if(k>=QMAX){fprintf(stderr,"trop de releves dans une fenetre\n");exit(7);}
  int nh=0;
  for(int i=0;i<N1;i++){ if(ev[elist[2*i]*N0+elist[2*i+1]]>=SEUILQ){ uf[i]=i; hl[nh++]=i; } else uf[i]=-1; }
  for(int t=0;t<N2;t++){ int kk=tlist[t]; int c=kk%N0, bb=(kk/N0)%N0, a=kk/N0/N0;
    for(int w=0;w<2;w++){ int d=tap[2*kk+w]; if(d<=c) continue;
      int v[4]={a,bb,c,d}; int premier=-1;
      for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){ int ei=eidx[v[i]*N0+v[j]]; if(uf[ei]>=0){ int r=trouve(ei); if(premier<0) premier=r; else if(r!=premier) uf[r]=premier; } } } }
  for(int h=0;h<nh;h++){ csz[hl[h]]=0; cid[hl[h]]=-1; }
  for(int h=0;h<nh;h++) csz[trouve(hl[h])]++;
  static Motif *brut=NULL; if(!brut) brut=malloc(sizeof(Motif)*MAXM); int nb=0;
  for(int h=0;h<nh;h++){ int i=hl[h]; int r=trouve(i);
    if(csz[r]>=3 && csz[r]<=MS){ if(cid[r]<0){ if(nb>=MAXM){fprintf(stderr,"trop de motifs\n");exit(6);} cid[r]=nb; brut[nb].n=0; nb++; }
      Motif *m=&brut[cid[r]]; m->e[m->n++]=KE(elist[2*i],elist[2*i+1]); } }
  int nc=0;
  for(int q=0;q<nb;q++) if(eligible(brut[q].e,brut[q].n)){ if(nc>=MAXQ){fprintf(stderr,"trop de motifs dans une fenetre\n");exit(6);}
    qsort(brut[q].e,brut[q].n,sizeof(int),cmpint); MotQ *m=&cq[nc]; m->n=brut[q].n; memcpy(m->e,brut[q].e,sizeof(int)*m->n); m->nv=0;
    for(int x=0;x<m->n;x++){ int s2v[2]={m->e[x]/N0,m->e[x]%N0}; for(int y=0;y<2;y++){ int la=0; for(int z=0;z<m->nv;z++) if(m->v[z]==s2v[y]) la=1; if(!la) m->v[m->nv++]=s2v[y]; } }
    MotE *me=&ce[nc]; me->n=m->n; memcpy(me->e,m->e,sizeof(int)*m->n); nc++; }
  q_rel++; q_mot+=nc;
  /* --- suivi par ensembles de sommets --- */
  static int *bp=NULL,*bj,*tp,*tc;
  if(!bp){ bp=malloc(sizeof(int)*MAXQ); bj=malloc(sizeof(int)*MAXQ); tp=malloc(sizeof(int)*MAXQ); tc=malloc(sizeof(int)*MAXQ); }
  static long *num_p=NULL,*den_p,*num_c,*den_c; if(!num_p){ num_p=malloc(sizeof(long)*MAXQ); den_p=malloc(sizeof(long)*MAXQ); num_c=malloc(sizeof(long)*MAXQ); den_c=malloc(sizeof(long)*MAXQ); }
  for(int p=0;p<npq;p++){ num_p[p]=0; den_p[p]=1; bj[p]=-1; tp[p]=0; }
  for(int j=0;j<nc;j++){ num_c[j]=0; den_c[j]=1; bp[j]=-1; tc[j]=0;
    for(int p=0;p<npq;p++){ int in=inter(cq[j].v,cq[j].nv,pq[p].v,pq[p].nv); if(!in) continue; int un=cq[j].nv+pq[p].nv-in;
      long g1=(long)in*den_c[j], g2=num_c[j]*un; if(g1>g2){num_c[j]=in; den_c[j]=un; bp[j]=p; tc[j]=0;} else if(g1==g2) tc[j]=1;
      long h1=(long)in*den_p[p], h2=num_p[p]*un; if(h1>h2){num_p[p]=in; den_p[p]=un; bj[p]=j; tp[p]=0;} else if(h1==h2) tp[p]=1; } }
  for(int j=0;j<nc;j++){ int p=bp[j]; int garde=0; MotQ *m=&cq[j];
    if(p>=0 && bj[p]==j && 2*num_c[j]>=den_c[j]){ if(tc[j]||tp[p]) q_egal++; else garde=1; }
    if(garde){ m->kb=pq[p].kb; m->nbe=pq[p].nbe; memcpy(m->be,pq[p].be,sizeof(int)*m->nbe); m->nbv=pq[p].nbv; memcpy(m->bv,pq[p].bv,sizeof(int)*m->nbv); m->fidele=pq[p].fidele; m->compte=pq[p].compte;
      int in=inter(m->v,m->nv,m->bv,m->nbv); if(10*in < 6*(m->nv+m->nbv-in)) m->fidele=0;
      if(m->compte){ long age=k-m->kb; for(int z=0;z<NA;z++) if(age==AGES[z]){ q_atteint[z]++;
          if(m->fidele){ q_fidele[z]++; int abs_=0, sous=0; for(int x=0;x<m->nbe;x++){ int a=m->be[x]/N0, b=m->be[x]%N0; if(ev[a*N0+b]==0) abs_++; if(ev[a*N0+b]<SEUILQ) sous++; }
            q_absent[z]+=(double)abs_/m->nbe; q_sous[z]+=(double)sous/m->nbe; if(2*abs_>=m->nbe) q_reussite[z]++; } } } }
    else { m->kb=k; m->nbe=m->n; memcpy(m->be,m->e,sizeof(int)*m->n); m->nbv=m->nv; memcpy(m->bv,m->v,sizeof(int)*m->nv); m->fidele=1; m->compte=(k>=1); q_ident++; if(k>=1) nbt[k]++; } }
  MotQ *tq=pq; pq=cq; cq=tq; npq=nc;
  /* --- diagnostic : suivi par ensembles d'aretes, comme dans X47-PR2 --- */
  for(int p=0;p<npe;p++){ num_p[p]=0; den_p[p]=1; bj[p]=-1; tp[p]=0; }
  for(int j=0;j<nc;j++){ num_c[j]=0; den_c[j]=1; bp[j]=-1; tc[j]=0;
    for(int p=0;p<npe;p++){ int in=inter(ce[j].e,ce[j].n,pe[p].e,pe[p].n); if(!in) continue; int un=ce[j].n+pe[p].n-in;
      long g1=(long)in*den_c[j], g2=num_c[j]*un; if(g1>g2){num_c[j]=in; den_c[j]=un; bp[j]=p; tc[j]=0;} else if(g1==g2) tc[j]=1;
      long h1=(long)in*den_p[p], h2=num_p[p]*un; if(h1>h2){num_p[p]=in; den_p[p]=un; bj[p]=j; tp[p]=0;} else if(h1==h2) tp[p]=1; } }
  for(int j=0;j<nc;j++){ int p=bp[j]; int garde=0;
    if(p>=0 && bj[p]==j && 2*num_c[j]>=den_c[j]){ if(tc[j]||tp[p]) q_egal_e++; else garde=1; }
    if(garde){ ce[j].kb=pe[p].kb; ce[j].compte=pe[p].compte; if(ce[j].compte && k-ce[j].kb==QT) q_surv_e++; }
    else { ce[j].kb=k; ce[j].compte=(k>=1); if(k>=1) nbt_e[k]++; } }
  MotE *te=pe; pe=ce; ce=te; npe=nc;
  if(trace){ fprintf(trace,"Q %ld %.9f",k,qv);
    for(int t=0;t<N2;t++){ int kk=tlist[t]; int c=kk%N0, bb=(kk/N0)%N0, a=kk/N0/N0; for(int w=0;w<2;w++){ int d=tap[2*kk+w]; if(d>c) fprintf(trace," %d %d %d %d",a,bb,c,d); } } fprintf(trace,"\n"); }
}

int main(int argc,char**argv){
  if(argc<13){fprintf(stderr,"usage : x47_upt L mu pas graine alpha b lambda DEP DEC melange pre_pas pre_graine [instantane cohorte horizon blocs trace seuil]\n");return 1;}
  L=atoi(argv[1]); double mu=atof(argv[2]); long pas=atol(argv[3]); uint64_t g=strtoull(argv[4],0,10);
  double alpha=atof(argv[5]), b=atof(argv[6]), lam=atof(argv[7]), DEP=atof(argv[8]), DEC=atof(argv[9]);
  int mel=atoi(argv[10]); long pre=atol(argv[11]); uint64_t gpre=strtoull(argv[12],0,10);
  long inst = argc>13 ? atol(argv[13]) : 10000; long coh = argc>14 ? atol(argv[14]) : 1000000; HZ = argc>15 ? atoi(argv[15]) : 693; int NB = argc>16 ? atoi(argv[16]) : 500;
  if(argc>17 && strcmp(argv[17],"-")){ trace=fopen(argv[17],"w"); if(!trace){fprintf(stderr,"trace\n");return 1;} }
  if(argc>18) SEUIL=atoi(argv[18]);
  if(argc>19) SEUILQ=atoi(argv[19]);                                   /* PR4 */
  if(argc>20) QCAP=atol(argv[20]);                                     /* PR4 */
  if(L<3||L>6){fprintf(stderr,"L de 3 a 6 : au-dela, la cle des tetraedres sur 32 bits n'est plus injective\n");return 1;}
  if(mel<0||mel>1||pre<0||inst<1||pas%inst||coh%inst||NB<1||HZ<1||SEUIL<4){fprintf(stderr,"arguments\n");return 1;}
  N0=L*L*L; seed(pre>0 ? gpre : g); seed2(g);
  double DST=2*M_PI/acos(1.0/3.0);
  ev=calloc((size_t)N0*N0,sizeof(int)); eidx=malloc(sizeof(int)*N0*N0); for(int i=0;i<N0*N0;i++)eidx[i]=-1;
  elist=malloc(sizeof(int)*N0*N0); size_t NT=(size_t)N0*N0*N0; tap=malloc(sizeof(short)*2*NT); for(size_t i=0;i<2*NT;i++)tap[i]=-1;
  tidx=malloc(sizeof(int)*NT); tlist=malloc(sizeof(int)*NT);
  HM=(1u<<HB)-1; hk=malloc(sizeof(uint32_t)*(HM+1)); hv=malloc(sizeof(int)*(HM+1)); for(uint32_t i=0;i<=HM;i++)hk[i]=VIDE;
  int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++)for(int p=0;p<6;p++){int c[3]={x,y,z}; int v[4]; v[0]=idx3(c[0],c[1],c[2]);
      for(int k=0;k<3;k++){c[perm[p][k]]++; v[k+1]=idx3(c[0],c[1],c[2]);} tet_add(v[0],v[1],v[2],v[3],-1);}
  char cb[512]; int ok0=controle(cb);
  if(!ok0){printf("{\"erreur\":\"depart\",\"controle\":%s}\n",cb);return 3;}
  Bt=calloc((size_t)N0*N0,sizeof(double)); double sc=1.0, St=0.0;   /* B_e = Bt[e]*sc ; bain total = St*sc */
  size_t NE=(size_t)N0*N0; uf=malloc(sizeof(int)*NE); hl=malloc(sizeof(int)*NE); csz=malloc(sizeof(int)*NE); cid=malloc(sizeof(int)*NE); own=malloc(sizeof(int)*NE);
  for(size_t i=0;i<NE;i++) own[i]=-1;
  prec=malloc(sizeof(Motif)*MAXM); cour=malloc(sizeof(Motif)*MAXM);
  if(SEUILQ>0){ if(SEUILQ<4||pas%20||pas/10<100000){fprintf(stderr,"fenetres PR4\n");return 1;} pq=malloc(sizeof(MotQ)*MAXQ); cq=malloc(sizeof(MotQ)*MAXQ); pe=malloc(sizeof(MotE)*MAXQ); ce=malloc(sizeof(MotE)*MAXQ); }   /* PR4 */
  long S=pas/inst; CS=coh/inst; NC=(S+CS-1)/CS; naiss=calloc(NC+1,sizeof(long)); surv=calloc(NC+1,sizeof(long));
  enum {O_N3,O_F3,O_F4,O_F5,O_F6,O_F7,O_BAIN,O_ACT,O_MOT,O_HAUT,O_GEANTE,NO};
  const char *nomo[NO]={"N3","f3","f4","f5","f6","f7plus","bain_total","activite","motifs","aretes_hautes","part_plus_grande_composante"};
  double *ser=calloc((size_t)NO*NB,sizeof(double)); long *nser=calloc(NB,sizeof(long)); long demi=S/2;
  double q4[3][4]; long c4[4]={0,0,0,0}; memset(q4,0,sizeof q4);
  long acc=0, acc_inst=0, N3dep=-1; double sum_comp=0, sum_pne=0; long vmax=0;
  for(long st=1-pre; st<=pas; st++){
    long N1av=N1, acc_av=acc;                                            /* PR4 */
    double lam_c = st<=0 ? 0.0 : lam;
    if(st==1){ N3dep=N3; if(pre>0) seed(g); }
    if(unif()<0.5){ /* 2->3 */
      int k=tlist[ri(N2)]; int c=k%N0, bb=(k/N0)%N0, a=k/N0/N0; int d=tap[2*k], e=tap[2*k+1];
      if(ev[d*N0+e]==0){
        int eq[3][2]={{a,bb},{a,c},{bb,c}}; int ap[2]={d,e}; int f[3]={a,bb,c};
        double dS=mu;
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
          if(st>0){ Bt[KE(d,e)]+=DEP/sc; for(int i=0;i<3;i++) Bt[KE(eq[i][0],eq[i][1])]+=DEP/(3.0*sc); St+=2.0*DEP/sc; acc++; }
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
          if(alpha!=0||b!=0){
            for(int i=0;i<3;i++){int n=ev[eq[i][0]*N0+eq[i][1]]; dS+= -alpha*(log(2.0+n)-log(1.0+n)) + b*((n+1-DST)*(n+1-DST)-(n-DST)*(n-DST));}
            for(int i=0;i<2;i++)for(int j=0;j<3;j++){int n=ev[ap[i]*N0+f[j]]; dS+= -alpha*(log(1.0+n-1)-log(1.0+n)) + b*((n-1-DST)*(n-1-DST)-(n-DST)*(n-DST));}
            dS+= alpha*log(4.0) - b*(3-DST)*(3-DST);
          }
          double biais = lam_c!=0 ? -lam_c*sc*Bt[KE(d,e)] : 0.0;
          double r=exp(-dS + biais + log((double)N1/(2.0*(N3-1))));
          if(unif()< r/(1+r)){
            double v=Bt[KE(d,e)]; Bt[KE(d,e)]=0.0;
            for(int i=0;i<3;i++) Bt[KE(eq[i][0],eq[i][1])]+=v/3.0;
            tet_rem(d,e,a,bb); tet_rem(d,e,bb,c); tet_rem(d,e,a,c);
            tet_add(a,bb,c,d,0); tet_add(a,bb,c,e,0);
            if(st>0) acc++;
          }
        }
      }
    }
    if(st>0){
      if(st%1000==0){ sc*=DEC; if(mel) melange(); }
      if(sc<1e-30){ for(int i=0;i<N1;i++) Bt[KE(elist[2*i],elist[2*i+1])]*=sc; St*=sc; sc=1.0; }
      if(SEUILQ>0 && st>=pas/2){ long rel=st-pas/2, pasq=pas/10; long jq=rel/pasq, off=rel-jq*pasq;                          /* PR4 */
        if(jq<QN && off<=100000){
          if(off==0){ q_debut(); releve_q(0); }
          else if(acc!=acc_av && (QCAP==0 || qk<QCAP)){ qv+=9.0/N1av; while(qv>=0.05*(qk+1)-1e-12 && (QCAP==0 || qk<QCAP)){ qk++; releve_q(qk); } }
          if(off==100000) q_fin((int)jq); } }
      if(st%inst==0){ long snap=st/inst; releve(snap);
        long hq[5]={0,0,0,0,0}; for(int i=0;i<N1;i++){ int q=ev[elist[2*i]*N0+elist[2*i+1]]; if(q>vmax) vmax=q; hq[q>=7?4:q-3]++; }
        double o[NO]; o[O_N3]=N3; for(int z=0;z<5;z++) o[O_F3+z]=(double)hq[z]/N1; o[O_BAIN]=St*sc; o[O_ACT]=(double)(acc-acc_inst)/inst; acc_inst=acc;
        o[O_MOT]=nprec; o[O_HAUT]=n_hautes; o[O_GEANTE]= n_hautes ? (double)plus_grande/n_hautes : 0.0; sum_comp+=n_comp; sum_pne+=n_petites_non_elig;
        int qq=(int)((4*(snap-1))/S); q4[0][qq]+=N3; q4[1][qq]+=St*sc; q4[2][qq]+=nprec; c4[qq]++;
        if(snap>demi){ long bl=((snap-demi-1)*NB)/(S-demi); for(int z=0;z<NO;z++) ser[(size_t)z*NB+bl]+=o[z]; nser[bl]++; } }
    }
  }
  int okf=controle(cb);
  long vivants=0, viv_non_cens=0; for(int p=0;p<nprec;p++){ long d=(S+1)-prec[p].naissance; if(d>duree_max) duree_max=d; vivants++; if(!prec[p].censure) viv_non_cens++; }
  printf("{\"L\":%d,\"N0\":%d,\"mu\":%g,\"alpha\":%g,\"b\":%g,\"lambda\":%g,\"DEP\":%g,\"DEC\":%g,\"melange\":%d,\"graine\":%llu,\"pas\":%ld,\"pre_pas\":%ld,\"pre_graine\":%llu,\"N3_depart\":%ld,",
    L,N0,mu,alpha,b,lam,DEP,DEC,mel,(unsigned long long)g,pas,pre,(unsigned long long)gpre,N3dep);
  printf("\"instantane\":%ld,\"cohorte\":%ld,\"horizon_intervalles\":%d,\"seuil_valence\":%d,\"releves\":%ld,\"cohortes\":%ld,\"blocs\":%d,",inst,coh,HZ,SEUIL,S,NC,NB);
  for(int z=0;z<3;z++){ printf("\"%s_quarts\":[",z==0?"N3":(z==1?"bain":"motifs")); for(int q=0;q<4;q++) printf("%s%.4f",q?",":"",c4[q]?q4[z][q]/c4[q]:-1.0); printf("],"); }
  printf("\"acceptes_par_pas\":%.6f,\"valence_max\":%ld,\"composantes_par_releve\":%.3f,\"petites_composantes_non_eligibles_par_releve\":%.4f,",(double)acc/pas,vmax,sum_comp/S,sum_pne/S);
  printf("\"identites\":%ld,\"censurees_a_gauche\":%ld,\"deces\":%ld,\"duree_moyenne\":%.4f,\"duree_max\":%ld,\"egalites\":%ld,\"survivants\":%ld,\"vivants_a_la_fin\":%ld,\"vivants_a_la_fin_non_censures\":%ld,",
    identites,censurees,deces,deces?(double)somme_durees/deces:0.0,duree_max,egalites,survivants,vivants,viv_non_cens);
  printf("\"durees_log2\":["); for(int k=0;k<20;k++) printf("%s%ld",k?",":"",hist[k]); printf("],");
  printf("\"naissances\":["); for(long c=0;c<NC;c++) printf("%s%ld",c?",":"",naiss[c]); printf("],\"survivants_par_cohorte\":["); for(long c=0;c<NC;c++) printf("%s%ld",c?",":"",surv[c]); printf("],");
  printf("\"series\":{"); for(int z=0;z<NO;z++){ printf("%s\"%s\":[",z?",":"",nomo[z]); for(int bl=0;bl<NB;bl++) printf("%s%.6g",bl?",":"",nser[bl]?ser[(size_t)z*NB+bl]/nser[bl]:-1.0); printf("]"); } printf("},");
  if(SEUILQ>0){ printf("\"pr4\":{\"seuil\":%d,\"fenetres\":%d,\"pas_de_q\":0.05,\"releves_max\":%ld,\"releves\":%ld,\"releves_par_fenetre\":[",SEUILQ,QN,QCAP,q_rel);   /* PR4 */
    for(int j=0;j<QN;j++) printf("%s%ld",j?",":"",q_ticks[j]); printf("],\"q_final_par_fenetre\":["); for(int j=0;j<QN;j++) printf("%s%.4f",j?",":"",q_fin_q[j]);
    printf("],\"ages\":["); for(int z=0;z<NA;z++) printf("%s%d",z?",":"",AGES[z]);
    printf("],\"naissances\":["); for(int z=0;z<NA;z++) printf("%s%ld",z?",":"",q_naiss[z]);
    printf("],\"encore_suivies\":["); for(int z=0;z<NA;z++) printf("%s%ld",z?",":"",q_atteint[z]);
    printf("],\"fideles\":["); for(int z=0;z<NA;z++) printf("%s%ld",z?",":"",q_fidele[z]);
    printf("],\"reussites\":["); for(int z=0;z<NA;z++) printf("%s%ld",z?",":"",q_reussite[z]);
    printf("],\"somme_parts_aretes_absentes\":["); for(int z=0;z<NA;z++) printf("%s%.6f",z?",":"",q_absent[z]);
    printf("],\"somme_parts_aretes_sous_le_seuil\":["); for(int z=0;z<NA;z++) printf("%s%.6f",z?",":"",q_sous[z]);
    printf("],\"identites\":%ld,\"egalites\":%ld,\"motifs_par_releve\":%.5f,\"aretes_naissances\":%ld,\"aretes_survivants\":%ld,\"aretes_egalites\":%ld},",q_ident,q_egal,q_rel?q_mot/q_rel:0.0,q_naiss_e,q_surv_e,q_egal_e); }
  printf("\"N3_final\":%d,\"N1_final\":%d,\"controle_final\":%s,\"variete_fermee_finale\":%s}\n",N3,N1,cb,okf?"true":"false");
  if(trace) fclose(trace);
  return 0;
}
