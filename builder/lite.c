/* Lite service-file preparation for BananaOS / Peel 3DS.
 * Original SV3DS setup handles user-provided Content. */
typedef unsigned int u32;
typedef unsigned long long u64;
typedef int Result;
typedef u64 Archive;
typedef struct {u32 type,size;const void*data;} Path;
#define FN(addr,ret,...) ((ret(*)(__VA_ARGS__))(addr))
#define openarchive FN(0x3cefdc,Result,Archive*,u32,Path)
#define closearchive FN(0x3cf06c,Result,Archive)
#define mkdirfile FN(0x3ced74,Result,Archive,Path,u32)
#define fopen FN(0x3df528,void*,const char*,const char*)
#define fwrite FN(0x3e33a8,u32,const void*,u32,u32,void*)
#define fclose FN(0x3e9584,int,void*)
#define setup FN(0x2c2238,int,void*,void*)
static const char empty[]="";
#define path(s) ((Path){3,sizeof(s),s})
static u32 slen(const char*s){u32 n=0;while(s[n])n++;return n;}
static __attribute__((noinline)) int exists(const char*s){void*f=fopen(s,"rb");if(!f)return 0;fclose(f);return 1;}
static void ensure(const char*s,const char*data){if(exists(s))return;void*f=fopen(s,"ab");if(f){if(*data)fwrite(data,1,slen(data),f);fclose(f);}}
__attribute__((section(".text.entry"))) int probe(void*a,void*b){
 Archive sd=0;int r=openarchive(&sd,9,(Path){1,1,empty});
 if(r>=0){
  mkdirfile(sd,path("/3ds"),0);mkdirfile(sd,path("/3ds/sdv3ds"),0);
  ensure((const char*)0x4f5f58,empty);
  ensure((const char*)0x4026e8,"Player\nBanana\nMusic\n");
  closearchive(sd);
 }
 return setup(a,b);
}
