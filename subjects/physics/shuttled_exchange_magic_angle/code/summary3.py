from report import load
import numpy as np
def show(stage):
    print("config gap occ_center errParity Qxx Qyy t_z |dy| Z10 Z30 Z300 sum30 sum300 Zmin/ax30 total@Z/ax30")
    for key,r in sorted(load(stage).items()):
        if r['J'] is None: print(key,r['E'],r['quartet']); continue
        z,m=r['Z'],r['M']
        s=r['spec']
        j=s['30']
        print(key,*(f"{v:.5g}" for v in [r['J'],r['occ'][0][1],max(z['even'],m['odd']),*z['Q'][:2],z['theta'] or 0,abs(m['dip'][1]),*[s[k]['opt'][0] for k in ('10','30','300')],j['opt'][2],s['300']['opt'][2],j['atZ'][0]/j['at90'][0],sum(j['atZ'])/sum(j['at90'])]))
if __name__=='__main__':show("tri")


