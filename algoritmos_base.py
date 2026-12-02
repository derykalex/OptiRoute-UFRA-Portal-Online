import random, math, itertools, time, csv, statistics, platform, tracemalloc, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def instancia(n,seed):
 r=random.Random(seed); p=[(r.random()*10,r.random()*10) for _ in range(n)]
 return [[math.dist(a,b) for b in p] for a in p]
def guloso(d):
 n=len(d); rest=set(range(1,n)); a=0; cost=0; ops=0
 while rest:
  ops+=len(rest); b=min(rest,key=lambda b:(d[a][b],b)); cost+=d[a][b]; rest.remove(b); a=b
 return cost+d[a][0],ops

def exato(d):
 best=math.inf; ops=0
 for p in itertools.permutations(range(1,len(d))):
  route=(0,)+p+(0,); c=sum(d[a][b] for a,b in zip(route,route[1:])); ops+=len(d); best=min(best,c)
 return best,ops

def dinamico(d):
 n=len(d); dp={(1<<j,j):d[0][j] for j in range(1,n)}; ops=0
 for mask in range(1,1<<n,1):
  if mask&1: continue
  for j in range(1,n):
   if not mask&(1<<j): continue
   prev=mask^(1<<j)
   if not prev: continue
   vals=[dp[prev,k]+d[k][j] for k in range(1,n) if prev&(1<<k)]; ops+=len(vals); dp[mask,j]=min(vals)
 full=(1<<n)-2; ops+=n-1
 return min(dp[full,j]+d[j][0] for j in range(1,n)),ops

from collections import deque
import heapq

def grafo(d):
 n=len(d); return [[(j,d[i][j]) for j in range(n) if i!=j and (abs(i-j)==1 or d[i][j]<2)] for i in range(n)]
def bfs(g):
 q=deque([0]); seen={0}; order=[]; ops=0
 while q:
  i=q.popleft(); order.append(i)
  for j,w in g[i]:
   ops+=1
   if j not in seen: seen.add(j); q.append(j)
 return order,ops

def dfs(g):
 seen=set(); order=[]; ops=0
 def visit(i):
  nonlocal ops
  seen.add(i); order.append(i)
  for j,w in g[i]:
   ops+=1
   if j not in seen: visit(j)
 visit(0); return order,ops

def dijkstra(g):
 d=[math.inf]*len(g); d[0]=0; q=[(0,0)]; ops=0
 while q:
  a,i=heapq.heappop(q)
  if a!=d[i]: continue
  for j,w in g[i]:
   ops+=1
   if a+w<d[j]: d[j]=a+w; heapq.heappush(q,(d[j],j))
 return d,ops

def merge_sort(a):
 if len(a)<2:return a[:],0
 m=len(a)//2; l,x=merge_sort(a[:m]); r,y=merge_sort(a[m:]); i=j=0; out=[]; ops=x+y
 while i<len(l) and j<len(r):
  ops+=1
  if l[i]<=r[j]:out.append(l[i]);i+=1
  else:out.append(r[j]);j+=1
 return out+l[i:]+r[j:],ops

def aproximacao(d):
 n=len(d); used=set(); key=[math.inf]*n; key[0]=0; parent=[-1]*n; tree=[[] for _ in d]; ops=0
 for _ in d:
  i=min((j for j in range(n) if j not in used),key=lambda j:key[j]);used.add(i)
  if parent[i]>=0:tree[parent[i]].append(i)
  for j in range(n):
   if j not in used:
    ops+=1
    if d[i][j]<key[j]:key[j]=d[i][j];parent[j]=i
 route=[]
 def visit(i):
  route.append(i)
  for j in tree[i]:visit(j)
 visit(0);route.append(0)
 return sum(d[i][j] for i,j in zip(route,route[1:])),ops

def main():
 rows=[]; checks=0
 for n in [4,6,8,10,12,14,32,64,128]:
  for seed in [101,102,103]:
   d=instancia(n,seed);g=grafo(d);a=d[0][:]; opt=dinamico(d)[0] if n<=14 else None
   jobs=[('BFS',bfs,g),('DFS',dfs,g),('Dijkstra',dijkstra,g),('Merge Sort',merge_sort,a),('Guloso',guloso,d),('AGM 2-aprox',aproximacao,d)]
   if n<=14:jobs.append(('Held-Karp',dinamico,d))
   if n<=8:jobs.append(('Força bruta',exato,d))
   ref=[math.inf]*n;ref[0]=0
   for _ in range(n-1):
    for i,edges in enumerate(g):
     for j,w in edges:ref[j]=min(ref[j],ref[i]+w)
   for name,fn,arg in jobs:
    val,ops=fn(arg); route=name in ['Guloso','AGM 2-aprox','Held-Karp','Força bruta']
    if name in ['BFS','DFS']:assert sorted(val)==list(range(n))
    elif name=='Dijkstra':assert all(abs(x-y)<1e-8 for x,y in zip(val,ref))
    elif name=='Merge Sort':assert val==sorted(a)
    elif opt is not None:
     assert val>=opt-1e-8
     if name in ['Held-Karp','Força bruta']:assert abs(val-opt)<1e-8
     if name=='AGM 2-aprox':assert val<=2*opt+1e-8
    checks+=1
    for rep in range(5):
     t=time.perf_counter_ns();fn(arg);elapsed=time.perf_counter_ns()-t
     rows.append([n,seed,name,rep+1,elapsed,val if route else '',ops,100*(val/opt-1) if route and opt else '',None])
    tracemalloc.start();fn(arg);_,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
    for row in rows[-5:]:row[-1]=peak
 with (ROOT/'resultados.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['n','semente','algoritmo','repeticao','tempo_ns','distancia','operacoes','gap_pct','pico_bytes']);w.writerows(rows)
 (ROOT/'ambiente.json').write_text(json.dumps({'python':platform.python_version(),'plataforma':platform.platform(),'repeticoes':5,'sementes':[101,102,103],'verificacoes_por_instancia_algoritmo':checks,'medicoes':len(rows)},indent=2))
if __name__=='__main__':main()
