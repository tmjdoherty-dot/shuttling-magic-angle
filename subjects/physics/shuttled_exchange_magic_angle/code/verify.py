"""Quick checks on saved outputs only. Run from code/."""
from report import load,np
import json,pathlib
sizes=dict(pilot=1,scan=104,gate=54,refine=34,tuned=33,pitch=12,tri0=1,tri=30,tri2=24,tri3=22,tri4=22)
def reject(s): raise ValueError(s)
for k,n in sizes.items():
    p=pathlib.Path('../data/data_'+k+'.jsonl')
    rows=[json.loads(line,parse_constant=reject) for line in p.read_text().splitlines()]
    assert len(rows)==len(set(r['name'] for r in rows))==n
    invalid=[r for r in rows if r['J'] is None]
    assert len(invalid)==(2 if k=='tri' else 0)
    for r in rows:
        if r['J'] is None: continue
        assert r['J']>0
        if 'quartet' in r:
            assert max(abs(sum(occ)-3) for occ in r['occ'])<1e-8
            assert max(abs(r[ch]['mass']) for ch in ('Z','M'))<1e-8
        else: assert abs(r['mass'])<1e-8
print(sum(sizes.values()),'unique stage outputs, 2 excluded spin orderings')
R=load('tri4')
for k,l in [('c-1.80066','300'),('c-1.788','100'),('c-1.68','30')]:
    assert k==min((j for j in R if j.startswith('c')),key=lambda j:R[j]['spec'][l]['atQ'][1])
assert abs(R['c-1.80066']['spec']['300']['atQ'][1]/R['c-1.802291']['spec']['300']['atQ'][1]-.4)<.001
for k in ('m0_60_2.0','m0.2_60_2.0'):
    s=load('refine')[k]['spec']['300']
    assert abs(s['best']/s['raw']-2/7)<.0002
for k,r in load('tuned').items():
    if k.startswith('m'): assert abs(r['m4'])<3e-6
    if k.startswith('p1.3'): assert r['q']>0 and len(r['roots'])==2
print('Power fractions, sampled optima, fourth-moment tuning and pitch check passed')
