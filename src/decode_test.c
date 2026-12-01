#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){FILE*f=fopen(argv[1],"rb"); int n=atoi(argv[2]), k=argc-5, ci=atoi(argv[3]), yi=atoi(argv[4]); int *idx=malloc(k*sizeof(int)); double *row=malloc(n*sizeof(double)); for(int j=0;j<k;j++)idx[j]=atoi(argv[j+5]); unsigned char c[8]; int pos=0; long rows=0; setvbuf(f,NULL,_IOFBF,1<<20); while(fread(c,1,8,f)==8){for(int j=0;j<8;j++){int b=c[j];double v;if(b==0)continue;if(b==252)goto end;if(b==253){if(fread(&v,8,1,f)!=1)return 2;}else if(b>=254)v=NAN;else v=b-100;row[pos++]=v;if(pos==n){rows++;if(row[ci]==276 && row[yi]>=2017 && row[yi]<=2018){for(int q=0;q<k;q++)printf(q?",%.12g":"%.12g",row[idx[q]]);puts("");}pos=0;}}}end:fprintf(stderr,"rows=%ld pos=%d\n",rows,pos);return 0;}
