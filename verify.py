"""Independent reconstruction with GeoLOD IDs, integer frame centers and real normal equations."""
import csv,json,math,re,unicodedata,statistics,sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from inputs import check
check()
from collections import defaultdict,Counter
base=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Run without -O')
def table(path):
    with (base/path).open(encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))
geo=table('data/geo.csv')
ids={a['geolod_id']:a['entry_id'] for a in geo}
assert len(ids)==len(geo)==8788
G={};places=defaultdict(list);name={};ll={};members=defaultdict(list)
for a in geo:
    i=a['entry_id']
    G[i]=ids[a['preferred_id'] or a['geolod_id']]
    members[G[i]].append(i)
    places[i.partition('-')[0]].append(i)
    name[i]=re.sub(r'\s+','',unicodedata.normalize('NFKC',a['body'])).translate(str.maketrans('龍澤國會臺廣佛靈龜櫻','竜沢国会台広仏霊亀桜'))
    ll[i]=a['latitude'],a['longitude']
X={};Y={}
for p in (base/'data').glob('*.json'):
    for a in json.loads(p.read_bytes())['selections'][0]['members']:
        obj=a['metadata'][0]['value'][0]
        key=re.search(r'>(\d+-\d+)</a>',obj['resource']['chars'])[1]
        x,y,w,h=map(int,obj['on'].rsplit('=',1)[1].split(','))
        X[key]=2*x+w
        Y[key]=2*y+h
assert G.keys()==X.keys()
expected=defaultdict(set)
for m in members.values():
    for i in m:
        for j in m:
            if i.split('-')[0]!=j.split('-')[0]:expected[i,j.split('-')[0]].add(j)
totals=Counter();bygroup=defaultdict(list);fan=Counter()
def sole(v):return v[0] if len(v)==1 else ''
def spatial(i,pool,links):
    n=len(links)
    if n<3:return ''
    xx,yy,u,v=[[d[p[k]] for p in links] for d,k in [(X,0),(Y,0),(X,1),(Y,1)]]
    def cov(a,b):return n*sum(s*t for s,t in zip(a,b))-sum(a)*sum(b)
    h=cov(xx,xx)+cov(yy,yy)
    a=cov(xx,u)+cov(yy,v)
    b=cov(xx,v)-cov(yy,u)
    if not h or not (a or b):return ''
    dx=n*X[i]-sum(xx);dy=n*Y[i]-sum(yy)
    tx=sum(u)*h+a*dx-b*dy;ty=sum(v)*h+b*dx+a*dy
    dist={j:round(math.hypot(n*h*X[j]-tx,n*h*Y[j]-ty)/(2*n*h),6) for j in pool}
    best=min(dist.values())
    return sole([j for j in pool if dist[j]==best])
for r in table('results/queries.csv'):
    i,t=r['query'],r['map']
    gold=expected.pop((i,t))
    assert gold==set(r['truth'].split()) and G[i]==r['group'] and name[i]==r['body']
    same=[j for j in places[t] if name[j] and name[j]==name[i]]
    case=['none','unique','multiple'][min(len(same),2)]
    assert case==r['stratum']
    pred=[sole(same),sole([j for j in places[t] if ll[j]==ll[i] and '' not in ll[i]])]
    links=[]
    if not pred[0]:
        S,T=defaultdict(list),defaultdict(list)
        for j in places[i.split('-')[0]]:S[G[j]].append(j)
        for j in places[t]:T[G[j]].append(j)
        pairs=[(S[g][0],T[g][0]) for g in S.keys() & T.keys() if g!=G[i] and len(S[g])==len(T[g])==1]
        links=sorted(pairs,key=lambda p:((X[p[0]]-X[i])**2+(Y[p[0]]-Y[i])**2,p))[:6]
    assert links==[tuple(s.split(':')) for s in r['anchors'].split()],i
    pred.append(pred[0] or spatial(i,same or places[t],links))
    assert pred==[r[m] for m in 'ABC'],(i,t,pred,r)
    bygroup[G[i]].append([int(j in gold) for j in pred])
    for method,j in zip('ABC',pred):
        outcome='hit' if j in gold else 'miss' if j else 'hold'
        totals['all',method,outcome]+=1
        totals[case,method,outcome]+=1
    if case!='unique':fan[case,len(links),pred[2] in gold]+=1
assert not expected
summary=table('results/summary.csv')
assert len(summary)==len({(s['stratum'],s['method']) for s in summary})==12
for r in summary:
    vals=[totals.pop((r['stratum'],r['method'],s),0) for s in ('hit','miss','hold')]
    assert [sum(vals),*vals]==[int(r[s]) for s in ('n','hit','miss','hold')]
assert not totals
print('PASS GeoLOD groups, all targets, excluded anchors, predictions and 12 summary rows')
print(sys.version)
for idx,m in enumerate('ABC'):
    rates=[statistics.mean(a[idx] for a in v) for v in bygroup.values()]
    print(m,len(rates),'group mean %.6f'%statistics.mean(rates),'all directions hit',rates.count(1))
print('verified queries',sum(map(len,bygroup.values())))
