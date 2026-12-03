import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
A=[0,0,2,4,7,11,16,0];M=[0]*64;KP=[0]*64
for p in range(64):
 r,f=p//8,p%8;m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 M[p]=m;KP[p]=3*(min(f,7-f)+min(r,7-r))-6
N=6000;MT=100000
def P(s):
 a=s.split();B=W=K=0
 for i,c in enumerate(a[0]):
  if c!='.':
   p=(i//4)*8+(i%4)*2+((i//4)&1);x=1<<p
   if c in 'bB':B|=x
   else:W|=x
   if c.isupper():K|=x
 return B,W,K,0 if a[1]=='b' else 1,int(a[2])
def V(B,W,K,s):
 m=p=0
 for X,sg in ((B,1),(W,-1)):
  t=X
  while t:
   b=t&-t;q=b.bit_length()-1;t^=b
   if K&b:m+=sg*130;p+=sg*KP[q if sg>0 else 63-q]
   else:m+=sg*100;p+=sg*M[q if sg>0 else 63-q]
 n=(B|W).bit_count();x=m*(24-n);y=x//96 if x>=0 else -((-x)//96)
 z=m+p+y
 return z if s==0 else -z
def G(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;o=B|W
 cr=0xFF00000000000000 if s==0 else 255
 out=[];t=us
 while t:
  b=t&-t;q=b.bit_length()-1;t^=b
  k=bool(K&b);ds=range(4) if k else (range(2) if s==0 else range(2,4))
  J(q,q,k,ds,o^b,th,0,cr,out)
 if out:return out
 t=us
 while t:
  b=t&-t;q=b.bit_length()-1;t^=b
  k=bool(K&b);ds=range(4) if k else (range(2) if s==0 else range(2,4))
  for d in ds:
   r,f=q//8,q%8;dr=1 if d<2 else -1;df=-1 if d%2==0 else 1;r1,f1=r+dr,f+df
   if 0<=r1<8 and 0<=f1<8:
    to=r1*8+f1
    if not(o>>to)&1:out.append((q,to,0,(not k) and bool(cr>>to&1)))
 return out
def J(st,sq,kg,ds,o,th,tk,cr,out):
 a=0
 for d in ds:
  r,f=sq//8,sq%8;dr=(1,1,-1,-1)[d];df=(-1,1,-1,1)[d]
  r2,f2=r+2*dr,f+2*df
  if not(0<=r2<8 and 0<=f2<8):continue
  ld=r2*8+f2;md=(r+dr)*8+f+df
  if (o>>ld)&1 or not(th>>md)&1:continue
  a=1;t=tk|(1<<md)
  if (not kg) and (cr>>ld)&1:out.append((st,ld,t,1))
  else:J(st,ld,kg,ds,o^(1<<md),th^(1<<md),t,cr,out)
 if not a and tk:out.append((st,sq,tk,0))
def Y(B,W,K,s,fr,to,tk,cr):
 if s==0:nb=B^(1<<fr)^(1<<to);nw=W&~tk
 else:nw=W^(1<<fr)^(1<<to);nb=B&~tk
 nk=K&~tk
 if K>>fr&1:nk^=(1<<fr)|(1<<to)
 elif cr:nk|=1<<to
 return nb,nw,nk
TT={};nd=0;ab=0
def S(B,W,K,s,q,g,d,a,b,pl):
 global nd,ab
 nd+=1
 if nd>=N:ab=1;return 0
 if q>=40:return 0
 mv=G(B,W,K,s)
 if not mv:return -MT+pl
 if g>=400:return 0
 cp=mv[0][2]!=0
 if d<=0 and not cp:return V(B,W,K,s)
 if d<0:d=0
 ky=(B,W,K,s,q);e=TT.get(ky)
 if e and e[0]>=d:
  sc,fl=e[1],e[2]
  if fl==0 or (fl==1 and sc>=b) or (fl==2 and sc<=a):return sc
 def ok(m):
  v=0;t=m[2]
  while t:
   x=t&-t;t^=x;v+=300 if K&x else 100
  return (-v,-m[3])
 mv.sort(key=ok);best=-MT-1;a0=a
 for fr,to,tk,cr in mv:
  nb,nw,nk=Y(B,W,K,s,fr,to,tk,cr)
  sc=-S(nb,nw,nk,s^1,0 if tk else q+1,g+1,d-1,-b,-a,pl+1)
  if ab:return 0
  if sc>best:best=sc
  if sc>a:a=sc
  if a>=b:break
 fl=2 if best<=a0 else 1 if best>=b else 0
 TT[ky]=(d,best,fl)
 return best
def C(pos,legal):
 global nd,ab,TT
 B,W,K,s,q=P(pos)
 if len(legal)==1:return legal[0]
 cd=[]
 for mv in legal:
  pa=[ord(mv[i])-97+(int(mv[i+1])-1)*8 for i in range(0,len(mv),2)]
  tk=0
  for x,y in zip(pa,pa[1:]):
   if abs(y//8-x//8)==2:tk|=1<<((x+y)//2)
  fr,to=pa[0],pa[-1];kg=bool(K>>fr&1)
  cr=(not kg) and ((s==0 and to>=56) or (s==1 and to<8))
  cd.append((mv,fr,to,tk,cr))
 TT={};best=cd[0][0]
 for d in range(1,11):
  nd=0;ab=0;al=-MT-1;sc=[]
  for mv,fr,to,tk,cr in cd:
   nb,nw,nk=Y(B,W,K,s,fr,to,tk,cr)
   v=-S(nb,nw,nk,s^1,0 if tk else q+1,GL+1,d-1,-MT-1,-al,1)
   if ab:break
   sc.append((v,mv))
   if v>al:al=v
  if ab:break
  sc.sort(reverse=True);best=sc[0][1]
  if sc[0][0]>=MT-128:break
 return best
GL=0
def H(pa,bo):
 q=R.Request(E+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception:sys.exit(1)
while 1:
 g=H("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  GL=g.get("plies",0);g=H("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
