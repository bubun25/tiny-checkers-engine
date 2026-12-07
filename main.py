import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,d):
 q=R.Request(E+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as s:return json.load(s)
 except Exception as e:sys.exit(str(e))
def F(i):return (i%4)*2+(i//4)%2
def K(i):return i//4
def N(f,r):return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
def nm(i):return "abcdefgh"[F(i)]+str(K(i)+1)
def jumps(b,s,d,p,c,m):
 f=F(s);r=K(s);g=0
 for a,e in ((-1,1),(1,1),(-1,-1),(1,-1)):
  if b[s] in(1,-1) and e*d<0:continue
  x=N(f+a,r+e);y=N(f+2*a,r+2*e)
  if x>=0 and y>=0 and b[x]*d<0 and b[y]==0:
   g=1;v=b[:];v[x]=0;v[y]=v[s];v[s]=0
   if(d>0 and K(y)==7)or(d<0 and K(y)==0):v[y]=d*2;m.append((p+(y,),c+(x,)))
   else:jumps(v,y,d,p+(y,),c+(x,),m)
 if not g and len(p)>1:m.append((p,c))
def gen(b,d):
 c=[]
 for s in range(32):
  if b[s]*d>0:jumps(b,s,d,(s,),(),c)
 if c:return c
 t=[]
 for s in range(32):
  if b[s]*d<=0:continue
  f=F(s);r=K(s)
  for a,e in ((-1,1),(1,1),(-1,-1),(1,-1)):
   if b[s] in(1,-1) and e*d<0:continue
   x=N(f+a,r+e)
   if x>=0 and b[x]==0:t.append(((s,x),()))
 return t
def apply(b,m):
 v=b[:];p,c=m
 for i in range(1,len(p)):v[p[i]]=v[p[i-1]];v[p[i-1]]=0
 for x in c:v[x]=0
 l=p[-1]
 if v[l]==1 and K(l)==7:v[l]=2
 if v[l]==-1 and K(l)==0:v[l]=-2
 return v
def ev(b):
 s=0
 for i,v in enumerate(b):
  if not v:continue
  w=130 if abs(v)==2 else 100
  if abs(v)==1:
   a=K(i) if v>0 else 7-K(i);w+=a*4+(3-abs(F(i)-3.5))*2
  else:w+=(3-abs(F(i)-3.5))+(3-abs(K(i)-3.5))
  s+=w*(1 if v>0 else -1)
 return s
ND=[0]
TT={}
def srch(b,d,al,be,sd,dep):
 ND[0]+=1
 if ND[0]>20000:raise TimeoutError
 if dep==0:return sd*ev(b)
 ms=gen(b,sd)
 if not ms:return -10000-dep
 ms.sort(key=lambda m:-len(m[1]))
 t=TT.get((tuple(b),sd))
 if t and t in ms:ms.remove(t);ms.insert(0,t)
 best=-10**9;bm=ms[0]
 for m in ms:
  v=-srch(apply(b,m),d,-be,-al,-sd,dep-1)
  if v>best:best=v;bm=m
  if best>al:al=best
  if al>=be:break
 TT[(tuple(b),sd)]=bm
 return best
def parse(pos):
 f=pos.split();b=[]
 for ch in f[0]:b.append({'b':1,'B':2,'w':-1,'W':-2}.get(ch,0))
 return b,1 if f[1]=='b' else -1
def choose(pos,legal):
 b,sd=parse(pos);ms=gen(b,sd)
 if not ms:return legal[0]
 ND[0]=0;best=ms[0]
 for dep in range(1,10):
  try:
   bv=-10**9;bm=best
   for m in ms:
    v=-srch(apply(b,m),0,-10**9,10**9,-sd,dep-1)
    if v>bv:bv=v;bm=m
   best=bm
  except TimeoutError:break
 s="".join(nm(x) for x in best[0])
 return s if s in legal else legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
