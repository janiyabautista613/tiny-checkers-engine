import json,os
from urllib.request import Request,urlopen
U=os.environ['MAKEFUN_ENV_URL']
N,K,M=12000,275,10**5
S=[-1]*128
J=[-1]*128
def I(r,f):return r*4+(f-r%2)//2 if(0<=r<8)*(0<=f<8)else-1
for q in range(32):
 r=q//4;f=(q&3)*2+r%2
 for d in range(4):
  a=1 if d<2 else-1;b=-1 if d%2==0 else 1
  S[q*4+d]=I(r+a,f+b);J[q*4+d]=I(r+2*a,f+2*b)
C=(0xF0000000,15)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
B=W=G=D=T=Y=L=Z=0
H={}
W2=[[0]*64 for _ in range(65)]
R=[None]*65
def g(p):
 global B,W,G,D
 u=B if D==0 else W
 t=W if D==0 else B
 o=B|W
 w=C[D]
 d=0 if D==0 else 2
 n=0
 m=u
 while m:
  l=m&-m
  q=l.bit_length()-1
  m^=l
  k=G&l
  n=j(q,q,k,0 if k else d,3 if k else d+1,o^l,t,0,w,p,n)
 if n:return n
 m=u
 while m:
  l=m&-m
  q=l.bit_length()-1
  m^=l
  k=G&l
  e=3 if k else d+1
  for z in range(0 if k else d,e+1):
   y=S[q*4+z]
   if y>=0 and not(o>>y)&1:
    W2[p][n]=q|(y<<5)|(1024 if not k and(w>>y)&1 else 0)
    n+=1
 return n
def j(a,q,k,d,e,o,t,n,w,p,c):
 z=0
 for x in range(d,e+1):
  y=J[q*4+x]
  if y<0 or(o>>y)&1:continue
  v=S[q*4+x]
  if not(t>>v)&1:continue
  z=1
  s=n|(1<<v)
  if not k and(w>>y)&1:
   W2[p][c]=a|(y<<5)|1024|(s<<11)
   c+=1
  else:c=j(a,y,k,d,e,o^(1<<v),t^(1<<v),s,w,p,c)
 if not z and n:
  W2[p][c]=a|(q<<5)|(n<<11)
  c+=1
 return c
def e():
 a=b=0
 for m,s in((B,1),(W,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l
   if G&l:a+=s*K;b+=s*(Q[q] if s>0 else Q[31-q])
   else:a+=s*100;b+=s*(P[q] if s>0 else P[31-q])
 c=(B|W).bit_count()
 s=a+b+a*(24-c)//96+4
 return s if D==0 else -s
def k(mv,cp,p):
 global B,W,G,D,T,Y
 R[p]=(B,W,G,D,T)
 f=mv&31
 t=(mv>>5)&31
 v=G&(1<<f)
 n=v or(mv>>10)&1
 if D==0:
  B=B^(1<<f)|(1<<t)
  W&=~cp
 else:
  W=W^(1<<f)|(1<<t)
  B&=~cp
 G&=~cp
 if v:G^=(1<<f)|(1<<t)
 elif n:G|=1<<t
 T=0 if cp else T+1
 D^=1
 Y+=1
def u(p):
 global B,W,G,D,T,Y
 B,W,G,D,T=R[p]
 Y-=1
def f(d,a,b,p):
 global L,Z
 L+=1
 if L>=N:Z=1;return 0
 if T>=40 or Y>=400:return 0
 n=g(p)
 if n==0:return -M+p
 if p>=64 or(d<=0 and W2[p][0]<2048):return e()
 if d<0:d=0
 y=B|(W<<32)|(G<<64)|(D<<96)|(T<<97)
 s=H.get(y)
 if s and s[1]>=d and(s[2]==1 or(s[2]==2 and s[0]>=b)or(s[2]==3 and s[0]<=a)):return s[0]
 t1=s[3] if s else-1
 o(p,n,t1)
 A2=W2[p]
 a0=a
 z=-M-1
 bm=A2[0]
 for i in range(n):
  v=A2[i]
  mv=v&2047
  cp=v>>11
  k(mv,cp,p)
  sc=-f(d-1,-b,-a,p+1)
  u(p)
  if Z:return 0
  if sc>z:
   z=sc
   bm=v
  if sc>a:a=sc
  if a>=b:break
 H[y]=(z,d,3 if z<=a0 else 2 if z>=b else 1,bm)
 return z
def o(p,n,t1):
 A2=W2[p]
 s=[0]*n
 for i in range(n):
  v=A2[i]
  c=v>>11
  if v==t1:s[i]=1<<24
  elif c:s[i]=(1<<22)+100*c.bit_count()+50*(c&G).bit_count()+((v>>10)&1)
  elif(v>>10)&1:s[i]=1<<21
 z=sorted(range(n),key=s.__getitem__,reverse=True)
 W2[p][:n]=[A2[i] for i in z]
def r(b,w,kg,d,t,y):
 global B,W,G,D,T,Y,L,Z
 B,W,G,D,T,Y=b,w,kg,d,t,y
 n=g(0)
 if n==0:return None
 if n==1:return W2[0][0]
 v=[[W2[0][i],0]for i in range(n)]
 z=v[0][0]
 if len(H)>4e5:H.clear()
 L=0
 for dd in range(1,65):
  Z=0
  a=-M-1
  for w in v:
   k(w[0]&2047,w[0]>>11,0)
   sc=-f(dd-1,-M-1,-a,1)
   u(0)
   if Z:break
   w[1]=sc
   if sc>a:a=sc
  if Z:break
  v.sort(key=lambda w:-w[1])
  z=v[0][0]
  if v[0][1]>=M-200:break
 return z
def p2(t,o):
 q=Request(U+t,data=json.dumps(o).encode())
 try:
  with urlopen(q) as s:return json.load(s)
 except Exception:return{}
def px(s):return(int(s[1])-1)*4+(ord(s[0])-97-((int(s[1])-1)&1))//2
def ch(pos,legal,pl):
 b=w=k=0
 v=pos.split()
 for i,c in enumerate(v[0]):
  if c=='.':continue
  x=1<<i
  if c in'bB':b|=x
  else:w|=x
  if c.isupper():k|=x
 s=0 if v[1]=='b' else 1
 q=int(v[2])
 z=r(b,w,k,s,q,pl)
 if z is None:return legal[0]
 f2,t2=z&31,(z>>5)&31
 return next((mv for mv in legal if px(mv[:2])==f2 and px(mv[-2:])==t2),legal[0])
while 1:
 E=p2('/game',{})
 if E.get('status')in('done','error'):break
 while E.get('status')=='your_move':
  try:mv=ch(E['position'],E['legal_moves'],E['plies'])
  except Exception:mv=E['legal_moves'][0]
  E=p2('/move',{'game':E['game'],'move':mv})
