import json,os,sys,urllib.request,urllib.error
R=(1,1,-1,-1);F=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[q][d]=a*4+(b>>1)
  a=r+2*R[d];b=f+2*F[d]
  if 0<=a<8 and 0<=b<8:J[q][d]=a*4+(b>>1)
def B(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def C(x):return bin(x).count("1")
def G(m,n,o,p,k):
 u,v=(m,n)if k else(o,p);w,x=(o,p)if k else(m,n);z=u|v|w|x;E=w|x;D=[]
 def H(s,t,c,a,h):
  f=0
  for d in(range(4)if t else(range(2)if k else range(2,4))):
   y=S[s][d];l=J[s][d]
   if y<0 or l<0:continue
   if not(E>>y)&1 or(a>>y)&1:continue
   if(c>>l)&1:continue
   f=1;g=(not t)and(l>=28 if k else l<4);b=a|1<<y
   if g:D.append((h+(l,),b,1))
   else:H(l,t,c&~(1<<y),b,h+(l,))
  if not f and len(h)>1:D.append((h,a,0))
 for s in B(u|v):H(s,(v>>s)&1==1,z&~(1<<s),0,(s,))
 return D
def M(m,n,o,p,k):
 a=G(m,n,o,p,k)
 if a:return a,1
 u,v=(m,n)if k else(o,p);z=m|n|o|p;D=[]
 for s in B(u|v):
  t=(v>>s)&1==1
  for d in(range(4)if t else(range(2)if k else range(2,4))):
   y=S[s][d]
   if y>=0 and not(z>>y)&1:D.append(((s,y),0,(not t)and(y>=28 if k else y<4)))
 return D,0
def A(m,n,o,p,k,v):
 s,e,c=v[0][0],v[0][-1],v[1]
 if k:
  t=(n>>s)&1==1;m&=~(1<<s);n&=~(1<<s);o&=~c;p&=~c
  if v[2]or t:n|=1<<e
  else:m|=1<<e
 else:
  t=(p>>s)&1==1;o&=~(1<<s);p&=~(1<<s);m&=~c;n&=~c
  if v[2]or t:p|=1<<e
  else:o|=1<<e
 return m,n,o,p
def E(m,n,o,p,k):
 s=100*(C(m)-C(o))+175*(C(n)-C(p))
 for q in B(m):s+=(q>>2)*6
 for q in B(o):s-=(7-(q>>2))*6
 for q in B(n):s+=4
 for q in B(p):s-=4
 return s if k else-s
N=[0];T={};W=[None];L=20000
def O(v,t):
 def k(x):return(0 if x==t else 1,-C(x[1]),-1 if x[2]else 0)
 return sorted(v,key=k)
def Q(m,n,o,p,k,a,b,c,y):
 N[0]+=1
 if N[0]>L:raise TimeoutError
 if c>=40 or y>30:return E(m,n,o,p,k)
 s=E(m,n,o,p,k)
 if s>=b:return b
 if s>a:a=s
 d=G(m,n,o,p,k)
 if not d:return a
 d.sort(key=lambda x:-C(x[1]))
 for v in d:
  z=-Q(*A(m,n,o,p,k,v),not k,-b,-a,0,y+1)
  if z>a:a=z
  if a>=b:break
 return a
def S2(m,n,o,p,k,d,a,b,c,y):
 N[0]+=1
 if N[0]>L:raise TimeoutError
 if c>=40:return 0
 if d<=0:return Q(m,n,o,p,k,a,b,c,y)
 e=(m,n,o,p,k,d);t=T.get(e);x=t[2]if t else None
 if t and t[0]>=d:
  if t[1]==0:return t[3]
  if t[1]==1 and t[3]>=b:return t[3]
  if t[1]==2 and t[3]<=a:return t[3]
 v,_=M(m,n,o,p,k)
 if not v:return-100000+y
 v=O(v,x);j=-10**9;w=v[0];z=a
 for mv in v:
  g=-S2(*A(m,n,o,p,k,mv),not k,d-1,-b,-z,0 if mv[1]else c+1,y+1)
  if g>j:
   j=g;w=mv
   if y==0:W[0]=mv
  if g>z:z=g
  if z>=b:break
 f=0 if a<j<b else(1 if j>=b else 2)
 if len(T)<200000:T[e]=(d,f,w,j)
 return j
def K(m,n,o,p,k,c):
 v,_=M(m,n,o,p,k)
 if len(v)==1:return v[0]
 N[0]=0;T.clear();W[0]=v[0]
 for d in range(1,13):
  s=W[0]
  try:S2(m,n,o,p,k,d,-10**9,10**9,c,0)
  except TimeoutError:W[0]=s;break
 return W[0]
V="abcdefgh"
def Y(s):
 r=s>>2;f=(s&3)*2+(r&1);return V[f]+str(r+1)
def P(t):
 a=t.split();m=n=o=p=0
 for i,ch in enumerate(a[0]):
  if ch=='b':m|=1<<i
  elif ch=='B':n|=1<<i
  elif ch=='w':o|=1<<i
  elif ch=='W':p|=1<<i
 return m,n,o,p,a[1]=='b',int(a[2])
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def H2(q,y):
 r=urllib.request.Request(U+q,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as z:return json.load(z)
 except urllib.error.HTTPError as e:sys.exit(q+": HTTP "+str(e.code))
while True:
 g=H2("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m,n,o,p,k,c=P(g["position"])
  mv=K(m,n,o,p,k,c)
  t="".join(Y(s)for s in mv[0])
  if t not in g["legal_moves"]:t=g["legal_moves"][0]
  g=H2("/move",{"game":g["game"],"move":t})
 print("game "+str(g["game"])+": "+str(g["outcome"]),file=sys.stderr)
print("done: "+str(g.get("wins"))+" won, "+str(g.get("draws"))+" drawn, "+str(g.get("losses"))+" lost",file=sys.stderr)
