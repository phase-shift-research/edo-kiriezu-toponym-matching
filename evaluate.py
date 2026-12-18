import csv,json,re,sys,unicodedata
from collections import defaultdict,Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from inputs import check
check()
D=Path(__file__).resolve().parent
def read(file):
    with (D/file).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
rows=read('data/owariya.csv')
root={r['entry_id']:r['preferred_entry_id'] or r['entry_id'] for r in rows}
num=lambda k:int(k.split('-')[0])
def norm(s):
    return ''.join(unicodedata.normalize('NFKC',s).split()).translate(str.maketrans('龍澤國會臺廣佛靈龜櫻','竜沢国会台広仏霊亀桜'))
names={r['entry_id']:norm(r['body']) for r in rows}
public={r['entry_id']:(r['latitude'],r['longitude']) for r in rows}
xy={}
maps=defaultdict(list)
groups=defaultdict(lambda:defaultdict(list))
for k,g in root.items():
    assert root[g]==g
    maps[num(k)].append(k)
    groups[g][num(k)].append(k)
for n in sorted(maps):
    canvas=set()
    for t in json.loads((D/f'data/{n}.json').read_bytes())['selections'][0]['members']:
        a=t['metadata'][0]['value'][0]
        k=re.search(r'#(\d+-\d+)',a['resource']['chars'])[1]
        assert num(k)==n and k not in xy and a['on']==t['@id']
        canvas.add(t['@id'].split('#')[0])
        x,y,w,h=map(int,t['@id'].split('=')[-1].split(','))
        xy[k]=complex(x+w/2,y+h/2)
    assert len(canvas)==1
assert len(xy)==len(rows)==8788 and xy.keys()==root.keys()
anchors=defaultdict(dict)
queries=[]
for g,M in groups.items():
    for a in M:
        for b in M:
            if a==b:continue
            if len(M[a])==len(M[b])==1:anchors[a,b][g]=(M[a][0],M[b][0])
            queries.extend((g,k,b,M[b]) for k in M[a])
print(len(maps),len(groups),len({g for g,*_ in queries}),len(queries),len(anchors),Counter(len(M) for M in groups.values()))
if '--pilot' in sys.argv:sys.exit()
def local(k,pool,pairs):
    # No public coordinates or evaluation labels are passed to the estimator.
    order=sorted(pairs,key=lambda p:(abs(xy[p[0]]-xy[k])**2,p))[:6]
    if len(order)<3:return '',order
    X,Y=zip(*[(xy[u],xy[v]) for u,v in order])
    x,y=sum(X)/len(X),sum(Y)/len(Y)
    den=sum(abs(u-x)**2 for u in X)
    if not den:return '',order
    s=sum((u-x).conjugate()*(v-y) for u,v in zip(X,Y))/den
    if abs(s)<1e-12:return '',order
    z=y+s*(xy[k]-x)
    scores=sorted((round(abs(xy[j]-z),6),j) for j in pool)
    return (scores[0][1] if scores[0][0]!=scores[1][0] else ''),order
out=D/'results'
out.mkdir(exist_ok=True)
counts=Counter()
with (out/'queries.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f)
    writer.writerow('group query body map truth stratum A B C anchors'.split())
    for g,k,b,truth in sorted(queries):
        target=maps[b]
        same=[j for j in target if names[k] and names[j]==names[k]]
        case='unique' if len(same)==1 else 'multiple' if same else 'none'
        A=same[0] if len(same)==1 else ''
        eq=[j for j in target if public[j]==public[k] and all(public[k])]
        B=eq[0] if len(eq)==1 else ''
        C,used=(A,[]) if A else local(k,same or target,[p for h,p in anchors[num(k),b].items() if h!=g])
        writer.writerow([g,k,names[k],b,' '.join(truth),case,A,B,C,' '.join(u+':'+v for u,v in used)])
        for method,j in zip('ABC',[A,B,C]):
            counts[case,method,'hold' if not j else 'hit' if j in truth else 'miss']+=1
with (out/'summary.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['stratum','method','n','hit','miss','hold'])
    for c in ['all','unique','multiple','none']:
        for m in 'ABC':
            t=[sum(v for (cc,mm,ss),v in counts.items() if mm==m and ss==s and c in (cc,'all')) for s in ['hit','miss','hold']]
            w.writerow([c,m,sum(t),*t])
            print(c,m,sum(t),*t)
