import http.client as hc,json,os,random
EV=os.environ;rg=random.Random(EV.get("MAKEFUN_TRIAL_SEED",0))
IX=[i+(i+4)//8 for i in range(32)]
q=lambda f:sum(1<<IX[i]for i in range(32)if f(i>>2,i%4*2+(i>>2&1)))
SN={1<<IX[i]:"abcdefgh"[i%4*2+(i>>2&1)]+str((i>>2)+1)for i in range(32)}
AL=0xf7fbfdfef;RW=[q(lambda r,c:r==0),q(lambda r,c:r==7)]
BA=[q(lambda r,c,k=k:r>>k&1)for k in(0,1,2)];WA=[AL^x for x in BA]
MD=0x3198c00;RM=0xf0c06030f
BG=10**6;KV=160;LM=26000;DR=(4,5,-4,-5);pc=int.bit_count;TB={}
fm=lambda p:"".join(SN[b]for b in p)
sf=lambda x,d:x<<d if d>0 else x>>-d
def gc(M,O,K,s):
 E=AL&~(M|O);F=DR[:2]if s>0 else DR[2:];Z=RW[s>0];r=[]
 def wk(x,k,o,e,c,p):
  f=1
  for d in DR if k else F:
   m=sf(x,d)
   if m&o:
    l=sf(m,d)
    if l&e:
     f=0
     if not k and l&Z:r.append((c|m,p+[l],1))
     else:wk(l,k,o^m,(e|x)^l,c|m,p+[l])
  if f and c:r.append((c,p,0))
 J=0
 for d in DR:J|=(M if d in F else M&K)&sf(O,-d)&sf(E,-2*d)
 while J:x=J&-J;J^=x;wk(x,x&K,O,E|x,0,[x])
 o=[]
 for c,p,pr in r:a,z=p[0],p[-1];k=K&~c;o.append((pc(c),pr,(a,z),(O&~c,M^a^z,k^a^z if a&K else k|z if pr else k,-s),p))
 return o
def gs(M,O,K,s):
 E=AL&~(M|O);F=DR[:2]if s>0 else DR[2:];Z=RW[s>0];o=[]
 for d in DR:
  t=(M if d in F else M&K)&sf(E,-d)
  while t:a=t&-t;t^=a;z=sf(a,d);pr=not a&K and z&Z>0;o.append((0,pr,(a,z),(O,M^a^z,K^a^z if a&K else K|z if pr else K,-s),[a,z]))
 return o
def sc(M,O,K,s):
 E=AL&~(M|O);v=0
 for X,t,g in((M,s,1),(O,-s,-1)):
  m=X&~K;k=X&K;a=BA if t>0 else WA;f=(m<<4|m<<5)if t>0 else m>>4|m>>5
  v+=g*(100*pc(m)+KV*pc(k)+4*(pc(m&a[0])+2*pc(m&a[1])+4*pc(m&a[2]))+12*pc(m&RW[t<0])+6*pc(m&MD)+12*pc(k&MD)-6*pc(k&RM)+3*pc(f&E)+5*pc((k<<4|k<<5|k>>4|k>>5)&E))
 return v+(24-pc(M|O))*5*((v>50)-(v<-50))
class Ct(Exception):pass
def pk(gm):
 lg=gm["legal_moves"];p0=gm["plies"]
 if p0<5 or len(TB)>2e5:TB.clear()
 if len(lg)<2:return lg[0]
 tk=gm["position"].split();B=W=K=0
 for i,c in enumerate(tk[0]):v=1<<IX[i];B|=v*(c in"bB");W|=v*(c in"wW");K|=v*(c in"BW")
 s=1 if tk[1]=="b"else-1;rt=(B,W,K,1)if s>0 else(W,B,K,-1);nc=int(tk[2])
 KL={};H={};n=[0,LM>>3*(gm.get("clock_left_ms",1e9)<3e4)]
 def sr(S,d,a,b,c,p):
  n[0]+=1
  if n[0]>n[1]:raise Ct
  M,O,K,s=S
  if not M:return p-BG
  if c>39 or p>399:return 0
  y=S,max(c,16);e=TB.get(y);tm=0;pv=b-a>1
  if e:
   ed,ef,ev,tm=e
   if ed>=d and not pv and(not ef or(ev>=b if ef>0 else ev<=a)):return ev
  ms=gc(M,O,K,s);ic=len(ms)>0;se=BG
  if not ic:
   if d<1:return sc(M,O,K,s)
   if not pv and d<3 and(se:=sc(M,O,K,s))-75*d>=b:return se
   ms=gs(M,O,K,s)
   if not ms:return p-BG
  k0=KL.get(p,());ms.sort(key=lambda m:((m[2]==tm)<<20)+(m[0]<<16)+(m[1]<<15)+((m[2]in k0)<<14)+H.get(m[2],0),reverse=1)
  d2=d if d and len(ms)<2 else max(d-1,0);bv=-BG-1;a0=a;bm=0;n2=0 if ic else c+1
  for i,m in enumerate(ms):
   if i:
    if d==1 and not m[1]and se+90<=a:continue
    r=1+(i>6 and d>4)if i>2 and d>2 and not(ic or m[1]or m[2]in k0)else 0
    v=-sr(m[3],d2-r,-a-1,-a,n2,p+1)
    if r and v>a:v=-sr(m[3],d2,-a-1,-a,n2,p+1)
    if a<v<b:v=-sr(m[3],d2,-b,-a,n2,p+1)
   else:v=-sr(m[3],d2,-b,-a,n2,p+1)
   if v>bv:
    bv=v;bm=m[2]
    if v>a:a=v
    if v>=b:
     if not ic:
      H[bm]=H.get(bm,0)+d*d
      if bm not in k0:KL[p]=(bm,)+k0[:1]
     break
  TB[y]=(d,1 if bv>=b else-1 if bv<=a0 else 0,bv,bm);return bv
 ls=set(lg);U=[m for m in gc(*rt)or gs(*rt)if fm(m[4])in ls]
 if len(U)<2:return fm(U[0][4])
 rg.shuffle(U);bs=U[0];pv=0
 for d in range(1,64):
  if n[0]>n[1]*.4:break
  try:
   a,b=(-BG,BG)if d<3 else(pv-40,pv+40)
   while 1:
    u=0;w=-BG-1;al=a
    for m in U:
     v=-sr(m[3],d-1,-b,-al,0 if m[0]else nc+1,p0+1)
     if v>w:w=v;u=m
     if v>al:al=v
    if a<w<b or b==BG:break
    a,b=-BG,BG
   bs=u;pv=w;U.remove(u);U.insert(0,u)
   if w>BG-999:break
  except Ct:break
 return fm(bs[4])
CN=hc.HTTPConnection(EV["MAKEFUN_ENV_URL"].split("/")[2])
def rq(p,b):CN.request("POST",p,json.dumps(b),{"content-type":"application/json"});return json.load(CN.getresponse())
while 1:
 gm=rq("/game",{})
 if gm["status"]=="done":break
 while gm["status"]=="your_move":gm=rq("/move",{"game":gm["game"],"move":pk(gm)})
