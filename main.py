import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
R=[i//4 for i in range(32)];F=[(i%4)*2+i//4%2 for i in range(32)]
S=[[-1]*4 for _ in range(32)];L=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=R[s],F[s]
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[s][d]=x*4+y//2
   x+=a;y+=b
   if 0<=x<8 and 0<=y<8:L[s][d]=x*4+y//2
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def N(s):return "abcdefgh"[F[s]]+str(R[s]+1)
def J(b,s,p,d,pa,cp,out):
 r=R[s];far=7 if d==0 else 0;g=0
 for k in range(4):
  if p==1 and k>1:continue
  if p==3 and k<2:continue
  m,l=S[s][k],L[s][k]
  if m<0 or l<0 or b[l]:continue
  q=b[m]
  if not q or (q-1)//2==d:continue
  g=1;b[s]=0;b[m]=0;b[l]=p
  if p in(1,3)and R[l]==far:out.append((pa+(l,),cp+(m,)))
  elif not J(b,l,p,d,pa+(l,),cp+(m,),out):out.append((pa+(l,),cp+(m,)))
  b[l]=0;b[m]=q;b[s]=p
 return g
def G(b,d):
 c=[];o=[]
 for s in range(32):
  p=b[s]
  if p and (p-1)//2==d:
   J(b,s,p,d,(s,),(),c)
   for k in range(4):
    if p==1 and k>1:continue
    if p==3 and k<2:continue
    t=S[s][k]
    if t>=0 and not b[t]:o.append(((s,t),()))
 return c or o
# king=200; v3: PVS null-window search (yardstick W4 D44 L0 vs v2 over 48 games)
PS=[[0]*5 for _ in range(32)]
for i in range(32):
 c=4 if 2<=F[i]<=5 and 2<=R[i]<=5 else 0
 PS[i][1]=100+5*R[i]+(6 if R[i]==0 else 0)+c;PS[i][2]=200+c;PS[i][3]=-100-5*(7-R[i])-(6 if R[i]==7 else 0)-c;PS[i][4]=-200-c
EV=[0]
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=PS[i][p]
 return s
def A(b,m):
 s0,s1,cp=m[0][0],m[0][-1],m[1];p=b[s0];sv=[b[x] for x in cp];b[s0]=0
 w=(p==1 and R[s1]==7)or(p==3 and R[s1]==0)
 n=2 if w and p==1 else 4 if w and p==3 else p
 d=PS[s1][n]-PS[s0][p]
 for x in cp:d-=PS[x][b[x]];b[x]=0
 b[s1]=n;EV[0]+=d
 return s0,s1,cp,sv,p,d
def Z(b,u):
 s0,s1,cp,sv,p,d=u;b[s1]=0;EV[0]-=d
 for x,q in zip(cp,sv):b[x]=q
 b[s0]=p
Nn=[0];LIM=15000;TT={};W=10**6;K=[[0,0] for _ in range(64)];H=[0]*1024
def V(b,d,dep,a,be,pl):
 Nn[0]+=1
 if Nn[0]>LIM:raise StopIteration
 k=(bytes(b),d);e=TT.get(k)
 if e and e[0]>=dep:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=G(b,d)
 if not ms:return -W+pl
 if dep<=0:
  v=EV[0]+4 if d==0 else -EV[0]+4
  if not ms[0][1]:return v
  for m in ms:
   u=A(b,m);v=max(v,-V(b,1-d,0,-be,-a,pl+1));Z(b,u);a=max(a,v)
   if a>=be:break
  return v
 bm=e[3] if e else 0;kl=K[pl] if pl<64 else (0,0)
 ms.sort(key=lambda m:(m!=bm,m not in kl,-H[m[0][0]*32+m[0][-1]],-len(m[1])))
 be2=-W;bm=ms[0];a0=a
 for i,m in enumerate(ms):
  u=A(b,m)
  if i:v=-V(b,1-d,dep-1,-a-1,-a,pl+1)
  else:v=-V(b,1-d,dep-1,-be,-a,pl+1)
  if i and a<v<be:v=-V(b,1-d,dep-1,-be,-a,pl+1)
  Z(b,u)
  if v>be2:be2=v;bm=m
  a=max(a,v)
  if a>=be:
   if not m[1] and pl<64:
    H[m[0][0]*32+m[0][-1]]+=dep*dep
    if m!=K[pl][0]:K[pl][1]=K[pl][0];K[pl][0]=m
   break
 f=1 if be2>=be else 2 if be2<=a0 else 0
 if e is None or dep>e[0]:TT[k]=(dep,be2,f,bm)
 return be2
def C(pos,lg):
 b=[ ".bBwW".index(c) for c in pos.split()[0]];d=0 if pos.split()[1]=="b" else 1
 EV[0]=E(b)
 ms=G(b,d)
 if len(ms)==1:return "".join(N(s) for s in ms[0][0])
 es=set(lg);best=None;Nn[0]=0;TT.clear()
 try:
  for dep in range(1,12):
   cur=None;a=-W
   for m in ms:
    u=A(b,m);v=-V(b,1-d,dep-1,-W,-a,1);Z(b,u)
    if v>a:a=v;cur=m
   best=cur
 except StopIteration:pass
 mv="".join(N(s) for s in (best or ms[0])[0])
 return mv if mv in es else lg[0]
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
