import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
A="abcdefgh"
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for a in(-1,1):
  for b in(-1,1):
   x=r+a;y=f+b
   if 0<=x<8 and 0<=y<8:
    n=x*4+(y-(x&1))//2;S[i].append((n,a))
    x2=r+2*a;y2=f+2*b
    if 0<=x2<8 and 0<=y2<8:J[i].append((n,x2*4+(y2-(x2&1))//2,a))
def ix(s):
 f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f-(r&1))//2
def nm(i):
 r=i//4;return A[(i%4)*2+(r&1)]+str(r+1)
def jp(b,s,c,p,q,w):
 for n,l,a in J[c]:
  if(abs(b[c])==1 and a!=s)or b[n]*s>=0 or b[l]:continue
  v=b[c];t=b[n];b[c]=0;b[n]=0
  k=abs(v)==1 and(l//4==7 if s>0 else l//4==0)
  b[l]=2*s if k else v;p.append(l);q.append(n);h=len(w)
  if not k:jp(b,s,l,p,q,w)
  if len(w)==h:w.append((tuple(p),tuple(q)))
  p.pop();q.pop();b[l]=0;b[n]=t;b[c]=v
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,s,i,[i],[],c)
 if c:return c,1
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for n,a in S[i]:
    if(abs(p)==2 or a==s)and not b[n]:m.append(((i,n),()))
 return m,0
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+(r&1)
   if abs(p)==1:
    d=r if p>0 else 7-r;v=100+d*d//2+3*d+(8 if d==0 else 0)
   else:v=200+2*(6-(abs(2*f-7)+abs(2*r-7))//2)
   t+=v if p>0 else -v
 return t*s
N=[0];T={};K={};H={};L=18000
def do(b,m):
 p,c=m;v=b[p[0]];b[p[0]]=0;z=[]
 for x in c:z.append(b[x]);b[x]=0
 k=abs(v)==1 and(p[-1]//4==7 if v>0 else p[-1]//4==0)
 b[p[-1]]=2*(1 if v>0 else -1) if k else v
 return v,z
def un(b,m,z):
 p,c=m;v,u=z;b[p[-1]]=0
 for x,y in zip(c,u):b[x]=y
 b[p[0]]=v
def sr(b,s,d,al,be,pl):
 N[0]+=1
 if N[0]>L:raise ValueError
 ms,cp=gn(b,s)
 if not ms:return -10000+pl
 if d<=0:
  if not cp:return ev(b,s)
  if pl>60:return ev(b,s)
 y=(tuple(b),s);e=T.get(y)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 a0=al;bv=-10**9;bm=0
 ms.sort(key=lambda m:-(len(m[1])*20+(12 if abs(b[m[0][0]])==1 and(m[0][-1]//4==7 if s>0 else m[0][-1]//4==0)else 0)+(40 if e and m==e[3] else 0)+(30 if K.get(pl)==m else 0)+H.get((m[0][0],m[0][-1]),0)))
 for m in ms:
  z=do(b,m);v=-sr(b,-s,d-1,-be,-al,pl+1);un(b,m,z)
  if v>bv:bv=v;bm=m
  if bv>al:al=bv
  if al>=be:
   if not m[1]:
    K[pl]=m;g=(m[0][0],m[0][-1]);H[g]=H.get(g,0)+1
   break
 if bv<=a0:fl=2
 elif bv>=be:fl=1
 else:fl=0
 if len(T)>200000:T.clear()
 T[y]=(d,bv,fl,bm)
 return bv
def best(b,s,lg):
 ms=[]
 for mv in lg:
  pa=tuple(ix(mv[i:i+2])for i in range(0,len(mv),2));ca=[]
  for a,z in zip(pa,pa[1:]):
   if abs(z//4-a//4)==2:
    r1=a//4;f1=(a%4)*2+(r1&1);r2=z//4;f2=(z%4)*2+(r2&1);rm=(r1+r2)//2;fm=(f1+f2)//2
    ca.append(rm*4+(fm-(rm&1))//2)
  ms.append((pa,tuple(ca)))
 if len(ms)==1:return lg
 od=list(range(len(ms)));N[0]=0;o=b[:]
 try:
  for d in(2,4,6,8,10,12):
   al=-10**9;vs=[0]*len(ms)
   for k in od:
    z=do(b,ms[k]);v=-sr(b,-s,d-1,-10**9,-al,1);un(b,ms[k],z);vs[k]=v
    if v>al:al=v
   od.sort(key=lambda k:-vs[k])
 except ValueError:b[:]=o
 return [lg[k] for k in od]
def post(p,bo):
 q=R.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception:return None
M={".":0,"b":1,"B":2,"w":-1,"W":-2}
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if not g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   f=g["position"].split();b=[M[c]for c in f[0]];s=1 if f[1]=="b" else -1;lg=g["legal_moves"];mv=None
   for c in best(b,s,lg):
    h=post("/move",{"game":g["game"],"move":c})
    if h:g=h;mv=c;break
   if not mv:sys.exit("move failed")
  print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
