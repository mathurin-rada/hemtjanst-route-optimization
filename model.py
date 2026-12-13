import csv, math, random
from pathlib import Path
ROOT=Path(__file__).parent

def load():
    with (ROOT/'data/visits.csv').open() as f:
        return [{k:(v if k=='id' else int(v)) for k,v in r.items()} for r in csv.DictReader(f)]

def travel(a,b):
    # Synthetic planar coordinates in metres; assumed 12 km/h and 20% detour.
    return math.ceil(math.hypot(a['x']-b['x'],a['y']-b['y'])*1.2/200)

def schedule(order):
    depot={'x':0,'y':0}; prev=depot; t=0; rest=0; rows=[]; total=0
    for v in order:
        d=travel(prev,v); total+=d
        start=max(t+d,v['earliest'])
        # Fixed lunch 11:30–12:00; neither travel nor care overlaps lunch.
        if not rest and start+v['duration']>270:
            t=max(t,300); rest=30; start=max(t+d,v['earliest'])
        end=start+v['duration']; late=max(0,start-v['latest'])
        rows.append(dict(id=v['id'],travel=d,start=start,end=end,late=late,care=v['duration']))
        t=end; prev=v
    d=travel(prev,depot); total+=d
    if not rest and t+d>270: t=max(t,300); rest=30
    finish=t+d
    if not rest: finish=max(finish,300); rest=30
    return rows,dict(travel=total,care=sum(r['care'] for r in rows),late=sum(r['late'] for r in rows),late_visits=sum(r['late']>0 for r in rows),finish=finish,overtime=max(0,finish-480))

def score(order):
    _,m=schedule(order)
    return (m['overtime'],m['late'],m['travel'],m['finish'])

def optimize(visits):
    # Deterministic multistart pair-swap local search; no optimality guarantee.
    rng=random.Random(42); best=list(visits)
    for run in range(12):
        current=list(visits)
        if run: rng.shuffle(current)
        while True:
            candidate=current; s=score(current)
            for i in range(len(current)):
                for j in range(i+1,len(current)):
                    trial=current.copy(); trial[i],trial[j]=trial[j],trial[i]
                    q=score(trial)
                    if q<s: candidate,s=trial,q
            if candidate is current: break
            current=candidate
        if score(current)<score(best): best=current
    return best

def clock(t): return f'{7+t//60:02d}:{t%60:02d}'

if __name__=='__main__':
    v=load()
    for name,order in [('Baseline',v),('Optimerad',optimize(v))]:
        rows,m=schedule(order); print(name,m)
        for r in rows: print(r['id'],clock(r['start']),clock(r['end']), 'sen',r['late'])
