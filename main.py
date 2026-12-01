import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def post(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception:return{'status':'err'}
RC=[(i//4,(i%4)*2+(i//4&1))for i in range(32)]
def IX(r,c):return r*4+(c-(r&1))//2 if 0<=r<8 and 0<=c<8 and(c-r)%2==0 else-1
NB=[];MID={}
for i in range(32):
 r,c=RC[i];d=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  t=IX(r+dr,c+dc);j=IX(r+2*dr,c+2*dc);d.append((t,j))
  if j>=0:MID[i,j]=t
 NB.append(d)
MA=[];KA=[]
for i in range(32):
 r,c=RC[i]
 MA.append(100+4*r+r*r+max(0,3-abs(c-3))+(6 if r==0 else 0))
 KA.append(190+max(0,3-abs(r-3))+max(0,3-abs(c-3)))
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  n+=p!=0
  if p==1:s+=MA[i]
  elif p==2:s+=KA[i]
  elif p==-1:s-=MA[31-i]
  elif p==-2:s-=KA[31-i]
 return s+s//4 if n<11 else s
def jmp(b,s,i,p,pa,out):
 f=0
 ds=(0,1,2,3)if abs(p)==2 else((0,1)if s==1 else(2,3))
 for d in ds:
  t,j=NB[i][d]
  if j>=0 and b[t]*s<0 and b[j]==0:
   f=1;q=b[t];b[t]=0;b[i]=0;b[j]=p;n=pa+(j,)
   if abs(p)==1 and(j//4==7 if s==1 else j//4==0):out.append(n)
   else:jmp(b,s,j,p,n,out)
   b[j]=0;b[t]=q;b[i]=p
 if not f and len(pa)>1:out.append(pa)
def gen(b,s,co=0):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  ds=(0,1,2,3)if abs(p)==2 else((0,1)if s==1 else(2,3))
  for d in ds:
   t,j=NB[i][d]
   if t>=0 and b[t]==0:qu.append((i,t))
   if j>=0 and b[t]*s<0 and b[j]==0:jmp(b,s,i,p,(i,),cp)
 return cp if(cp or co)else qu
def do(b,mv):
 o=b[mv[0]];b[mv[0]]=0;cs=[];p=o
 for a,z in zip(mv,mv[1:]):
  if abs(z-a)>5:
   m=MID[a,z];cs.append((m,b[m]));b[m]=0
 e=mv[-1];r=e//4
 if p==1 and r==7:p=2
 if p==-1 and r==0:p=-2
 b[e]=p
 return(o,cs)
def undo(b,mv,u):
 b[mv[-1]]=0
 for m,q in u[1]:b[m]=q
 b[mv[0]]=u[0]
class X(Exception):pass
N=0;TT={}
LIM=40000
def qs(b,s,a,be):
 global N;N+=1
 if N>LIM:raise X
 v=s*ev(b)
 if v>=be:return v
 if v>a:a=v
 ms=gen(b,s)
 if not ms:return-9999
 for m in ms:
  if not any(abs(z-y)>5 for y,z in zip(m,m[1:])):continue
  u=do(b,m);w=-qs(b,-s,-be,-a);undo(b,m,u)
  if w>=be:return w
  if w>a:a=w
 return a
def srch(b,s,d,a,be,pl):
 global N;N+=1
 if N>LIM:raise X
 if d<=0:return qs(b,s,a,be)
 k=(tuple(b),s);e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 ms=gen(b,s)
 if not ms:return-9999+pl
 ms.sort(key=lambda m:(-any(abs(z-y)>5 for y,z in zip(m,m[1:])),-len(m)))
 if bm and bm in ms:ms.remove(bm);ms.insert(0,bm)
 ao=a;bs=-10**9;fl=2
 for m in ms:
  u=do(b,m);v=-srch(b,-s,d-1,-be,-a,pl+1);undo(b,m,u)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:fl=1;break
 TT[k]=(d,bs,0 if ao<bs<be else fl,bm)
 if len(TT)>60000:TT.clear()
 return bs
def root(b,s,d,ms):
 bs=-10**9;bm=ms[0];a=-10**9
 for m in ms:
  u=do(b,m);v=-srch(b,-s,d-1,-10**9,-a,1);undo(b,m,u)
  if v>bs:bs=v;bm=m
  if v>a:a=v
 return bs,bm
def think(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 global N;N=0;bm=ms[0];d=1;bb=b[:]
 ms.sort(key=lambda m:(-any(abs(z-y)>5 for y,z in zip(m,m[1:])),-len(m)))
 try:
  while d<32:
   v,mv=root(b,s,d,ms);bm=mv
   if v>9000:break
   d+=1
 except X:pass
 finally:b[:]=bb
 return bm
def parse(p):
 b=[0]*32
 for i,ch in enumerate(p.split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 return b
def sq(i):return chr(97+RC[i][1])+str(RC[i][0]+1)
def main():
 er=0;g=post('/game',{})
 while g.get('status')!='done':
  if g.get('status')!='your_move':
   if g.get('status')=='err':
    er+=1
    if er>5:break
   g=post('/game',{});continue
  er=0;ps=g['position'].split();b=parse(g['position']);s=1 if ps[1]=='b' else-1
  mv=think(b,s);ms=''.join(sq(i)for i in mv)
  r=post('/move',{'game':g['game'],'move':ms})
  if r.get('status')=='err':
   for lm in g.get('legal_moves')or[]:
    r=post('/move',{'game':g['game'],'move':lm})
    if r.get('status')!='err':break
   else:r=post('/game',{})
  g=r
main()
