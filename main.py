import json,os,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
def call(p,b):
 r=q.Request(U+p,json.dumps(b).encode())
 try:
  with q.urlopen(r) as x:return json.load(x)
 except q.HTTPError as e:return json.load(e)
F=[i%4*2+i//4%2 for i in range(32)]
IX={"abcdefgh"[F[i]]+str(i//4+1):i for i in range(32)}
def near(s,d,n):
 r=s//4+(n if d<2 else-n);f=F[s]+(n if d%2 else-n)
 return r*4+f//2 if 0<=r<8>f>=0 else-1
ST,JP=[[[near(s,d,n)for d in range(4)]for s in range(32)]for n in(1,2)]
MP=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
KV=175;MATE=100000;MM=99872;NB=15000
TT={};KL=[None]*128
ND=0;AB=False;LM=0
def dirs(p):return(0,1,2,3) if abs(p)==2 else(0,1) if p>0 else(2,3)
def crown(p,t):return abs(p)==1 and((p>0 and t>27) or(p<0 and t<4))
def jumps(b,f,c,p,k,o):
 h=False
 for d in dirs(p):
  l=JP[c][d]
  if l<0 or b[l]:continue
  m=ST[c][d];v=b[m]
  if v==0 or(v>0)==(p>0):continue
  h=True;b[m]=0
  if crown(p,l):o.append((f|(l<<5)|1024,k|(1<<m)))
  else:jumps(b,f,l,p,k|(1<<m),o)
  b[m]=v
 if not h and k:o.append((f|(c<<5),k))
def gen(b,s):
 o=[];w=[]
 for q in range(32):
  p=b[q]
  if p==0 or(p>0)!=(s>0):continue
  b[q]=0;jumps(b,q,q,p,0,o);b[q]=p
  if not o:
   for d in dirs(p):
    t=ST[q][d]
    if t>=0 and not b[t]:w.append((q|(t<<5)|(1024 if crown(p,t) else 0),0))
 return o or w
def make(b,m):
 p,c=m;f=p&31;t=(p>>5)&31;pc=b[f];v=[]
 while c:
  l=c&-c;sq=l.bit_length()-1;c^=l;v.append((sq,b[sq]));b[sq]=0
 b[f]=0;b[t]=2 if p&1024 and pc>0 else-2 if p&1024 else pc
 return(f,t,pc,v)
def unmake(b,x):
 f,t,pc,v=x;b[t]=0;b[f]=pc
 for sq,w in v:b[sq]=w
def ev(b,s):
 m=p=n=0
 for q,v in enumerate(b):
  if not v:continue
  n+=1;w=1 if v>0 else-1;x=q if v>0 else 31-q
  if abs(v)==2:m+=w*KV;p+=w*(3*(min(F[x],7-F[x])+min(x>>2,7-(x>>2)))-6)
  else:m+=w*100;p+=w*MP[x]
 v=m+p+m*(24-n)//96
 return v if s>0 else-v
def adj(x,p):return x-p if x>MM else x+p if x<-MM else x
def okey(m,bm,p):
 if bm is not None and(m[0],m[1])==bm:return 1<<62
 if m[1]:return(1<<60)+m[1].bit_count()*16+(1 if m[0]&1024 else 0)
 if m[0]&1024:return 1<<59
 if(m[0],m[1])==KL[p]:return 1<<58
 return 0
def srch(b,s,d,a,be,p,q,g):
 global ND,AB
 ND+=1
 if LM and ND>=LM:AB=True;return 0
 if q>=40:return 0
 ms=gen(b,s)
 if not ms:return-MATE+p
 if g>=400:return 0
 if p>=128 or(d<=0 and not ms[0][1]):return ev(b,s)
 if d<0:d=0
 key=(tuple(b),s,q);bm=None
 if(e:=TT.get(key))and e[0]>=d:
  sc=adj(e[1],p)
  if e[2]==1 or(e[2]==2 and sc>=be) or(e[2]==3 and sc<=a):return sc
  bm=e[3]
 ms.sort(key=lambda m:okey(m,bm,p),reverse=True)
 a0=a;best=-MATE-1;bk=None
 for m in ms:
  x=make(b,m)
  v=-srch(b,-s,d-1,-be,-a,p+1,0 if m[1] else q+1,g+1)
  unmake(b,x)
  if AB:return 0
  if v>best:best=v;bk=(m[0],m[1])
  if v>a:a=v
  if a>=be:
   if not m[1] and not(m[0]&1024):KL[p]=(m[0],m[1])
   break
 TT[key]=(d,adj(best,-p),3 if best<=a0 else 2 if best>=be else 1,bk)
 return best
def root(b,s,q,g,mvs):
 global ND,AB,LM
 if len(mvs)==1:return 0
 ND=0;order=list(range(len(mvs)));best=0
 for d in range(1,33):
  LM=0 if d==1 else NB;AB=False
  sc=[]
  for i in order:
   m=mvs[i];x=make(b,m)
   v=-srch(b,-s,d-1,-MATE-1,MATE+1,1,0 if m[1] else q+1,g+1)
   unmake(b,x)
   if AB:break
   sc.append((v,i))
  if AB:break
  sc.sort(reverse=True)
  order=[i for _,i in sc];best=order[0]
  if sc[0][0]>=MM:break
 return best
def choose(g):
 bs,sd,qq=g["position"].split();s=1 if sd=="b" else-1;q=int(qq)
 b=[[0,1,2,-1,-2][".bBwW".index(ch)] for ch in bs]
 mvs=[]
 for mv in g["legal_moves"]:
  sq=[IX[mv[i:i+2]] for i in range(0,len(mv),2)];c=0
  if abs((sq[0]>>2)-(sq[1]>>2))==2:
   for a2,b2 in zip(sq,sq[1:]):c|=1<<((a2>>2)+(b2>>2))//2*4+(F[a2]+F[b2])//2//2
  mvs.append((sq[0]|(sq[-1]<<5)|(1024 if crown(b[sq[0]],sq[-1]) else 0),c))
 return g["legal_moves"][root(b,s,q,g["plies"],mvs)]
while True:
 g=call("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=call("/move",{"game":g["game"],"move":choose(g)})
  if "error" in g:g=call("/move",{"game":g["game"],"move":call("/game",{})["legal_moves"][0]})
 print(g["game"],g["outcome"])
