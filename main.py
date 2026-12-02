import http.client,json,os,random
rg=random.Random(os.environ.get("MAKEFUN_TRIAL_SEED","0"))
IX=[i+(i+4)//8 for i in range(32)]
def mk(fn):return sum(1<<IX[i]for i in range(32)if fn(i>>2,i%4*2+(i>>2&1)))
SN={1<<IX[i]:"abcdefgh"[i%4*2+(i>>2&1)]+str((i>>2)+1)for i in range(32)}
AL=mk(lambda r,c:1);RW=[mk(lambda r,c:r==0),mk(lambda r,c:r==7)]
BA=[mk(lambda r,c,k=k:r>>k&1)for k in(0,1,2)];WA=[AL^x for x in BA]
MD=mk(lambda r,c:1<r<6 and 1<c<6);RM=mk(lambda r,c:c%7==0 or r%7==0)
BG=10**6;KV=160;LM=32000;DR=(4,5,-4,-5);pc=int.bit_count
fm=lambda p:"".join(SN[b]for b in p)
def sf(x,d):return x<<d if d>0 else x>>-d
def gc(me,op,kg,sd):
 em=AL&~(me|op);fw=DR[:2]if sd>0 else DR[2:];pr=RW[sd>0];fd=[]
 def wk(sq,ik,o2,e2,cp,pa):
  lf=1
  for d in DR if ik else fw:
   md=sf(sq,d)
   if md&o2:
    ds=sf(md,d)
    if ds&e2:
     lf=0
     if not ik and ds&pr:fd.append((cp|md,pa+[ds],1))
     else:wk(ds,ik,o2^md,(e2|sq)^ds,cp|md,pa+[ds])
  if lf and cp:fd.append((cp,pa,0))
 jp=0
 for d in DR:jp|=(me if d in fw else me&kg)&sf(op,-d)&sf(em,-2*d)
 while jp:sq=jp&-jp;jp^=sq;wk(sq,sq&kg,op,em|sq,0,[sq])
 out=[]
 for cp,pa,pm in fd:a,z=pa[0],pa[-1];nk=kg&~cp;out.append((pc(cp),pm,(a,z),(op&~cp,me^a^z,nk^a^z if a&kg else nk|z if pm else nk,-sd),pa))
 return out
def gs(me,op,kg,sd):
 em=AL&~(me|op);fw=DR[:2]if sd>0 else DR[2:];pr=RW[sd>0];o=[]
 for d in DR:
  mv=(me if d in fw else me&kg)&sf(em,-d)
  while mv:a=mv&-mv;mv^=a;z=sf(a,d);pm=not a&kg and z&pr>0;o.append((0,pm,(a,z),(op,me^a^z,kg^a^z if a&kg else kg|z if pm else kg,-sd),[a,z]))
 return o
def sc(me,op,kg,sd):
 em=AL&~(me|op);vt=0
 for sb,t,sg in((me,sd,1),(op,-sd,-1)):
  mn=sb&~kg;kn=sb&kg;ad=BA if t>0 else WA;mf=(mn<<4|mn<<5)if t>0 else mn>>4|mn>>5
  vt+=sg*(100*pc(mn)+KV*pc(kn)+4*(pc(mn&ad[0])+2*pc(mn&ad[1])+4*pc(mn&ad[2]))+12*pc(mn&RW[t<0])+6*pc(mn&MD)+12*pc(kn&MD)-6*pc(kn&RM)+3*pc((mf|kn<<4|kn<<5|kn>>4|kn>>5)&em))
 return vt+(24-pc(me|op))*3*((vt>40)-(vt<-40))
class Ct(Exception):pass
def pk(gm):
 lg=gm["legal_moves"]
 if len(lg)<2:return lg[0]
 tk=gm["position"].split();bl=wh=kg=0
 for i,c in enumerate(tk[0]):
  bt=1<<IX[i]
  if c in"bB":bl|=bt
  if c in"wW":wh|=bt
  if c in"BW":kg|=bt
 sd=1 if tk[1]=="b"else-1;rt=(bl,wh,kg,1)if sd>0 else(wh,bl,kg,-1);nc=int(tk[2]);p0=gm["plies"]
 tb={};kl={};hs={};ct=[0,LM>>3*((gm.get("clock_left_ms")or 1e9)<3e4)]
 def sr(st,dp,al,be,cn,pl):
  ct[0]+=1
  if ct[0]>ct[1]:raise Ct
  me,op,k2,s2=st
  if not me:return pl-BG
  if cn>39 or pl>399:return 0
  ky=st,max(cn,16);en=tb.get(ky);tm=0
  if en:
   ed,ef,ev,tm=en
   if ed>=dp and(ef==0 or ef>0 and ev>=be or ef<0 and ev<=al):return ev
  mv=gc(me,op,k2,s2);ic=len(mv)>0
  if not ic:
   if dp<1:return sc(me,op,k2,s2)
   mv=gs(me,op,k2,s2)
   if not mv:return pl-BG
  k0=kl.get(pl,());mv.sort(key=lambda m:(m[2]==tm,m[0],m[1],m[2]in k0,hs.get(m[2],0)),reverse=1)
  d2=dp if dp>0 and len(mv)<2 else max(dp-1,0);bv=-BG-1;a0=al;bm=0
  for m in mv:
   vl=-sr(m[3],d2,-be,-al,0 if ic else cn+1,pl+1)
   if vl>bv:
    bv=vl;bm=m[2]
    if vl>al:al=vl
    if vl>=be:
     if not ic:hs[bm]=hs.get(bm,0)+dp*dp;kl[pl]=((bm,)+k0[:1])if bm not in k0 else k0
     break
  tb[ky]=(dp,1 if bv>=be else-1 if bv<=a0 else 0,bv,bm);return bv
 ls=set(lg);cd=[m for m in gc(*rt)or gs(*rt)if fm(m[4])in ls]
 if len(cd)<2:return fm(cd[0][4])if cd else rg.choice(lg)
 rg.shuffle(cd);bs=cd[0];pv=0
 for dp in range(1,64):
  if ct[0]>ct[1]*.4:break
  try:
   al,be=(-BG,BG)if dp<3 else(pv-40,pv+40)
   while 1:
    cb=0;cv=-BG-1;a=al
    for m in cd:
     vl=-sr(m[3],dp-1,-be,-a,0 if m[0]else nc+1,p0+1)
     if vl>cv:cv=vl;cb=m
     if vl>a:a=vl
    if al<cv<be or al==-BG and be==BG:break
    al,be=-BG,BG
   bs=cb;pv=cv;cd.remove(cb);cd.insert(0,cb)
   if cv>BG-999:break
  except Ct:break
 return fm(bs[4])
CN=http.client.HTTPConnection(os.environ["MAKEFUN_ENV_URL"].split("/")[2])
def rq(p,b):CN.request("POST",p,json.dumps(b),{"content-type":"application/json"});return json.load(CN.getresponse())
while 1:
 gm=rq("/game",{})
 if gm["status"]=="done":break
 while gm["status"]=="your_move":gm=rq("/move",{"game":gm["game"],"move":pk(gm)})
