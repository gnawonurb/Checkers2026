import json,os,sys,urllib.request as u
E=os.getenv("CHECKERS_ENV_URL")
M=100000;W=M-1000;C=1<<42
G=[0]*4;D={}
K=[0]*256
S=[]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 S.append([x*4+(y>>1) if 0<=x<8 and 0<=y<8 else 32 for x,y in ((r+1,f-1),(r+1,f+1),(r-1,f-1),(r-1,f+1))])
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=[min(f,7-f)+min(r,7-r)-2 for r in range(8)for f in range(r&1,8,2)]
def p(a,b):
 try:return json.load(u.urlopen(E+a,json.dumps(b).encode()))
 except:pass
def j(sq,kg,a,z,oc,th,tk,out,st,cr):
 y=False
 for d in range(a,z+1):
  md=S[sq][d]
  if th>>md&1 and (ln:=S[md][d])<32 and not oc>>ln&1:
   y=True;t=tk|1<<md
   if not kg and cr>>ln&1:out.append(st|ln<<5|t<<10|C)
   else:j(ln,kg,a,z,oc&~(1<<md),th&~(1<<md),t,out,st,cr)
 if not y and tk:out.append(st|sq<<5|tk<<10)
def g(b,w,k,sd,q):
 us,th=((b,w),(w,b))[sd];oc=b|w;cr=(15<<28,15)[sd];out=[];qu=[];m=us
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l;kg=k>>sq&1;a,z=(0,3)if kg else((0,1),(2,3))[sd]
  for d in range(a,z+1):
   md=S[sq][d]
   if th>>md&1 and (ln:=S[md][d])<32 and not oc>>ln&1:j(sq,kg,a,z,oc^l,th,0,out,sq,cr);break
  if not out and not q:
   for d in range(a,z+1):
    t=S[sq][d]
    if t<32 and not oc>>t&1:qu.append(sq|t<<5|(C if not kg and cr>>t&1 else 0))
 return out or qu
def v(b,w,k,sd):
 mt=0;ps=0
 for m,sg in ((b,1),(w,-1)):
  while m:
   l=m&-m;sq=l.bit_length()-1;m^=l;q=sq if sg>0 else 31-sq
   if k>>sq&1:mt+=175*sg;ps+=Q[q]*3*sg
   else:mt+=100*sg;ps+=P[q]*sg
 n=(b|w).bit_count();s=mt+ps+mt*(24-n)//96
 return s if sd==0 else -s
def a(b,w,k,sd,x):
 fr=x&31;to=x>>5&31;cp=x>>10&0xFFFFFFFF;cr=x>>42;nk=k&~cp&~(1<<fr)
 if k>>fr&1 or cr:nk|=1<<to
 if sd==0:return b^1<<fr|1<<to,w&~cp,nk,cp,cr
 return b&~cp,w^1<<fr|1<<to,nk,cp,cr
def s(b,w,k,sd,q,dp,al,be,pl):
 G[0]+=1
 if G[0]>=G[2]:G[3]=1;return 0
 if q>=40:return 0
 mv=g(b,w,k,sd,dp<=0)
 if not mv:return v(b,w,k,sd) if dp<=0 else -M+pl
 z=(b,w,k,sd,q);e=D.get(z);tm=-1
 if e:
  x=e[0]
  if x>W:x-=pl
  elif x<-W:x+=pl
  if e[1]>=dp and (e[2]==1 or e[2]==2 and x>=be or e[2]==3 and x<=al):return x
  tm=e[3]
 def sc(x):
  if x==tm:return 1<<28
  c=x>>10&0xFFFFFFFF
  if c:return (c.bit_count()*4+(c&k).bit_count()*2)*1e3+(500 if x>>42 else 0)
  if x>>42 or x==K[pl*2] or x==K[pl*2+1]:return 2e4
  return 0
 mv.sort(key=sc,reverse=True)
 a0=al;best=-M-1;bm=mv[0]
 for x in mv:
  nb,nw,nk,cp,cr=a(b,w,k,sd,x)
  y=-s(nb,nw,nk,sd^1,0 if cp else q+1,dp-1,-be,-al,pl+1)
  if G[3]:return 0
  if y>best:best=y;bm=x
  if y>al:al=y
  if al>=be:
   if not cp and not cr:
    if K[pl*2]!=x:K[pl*2+1]=K[pl*2];K[pl*2]=x
   break
 fl=3 if best<=a0 else 2 if best>=be else 1
 st=best+pl if best>W else best-pl if best<-W else best
 D[z]=(st,dp,fl,bm)
 return best
def r(b,w,k,sd,q,legal):
 if len(legal)==1:return legal[0]
 D.clear();K[:]=[0]*256
 def pk(t):
  sqs=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1) for i in range(0,len(t),2)];cp=0
  for a,c in zip(sqs,sqs[1:]):
   if abs((c>>2)-(a>>2))==2:
    for d in range(4):
     md=S[a][d]
     if md<32 and S[md][d]==c:cp|=1<<md;break
  cr=0
  if not k>>sqs[0]&1 and (sqs[-1]//28 or sqs[-1]<4):cr=C
  return sqs[0]|sqs[-1]<<5|cp<<10|cr
 moves=[t if isinstance(t,int) else pk(t) for t in legal]
 cap,dep=[(3e4,9),(2e4,8),(12e3,8),(8e3,7)][min(3,G[1]//2000000)]
 cap=int(os.getenv("CHECKERS_NODES") or cap)
 G[0]=0;G[2]=cap;order=moves[:];best=moves[0]
 for d in range(1,dep+1):
  G[3]=0;al=-M-1;scored=[];bm=best
  for x in order:
   nb,nw,nk,cp,cr=a(b,w,k,sd,x)
   y=-s(nb,nw,nk,sd^1,0 if cp else q+1,d-1,-M-1,-al,1)
   if G[3]:break
   scored.append((y,x))
   if y>al:al=y;bm=x
  if G[3]:break
  scored.sort(reverse=True);order=[x for _,x in scored];best=bm
  if al>W:break
 G[1]+=G[0]
 return legal[moves.index(best)]
def main():
 while True:
  gg=p("/game",{})
  if gg is None or gg["status"]=="done":break
  while gg["status"]=="your_move":
   sqs,sd,q=gg["position"].split();b=w=k=0
   for i,ch in enumerate(sqs):b|=(ch in "bB")<<i;k|=(ch in "BW")<<i;w|=(ch in "wW")<<i
   mv=r(b,w,k,sd!="b",int(q),gg["legal_moves"])
   z=p("/move",{"game":gg["game"],"move":mv})
   if z is None:p("/resign",{"game":gg["game"]});break
   gg=z
def _sq(sq):
 return chr(97+(sq&3)*2+((sq>>2)&1))+str((sq>>2)+1)
def _board(b,w,k):
 rows=[]
 for r in range(7,-1,-1):
  row=[]
  for f in range(8):
   if f%2!=r%2:row.append(' ');continue
   sq=r*4+(f>>1);ch='.'
   if b>>sq&1:ch='B' if k>>sq&1 else 'b'
   elif w>>sq&1:ch='W' if k>>sq&1 else 'w'
   row.append(ch)
  rows.append(' '.join(row))
 return '\n'.join(rows)
def selfplay():
 b=(1<<12)-1;w=((1<<12)-1)<<20;k=0;sd=0;q=0;moves=[]
 while q<40 and len(moves)<300:
  legal=g(b,w,k,sd,False)
  if not legal:break
  x=r(b,w,k,sd,q,legal)
  b,w,k,cp,cr=a(b,w,k,sd,x)
  moves.append(_sq(x&31)+('x' if cp else '-')+_sq(x>>5&31))
  q=0 if cp else q+1;sd^=1
 print(' '.join(moves));print(_board(b,w,k))
 if q>=40:print('Draw (40 quiet moves).')
 elif not g(b,w,k,sd,False):print(('White' if sd==0 else 'Black')+' wins.')
 else:print('Stopped at the move cap.')
if __name__=="__main__":
 if "--selfplay" in sys.argv:selfplay()
 elif E:main()
 else:print('Set CHECKERS_ENV_URL to an environment server, or run with --selfplay.')
