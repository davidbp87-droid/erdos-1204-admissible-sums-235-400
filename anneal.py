import numpy as np, random, math, time, json, sys, os
def primes(n):
 s=[True]*(n+1);r=[]
 for i in range(2,n+1):
  if s[i]:
   r.append(i)
   for j in range(i*i,n+1,i):s[j]=False
 return r
def greedy(k,pr):
 A=[];x=0; used=[set() for _ in pr]
 while len(A)<k:
  if all(len(used[j])<pr[j]-1 or x%pr[j] in used[j] for j in range(len(pr))):
   A.append(x)
   for j,p in enumerate(pr): used[j].add(x%p)
  x+=1
 return A
def solve(k,iters,seed):
 pr=primes(k); rng=random.Random(seed)
 A=greedy(k,pr); gsum=sum(A)
 r=[]
 for p in pr:
  used={a%p for a in A}; r.append(next(x for x in range(p) if x not in used))
 U=A[-1]+1500
 cnt=np.zeros(U,dtype=np.int16)
 for p,rp in zip(pr,r): cnt[rp::p]+=1
 def score():
  idx=np.flatnonzero(cnt==0); return int(idx[:k].sum())
 cur=score(); assert cur<=gsum
 best=cur; bestr=r[:]
 for it in range(iters):
  T=250.0*(0.002**(it/iters))+0.5
  j=rng.randrange(len(pr)); p=pr[j]; old=r[j]; new=rng.randrange(p)
  if new==old: continue
  cnt[old::p]-=1; cnt[new::p]+=1
  ns=score()
  if ns<=cur or rng.random()<math.exp(-(ns-cur)/T):
   r[j]=new; cur=ns
   if cur<best: best=cur; bestr=r[:]
  else:
   cnt[new::p]-=1; cnt[old::p]+=1
 # restore best, coordinate-descent polish
 r=bestr[:]; cnt[:]=0
 for p,rp in zip(pr,r): cnt[rp::p]+=1
 cur=score()
 for _pass in range(2):
  improved=False
  for j,p in enumerate(pr):
   old=r[j]; bestnew=old; bestscore=cur
   cnt[old::p]-=1
   for new in range(p):
    if new==old: continue
    cnt[new::p]+=1; ns=score(); cnt[new::p]-=1
    if ns<bestscore: bestscore=ns; bestnew=new
   cnt[bestnew::p]+=1; r[j]=bestnew
   if bestscore<cur: cur=bestscore; improved=True
  if not improved: break
 idx=np.flatnonzero(cnt==0)[:k]
 tup=[int(x) for x in idx]
 assert sum(tup)==cur and len(tup)==k
 return dict(k=k,greedy_sum=gsum,sum=cur,diameter=tup[-1]-tup[0],tuple=tup,missed={str(p):int(rp) for p,rp in zip(pr,r)})
if __name__=='__main__':
 out=sys.argv[1]; klo=int(sys.argv[2]); khi=int(sys.argv[3])
 done={}
 if os.path.exists(out):
  done={d['k']:d for d in json.load(open(out))}
 for k in range(klo,khi+1):
  if k in done: continue
  iters=40000 if k<=250 else 60000
  t0=time.time(); d=solve(k,iters,seed=20261224+k)
  done[k]=d
  json.dump([done[x] for x in sorted(done)],open(out,'w'))
  print(k,d['greedy_sum'],d['sum'],d['greedy_sum']-d['sum'],round(time.time()-t0,1),flush=True)
