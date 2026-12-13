import json, math
from pathlib import Path
import numpy as np
from xgboost import XGBRegressor

ROOT=Path(__file__).parent
rng=np.random.default_rng(42)
# All route records below are generated, not BTS observations. Names locate illustrative markets only.
airports={'SEA':[-122.31,47.45],'SFO':[-122.38,37.62],'LAX':[-118.41,33.94],'DEN':[-104.67,39.86],'DFW':[-97.04,32.90],'DAL':[-96.85,32.85],'ORD':[-87.90,41.98],'ATL':[-84.43,33.64],'MCO':[-81.31,28.43],'JFK':[-73.78,40.64],'LGA':[-73.87,40.78],'EWR':[-74.17,40.69],'MIA':[-80.29,25.80],'BOS':[-71.01,42.36],'PHX':[-112.01,33.44],'LAS':[-115.15,36.08]}
routes=[('DFW','LAX',17000),('LAX','JFK',22000),('JFK','LAX',21500),('ORD','LGA',14000),('LGA','ORD',13500),('ATL','MCO',11200),('MCO','ATL',10800),('SEA','DEN',8500),('SFO','BOS',6500),('DFW','MIA',9500),('DAL','LAS',3900),('PHX','SFO',2800)]
months=[y*12+m-1 for y in range(2015,2027) for m in range(1,13) if not 2020<=y<=2021 and (y<2026 or m<=2)]
records={}; samples=[]
for ri,(o,d,base) in enumerate(routes):
  for ci,carrier in enumerate(['Carrier A','Carrier B','Carrier C']):
    key=f'{o}-{d}|{carrier}'; series={}; noise=0.; supply=0.; phase=rng.uniform(-.4,.4); lfbase=rng.uniform(.68,.86)
    for m in months:
      year,mo=divmod(m,12); angle=2*np.pi*mo/12; season=1+.16*np.sin(angle-1.0+phase)+.07*np.cos(2*angle+.3)
      noise=.63*noise+rng.normal(0,.045); supply=.8*supply+rng.normal(0,.04)
      growth=1+.016*(year-2015); level=base*[1,.68,.43][ci]; seats=max(400,round(level*growth*(1+.10*np.sin(angle-.8)+supply)/50)*50)
      rivals=round(level*(.8+.35*ci)*(1+.12*np.sin(angle+.3)+rng.normal(0,.035))/50)*50
      lf=np.clip(lfbase*season+noise-.10*supply-.035*(rivals/max(level,1)-(.8+.35*ci)),.42,.98)
      pax=int(round(seats*lf)); dep=max(1,round(seats/(150+ci*15)))
      series[m]=[pax,int(seats),int(max(0,rivals)),dep]
    records[key]={'origin':o,'destination':d,'carrier':carrier,'months':[[m,*vals] for m,vals in series.items()]}
    for m in months:
      if not all(k in series for k in (m,m-1,m-2,m-11,m+1)):continue
      p,s,r,dep=series[m]; y=series[m+1][0]; angle=2*np.pi*((m+1)%12)/12
      x=[p,s,r,p/s,dep,series[m-1][0],series[m-2][0],series[m-11][0],(p+series[m-1][0]+series[m-2][0])/3,math.sin(angle),math.cos(angle)]
      samples.append((m+1,x,y))
X=np.array([s[1] for s in samples]); Y=np.array([s[2] for s in samples]); M=np.array([s[0] for s in samples]); tr=M<=2022*12+11; cal=(M>=2023*12)&(M<=2023*12+11); te=M>=2024*12
model=XGBRegressor(n_estimators=140,max_depth=4,learning_rate=.06,subsample=.9,colsample_bytree=.9,reg_lambda=2,random_state=42,n_jobs=2)
model.fit(X[tr],np.log1p(Y[tr])); booster=model.get_booster(); trees=[json.loads(s) for s in booster.get_dump(dump_format='json')]
# Extract compact, portable tree nodes: [feature, cutoff, left, right] or [leaf].
def flatten(tree):
    nodes=[]
    def add(n):
      i=len(nodes);nodes.append(None)
      if 'leaf' in n:nodes[i]=[n['leaf']]
      else:
        children={c['nodeid']:c for c in n['children']}; a=add(children[n['yes']]);b=add(children[n['no']]);nodes[i]=[int(n['split'][1:]),n['split_condition'],a,b]
      return i
    add(tree);return nodes
portable=[flatten(t) for t in trees]
def walk(t,x):
    i=0
    while len(t[i])>1:
      f,v,a,b=t[i];i=a if x[f]<v else b
    return t[i][0]
base=float(model.predict(X[:1])[0])-sum(walk(t,X[0]) for t in portable)
pred=lambda a: np.maximum(0,np.expm1(model.predict(a)))
check=np.array([base+sum(walk(t,x.astype(np.float32)) for t in portable) for x in X[te][:200]])
assert np.max(np.abs(check-model.predict(X[te][:200])))<1e-4
res=np.sort(np.abs(Y[cal]-pred(X[cal]))); q={str(c):float(res[min(len(res)-1,math.ceil((len(res)+1)*c/100)-1)]) for c in (90,95)}
yp=pred(X[te]);wm=lambda p:float(100*np.abs(Y[te]-p).sum()/Y[te].sum());stats={'train':int(tr.sum()),'cal':int(cal.sum()),'test':int(te.sum()),'wmape':wm(yp),'naive':wm(X[te,0]),'seasonal':wm(X[te,7]),'coverage':{str(c):float(100*np.mean(np.abs(Y[te]-yp)<=q[str(c)])) for c in (90,95)},'rmse':float(np.sqrt(np.mean((Y[te]-yp)**2)))}
D={'airports':airports,'routes':records,'routeList':[f'{o}-{d}' for o,d,b in routes],'trees':portable,'base':base,'q':q,'stats':stats,'features':['Current passengers','Current seats','Current rival seats','Current load factor','Current departures','Previous-month passengers','Two-month-lag passengers','Same target month last year','Three-month mean incl. current','Target month sin','Target month cos']}
(ROOT/'model-data.json').write_text(json.dumps(D,separators=(',',':')))
print(stats,q,'size', (ROOT/'model-data.json').stat().st_size)
