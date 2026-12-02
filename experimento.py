import csv, math, random, time, platform, json, tracemalloc
from pathlib import Path
from algoritmos_base import instancia, guloso, dinamico, exato, aproximacao
ROOT=Path(__file__).parent

def aco(d, seed=1, ants=20, iterations=60, alpha=1, beta=2, rho=.5, Q=1):
 n=len(d); rng=random.Random(seed); tau=[[1.0]*n for _ in d]; eta=[[1/max(x,1e-12) for x in row] for row in d]; best=math.inf; route=None; history=[]; ops=0
 for t in range(iterations):
  tours=[]
  for _ in range(ants):
   r=[0]; remaining=list(range(1,n)); cost=0
   while remaining:
    i=r[-1]; weights=[tau[i][j]**alpha*eta[i][j]**beta for j in remaining]; ops+=len(weights); j=rng.choices(remaining,weights=weights,k=1)[0]; remaining.remove(j); r.append(j); cost+=d[i][j]
   cost+=d[r[-1]][0]; r.append(0); tours.append((r,cost))
   if cost<best: best,route=cost,r[:]
  for i in range(n):
   for j in range(n): tau[i][j]=max(1e-12,tau[i][j]*(1-rho))
  for r,c in tours:
   for i,j in zip(r,r[1:]): tau[i][j]+=Q/max(c,1e-12); tau[j][i]+=Q/max(c,1e-12)
  history.append(best)
 assert sorted(route[:-1])==list(range(n)) and route[0]==route[-1]==0
 assert math.isclose(best,sum(d[i][j] for i,j in zip(route,route[1:])))
 assert all(a>=b for a,b in zip(history,history[1:]))
 return best,ops,history,route

def main():
 rows=[]; histories=[]; sensitivity=[]
 for n in [6,10,14,24,40]:
  for seed in [101,102,103]:
   d=instancia(n,seed); opt=dinamico(d)[0] if n<=14 else None
   jobs=[('Guloso',lambda: guloso(d)),('AGM',lambda: aproximacao(d)),('ACO',lambda: aco(d,seed+1000))]
   if opt is not None: jobs.append(('Held-Karp',lambda: dinamico(d)))
   if n==6: jobs.append(('Força bruta',lambda: exato(d)))
   for name,fn in jobs:
    for rep in range(3):
     start=time.perf_counter_ns(); result=fn(); ms=(time.perf_counter_ns()-start)/1e6; cost,ops=result[:2]
     if opt is not None: assert cost>=opt-1e-8
     if name in ('Held-Karp','Força bruta'): assert math.isclose(cost,opt)
     if name=='AGM' and opt: assert cost<=2*opt+1e-8
     rows.append([n,seed,name,rep+1,ms,cost,ops,100*(cost/opt-1) if opt else None,None])
    tracemalloc.start(); fn(); _,peak=tracemalloc.get_traced_memory(); tracemalloc.stop()
    for row in rows[-3:]: row[-1]=peak
    if name=='ACO': histories.extend([n,seed,i+1,c] for i,c in enumerate(result[2]))
 d=instancia(14,101); opt=dinamico(d)[0]
 for alpha,beta,rho in [(1,2,.5),(0,2,.5),(2,2,.5),(1,0,.5),(1,4,.5),(1,2,.1),(1,2,.9)]:
  for seed in [201,202,203]:
   t=time.perf_counter_ns(); c,ops,h,r=aco(d,seed,20,60,alpha,beta,rho); sensitivity.append([alpha,beta,rho,seed,c,100*(c/opt-1),(time.perf_counter_ns()-t)/1e6])
 for file,header,data in [('resultados.csv',['n','semente','algoritmo','repeticao','tempo_ms','distancia','operacoes','gap_pct','pico_bytes'],rows),('convergencia.csv',['n','semente','iteracao','melhor_distancia'],histories),('sensibilidade.csv',['alpha','beta','rho','semente_aco','distancia','gap_pct','tempo_ms'],sensitivity)]:
  with (ROOT/file).open('w',newline='',encoding='utf-8-sig') as f: w=csv.writer(f);w.writerow(header);w.writerows(data)
 (ROOT/'ambiente.json').write_text(json.dumps(dict(python=platform.python_version(),plataforma=platform.platform(),medicoes=len(rows),sensibilidade=len(sensitivity),formigas=20,iteracoes=60),indent=2))
if __name__=='__main__':main()
