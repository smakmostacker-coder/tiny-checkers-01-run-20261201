import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;R=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,f2=r+dr,f+df
  R.append(r2*4+(f2-r2%2)//2 if 0<=r2<8 and 0<=f2<8 else -1)
 N.append(R)
TT={};ND=[0];BUD=30000
def ds(p,s):
 return range(4) if abs(p)==2 else (0,1) if s>0 else (2,3)
def jp(b,i,p,s,pa,ac):
 ex=0
 for d in ds(p,s):
  m=N[i][d]
  if m<0 or b[m]*s>=0:continue
  l=N[m][d]
  if l<0 or b[l]:continue
  ex=1;v=b[m];b[m]=0;b[i]=0;r=l//4
  if abs(p)==1 and r==(7 if s>0 else 0):
   b[l]=p*2;ac.append(pa+(l,));b[l]=0
  else:
   b[l]=p;jp(b,l,p,s,pa+(l,),ac);b[l]=0
  b[m]=v;b[i]=p
 if not ex and len(pa)>1:ac.append(pa)
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,p,s,(i,),c)
 if c:return c,1
 q=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  for d in ds(p,s):
   l=N[i][d]
   if l>=0 and not b[l]:q.append((i,l))
 return q,0
def ev(b,s):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i//4;f=(i%4)*2+r%2;u=100 if abs(p)==1 else 130;d=1 if p*s>0 else -1;m+=u*d
  if abs(p)==1:u+=(r if p>0 else 7-r)*3+(4 if 2<=f<=5 else 0)+(6 if r==(0 if p>0 else 7) else 0)
  else:u+=3*(min(f,7-f)+min(r,7-r))-6
  t+=u*d
 return t+m*(24-n)//96
def do(b,m,s):
 p=b[m[0]];b[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:b[(a+z)//2+(a//4)%2]=0
 r=m[-1]//4
 if abs(p)==1 and r==(7 if s>0 else 0):p*=2
 b[m[-1]]=p
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BUD:raise TimeoutError
 k=(bytes([x+2 for x in b]),s)
 e=TT.get(k)
 if e and e[0]>=d:
  sc=e[1]
  if e[2]==0:return sc
  if e[2]==1:a=max(a,sc)
  else:be=min(be,sc)
  if a>=be:return sc
 if d<=0:return qs(b,s,a,be,8)
 ms,cp=gen(b,s)
 if not ms:return -9999+pl
 if cp:ms.sort(key=len,reverse=True)
 else:ms.sort(key=lambda m:-s*(m[1]//4))
 if e and e[3] and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 bs=None;fl=2;al=a
 for m in ms:
  sv=b[:]
  do(b,m,s)
  sc=-sr(b,-s,d-1,-be,-al,pl+1)
  b[:]=sv
  if sc>al:al=sc;bs=m
  if al>=be:fl=1;break
 TT[k]=(d,al,0 if bs is not None and al>a and al<be else fl,bs)
 return al
def qs(b,s,a,be,qd):
 ND[0]+=1
 if ND[0]>BUD:raise TimeoutError
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 if qd<=0:return a
 ms,cp=gen(b,s)
 if not ms:return -9999
 if not cp:return a
 ms.sort(key=len,reverse=True)
 for m in ms:
  sv=b[:]
  do(b,m,s)
  sc=-qs(b,-s,-be,-a,qd-1)
  b[:]=sv
  if sc>a:a=sc
  if a>=be:return be
 return a
def root(b,s):
 ms,cp=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];bd=1;ND[0]=0;sv0=b[:]
 while bd<=14:
  try:
   al=-99999
   for m in (sorted(ms,key=len,reverse=True) if cp else sorted(ms,key=lambda m:-s*(m[1]//4))):
    sv=b[:]
    do(b,m,s)
    sc=-sr(b,-s,bd-1,-99999,-al,1)
    b[:]=sv
    if sc>al:al=sc;bm=m
   bd+=1
  except TimeoutError:
   b[:]=sv0
   break
 return bm
def post(p,body):
 r=u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:
  sys.exit(f"{p}: {e}")
def bdof(pos):
 b={}
 for i,c in enumerate(pos.split()[0]):
  r=i//4;f=(i%4)*2+r%2
  b[F[f]+str(r+1)]=c
 return b
def choose(pos,legal):
 v={".":0,"b":1,"B":2,"w":-1,"W":-2}
 s=1 if pos.split()[1]=="b" else -1
 b=[v[c] for c in pos.split()[0]]
 m=root(b,s)
 mvstr="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in m)
 if mvstr not in legal:
  bo=bdof(pos)
  def rk(x):
   pa=[x[i:i+2] for i in range(0,len(x),2)];pc=bo[pa[0]]
   jm=len(pa)-1 if abs(int(pa[1][1])-int(pa[0][1]))==2 else 0
   far="8" if pc=="b" else "1" if pc=="w" else None
   return (-jm,not(far and pa[-1][1]==far),pc.isupper())
  return min(legal,key=rk)
 return mvstr
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
