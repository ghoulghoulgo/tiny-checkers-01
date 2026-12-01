import json,os,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
FL="abcdefgh"
NB=[]
for i in range(32):
 r,p=i//4,i%4;f=2*p+(r&1);w=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,f2=r+dr,f+df
  w.append(r2*4+(f2-(r2&1))//2 if 0<=r2<8 and 0<=f2<8 else -1)
 NB.append(w)
NM=[FL[2*(i%4)+(i//4&1)]+str(i//4+1)for i in range(32)]
MV=[100+7*(i//4)+(12 if i//4==6 else 0)+(6 if i<4 else 0)+(3 if 2<=2*(i%4)+(i//4&1)<=5 else 0)for i in range(32)]
KV=[175+(8 if 8<=i<24 else 0)for i in range(32)]
def gen(b,s):
 cp,qt=[],[]
 for i in range(32):
  pc=b[i]
  if pc*s<=0:continue
  drs=(0,1,2,3)if abs(pc)==2 else(0,1)if pc>0 else(2,3)
  st=[]
  def dfs(pos,path,cap):
   for d in drs:
    m=NB[pos][d]
    if m<0:continue
    l=NB[m][d]
    if l<0 or b[l]or not b[m]or b[m]*s>0:continue
    p2,tk=b[pos],b[m];b[l],b[pos],b[m]=p2,0,0
    if(p2==1 and l>=28)or(p2==-1 and l<4):st.append((path+[l],cap+[(m,tk)]))
    else:
     n0=len(st);dfs(l,path+[l],cap+[(m,tk)])
     if len(st)==n0:st.append((path+[l],cap+[(m,tk)]))
    b[pos],b[m],b[l]=p2,tk,0
  dfs(i,[i],[])
  if st:cp+=st
  else:
   for d in drs:
    t=NB[i][d]
    if t>=0 and not b[t]:qt.append(([i,t],[]))
 return cp or qt
def do(b,mv):
 path,cap=mv;pc=b[path[0]];b[path[0]]=0
 for m,tk in cap:b[m]=0
 e=path[-1];n=pc
 if pc==1 and e>=28:n=2
 elif pc==-1 and e<4:n=-2
 b[e]=n
 return mv,pc
def undo(b,st):
 mv,pc=st;path,cap=mv;b[path[-1]]=0;b[path[0]]=pc
 for m,tk in cap:b[m]=tk
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=MV[i]
  elif p==2:s+=KV[i]
  elif p==-1:s-=MV[31-i]
  elif p:s-=KV[31-i]
 return s
M=100000;CAP=10000;TT={};nd=[0]
class X(Exception):pass
def sr(b,s,dep,a,be,ncp,ply):
 nd[0]+=1
 if nd[0]>CAP:raise X
 if ncp>=40:return 0
 mv=gen(b,s)
 if not mv:return -M+ply
 ic=bool(mv[0][1])
 if dep<=0 and not ic:return s*ev(b)
 key=None;t=None
 if dep>=3:
  key=(tuple(b),s);t=TT.get(key)
  if t and t[0]>=dep:
   if t[2]==0:return t[1]
   if t[2]==1:a=max(a,t[1])
   else:be=min(be,t[1])
   if a>=be:return t[1]
 if ic:mv.sort(key=lambda m:-sum(abs(x)for _,x in m[1]))
 if t and t[3]in mv:mv.remove(t[3]);mv.insert(0,t[3])
 a0=a;best=-M-1;bm=mv[0];ndp=dep-1 if dep>0 else 0
 for m in mv:
  st=do(b,m);v=-sr(b,-s,ndp,-be,-a,0 if m[1]else ncp+1,ply+1);undo(b,st)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 if key:TT[key]=(dep,best,1 if best>=be else 2 if best<=a0 else 0,bm)
 return best
def pick(b,s,ncp):
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 TT.clear();nd[0]=0;best=mv[0];dep=2
 while dep<=18:
  try:
   a=-M;bm=best
   od=[best]+[m for m in mv if m!=best]if dep>2 else mv
   for m in od:
    st=do(b,m);v=-sr(b,-s,dep-1,-M,-a,0 if m[1]else ncp+1,1);undo(b,st)
    if v>a:a,bm=v,m
   best=bm
  except X:break
  dep+=1
 return best
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
MP={"b":1,"B":2,"w":-1,"W":-2,".":0}
def parse(pos):
 f=pos.split()
 return[MP[c]for c in f[0]],(1 if f[1]=="b"else -1),int(f[2])
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,s,n=parse(g["position"]);mv=pick(b,s,n)
   try:g=post("/move",{"game":g["game"],"move":"".join(NM[i]for i in mv[0])})
   except urllib.error.HTTPError:
    g=post("/game",{})
    if g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
