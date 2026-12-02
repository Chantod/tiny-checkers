import json as k,os,urllib.request as w
T=[-1]*128;U=[-1]*128;V=[0]*32;Z=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 V[q]=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f%7==0)+(8 if r==0 and f%4==2 else 4 if r==0 and f==4 else 0);Z[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a=(1,1,-1,-1)[d];b=(-1,1,-1,1)[d];x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:T[q*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:U[q*4+d]=x*4+(y>>1)
C=(15<<28,15);M=10**5;N=[0,0];D={};L=[0]*256
def I(x):
 while x:
  b=x&-x;x^=b;yield b.bit_length()-1
def E(B,W,K,s):
 t=0;p=0;n=0
 for q in I(B):
  n+=1
  if K>>q&1:t+=160;p+=Z[q]
  else:t+=100;p+=V[q]
 for q in I(W):
  n+=1
  if K>>q&1:t-=160;p-=Z[31-q]
  else:t-=100;p-=V[31-q]
 v=t+p+t*(24-n)//96
 return v*(1,-1)[s]
def F(q,a,g,e,l,o,t,c,n,w):
 y=0
 for d in range(e,l+1):
  h=U[q*4+d]
  if h<0 or o>>h&1:continue
  m=T[q*4+d]
  if not t>>m&1:continue
  y=1;v=c|(1<<m)
  if not g and w>>h&1:n.append((a|(h<<5)|1024,v))
  else:F(h,a,g,e,l,o^(1<<m),t^(1<<m),v,n,w)
 if not y and c:n.append((a|(q<<5),c))
def G(u,t,K,s):
 o=[];n=C[s];a=0 if s==0 else 2
 for q in I(u):
  if K>>q&1:F(q,q,1,0,3,u|t,t,0,o,n)
  else:F(q,q,0,a,a+1,u|t,t,0,o,n)
 if o:return o,1
 for q in I(u):
  e=(0,3) if K>>q&1 else (a,a+1)
  for d in range(e[0],e[1]+1):
   y=T[q*4+d]
   if y>=0 and not (u|t)>>y&1:o.append((q|(y<<5)|1024*(not K>>q&1 and n>>y&1),0))
 return o,0
def X(B,W,K,s,x,z):
 fr=x&31;to=(x>>5)&31;cr=x>>10&1
 if s==0:B2=B^(1<<fr)|(1<<to);W2=W&~z
 else:W2=W^(1<<fr)|(1<<to);B2=B&~z
 K2=K&~z
 if K>>fr&1:K2^=(1<<fr)|(1<<to)
 elif cr:K2|=1<<to
 return B2,W2,K2
def A(B,W,K,s,d,a,b,p,q,g):
 N[0]+=1
 if N[0]>=N[1]:return 0
 if q>=40:return 0
 u,v=(B,W) if s==0 else (W,B)
 m,c=G(u,v,K,s)
 if not m:return -M+p
 if g>=400:return 0
 if d<=0 and not c:return E(B,W,K,s)
 e=D.get((B,W,K,s,q));t=-1;f=0
 if e:
  _,z,_,t,f=e
  if e[0]>=d:
   if e[2]==1:return z
   if e[2]==2 and z>=b:return z
   if e[2]==3 and z<=a:return z
 m.sort(key=lambda y:(1<<30) if y[0]==t and y[1]==f else (1<<29)+100*y[1].bit_count()+60*(y[1]&K).bit_count()+(y[0]>>10&1) if y[1] else (1<<28) if y[0]>>10&1 else (1<<27) if y[0]==L[p*2] else (1<<27)-1 if y[0]==L[p*2+1] else 0,reverse=True)
 a0=a;j=-M-1;bm,bc=m[0]
 for x,z in m:
  B2,W2,K2=X(B,W,K,s,x,z)
  y=-A(B2,W2,K2,s^1,d-1,-b,-a,p+1,0 if z else q+1,g+1)
  if N[0]>=N[1]:return 0
  if y>j:j=y;bm=x;bc=z
  if y>a:a=y
  if a>=b:
   if not z and not x>>10&1:
    if L[p*2]!=x:L[p*2+1]=L[p*2];L[p*2]=x
   break
 D[(B,W,K,s,q)]=(d,j,3 if j<=a0 else 2 if j>=b else 1,bm,bc)
 return j
def R(B,W,K,s,q,g,z):
 m,c=G(B if s==0 else W,W if s==0 else B,K,s)
 if len(m)==1:return m[0]
 o=[(x,y,0) for x,y in m];b=o[0];N[:]=0,z
 for d in range(1,11):
  a=-M-1;ok=1
  for i,(x,y,_) in enumerate(o):
   B2,W2,K2=X(B,W,K,s,x,y)
   v=-A(B2,W2,K2,s^1,d-1,-M-1,-a,1,0 if y else q+1,g+1)
   if N[0]>=z:ok=0;break
   o[i]=(x,y,v)
   if v>a:a=v
  if not ok:break
  o.sort(key=lambda e:-e[2]);b=o[0]
 return b[:2]
def Q(t):
 a,b,c=t.split();B=W=K=0
 for i,ch in enumerate(a):
  j='bBwW'.find(ch)
  if j>=0:
   if j<2:B|=1<<i
   else:W|=1<<i
   if j&1:K|=1<<i
 return B,W,K,0 if b=='b' else 1,int(c)
def P(fr,to,c,B,W,K,s):
 if not c:return [fr,to]
 u=B if s==0 else W;v=W if s==0 else B;n=C[s];g=K>>fr&1;a=0 if g else (0 if s==0 else 2);e=3 if g else a+1;o=(u|v)^(1<<fr)
 def h(q,l,w,path):
  for d in range(a,e+1):
   y=U[q*4+d]
   if y<0 or w>>y&1:continue
   m=T[q*4+d]
   if not l>>m&1:continue
   if l==(1<<m):
    if y==to:return path+[y]
    continue
   if not g and n>>y&1:continue
   r=h(y,l^(1<<m),w^(1<<m),path+[y])
   if r:return r
 return h(fr,c,o,[fr])
O=os.getenv("MAKEFUN_ENV_URL") or os._exit(1)
def p(a,b):
 return k.load(w.urlopen(w.Request(O+a,data=k.dumps(b).encode())))
while True:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,s,q=Q(g["position"]);n=(B|W).bit_count()
  z=(10000,12000,25000)[(n<=18)+(n<=12)]
  x,y=R(B,W,K,s,q,g["plies"],z);fr=x&31;to=(x>>5)&31
  mv="".join(chr(97+(t&3)*2+(t//4&1))+str(t//4+1) for t in P(fr,to,y,B,W,K,s))
  g=p("/move",{"game":g["game"],"move":mv})
