"""Run in code/ after Modal stages. Summaries and numerical regression tests on saved records."""
from pathlib import Path
import numpy as np,json
def load(stage,count):
    with (Path(__file__).parent/'../data'/('data_'+stage+'.jsonl')).open() as f:
        rows=list(map(json.loads,f))
    R={r['name']:r for r in rows}
    assert len(R)==len(rows)==count
    return R
A=2*38.0998/.19/2.33/4
def gain(d,t,l,a):
    k=np.linspace(0,10/l,501)
    def power(r):
        b,c,e=r['m'][2:]
        F=(-b+(c-a*b)*k**2+(-e+a*c-b*a*a/2)*k**4)*k**6*np.exp(-a*k*k)
        return np.trapezoid(F*F*np.exp(-.5*l*l*k*k),k)/r['ax'][[10,30,60,100].index(l)]
    return power(d)/power(t)
def moments():
    R=load('third2',16)
    print("Gaussian width",A,"norm ratio",6/(5.5*6.5*7.5))
    rng=np.random.default_rng(42)
    for j,l in enumerate([10,30,60,100]):
        true=[]; fit=[]; raw=[]
        for name,r in sorted(R.items()):
            d,t=r['double'],r['triple']
            true.append(d['ratio'][j]/t['ratio'][j])
            fit.append(gain(d,t,l,A))
            raw.append(gain(d,t,l,0))
            if l==30:print(name,*('%.5g'%x[-1] for x in [true,fit,raw]))
        err=lambda x:np.abs(np.array(x)/true-1)
        ctrl=np.median(err([rng.permutation(fit) for _ in range(500)]))
        print(l,'median,max,raw median,shuffled median',np.median(err(fit)),max(err(fit)),np.median(err(raw)),ctrl)
        if l==30:assert max(err(fit))<.15 and sum(np.array(true)<1)==2
    for stage in ['holdfull','shift']:
        H=load(stage,6)
        for k,r in sorted(H.items()):
            print(stage,k,np.round(r['ratios'][1][:9],5),'transfer',r['ratios'][-1][3])
            if stage=='holdfull':assert r['ratios'][1][6]<1<r['ratios'][1][7]
def readout():
    t=.423/np.sqrt(2)
    for a in [5,200,400]:
        n=1/(2*np.pi*t*1e-6*.807*np.exp(-.5)*500*a/5)**2
        print(a,'shots at known quadrature, integration time, dual quadrature estimate',n,n*1e-4,n*2e-4)
    G=load("gainfull",12)
    assert max(abs(r["summary"][4]) for r in G.values())<.005
    for k,r in sorted(load("shotfull",20).items()):
        if "6000_" in k:print(k,np.round(r["summary"],5))


def gate():
    G=load("edge",24)
    for k,r in sorted(G.items()):
        if "_Q_" not in k:continue
        ratios=[w["sim"][0]/r["rows"][2]["sim"][0] for w in r["rows"] if w["sim"]]
        print(k,np.round(r["summary"],3),np.round(ratios,3))
        assert max(w['sim'][2] for w in r['rows'] if w['sim'])<1e-10
    assert .37<G["30_1200_Q_1_2.0"]["summary"][6]<.39
def electrodes():
    O=load("oxrestore",12)
    B=load("barfull",8)
    for k,r in sorted(B.items()):
        b=r["logs"][-1]
        z=O[k]["logs"][-1]["start"]
        s=b["start"]
        print(k,'shape only',z["J"],z["theta"],z["ratio"][1],'with barrier',b["u"],s["J"],s["theta"],s["ratio"][1])
        assert z["J"]>5 and z["ratio"][1]<5e-10
        assert abs(s["J"]-.66)<1e-6 and abs(s["m"][2])<4e-5 and s["ratio"][1]<1e-9
if __name__=="__main__":
    gate()
    electrodes()
    readout()
    moments()


    alpha=1.3
    t=.419*alpha**(-1/alpha)
    n=1/(2*np.pi*t*1e-6*.807*np.exp(-1/alpha)*500)**2
    print("caption model",t,n,n*1e-4,n*2e-4/1600)
    for k,r in sorted(load("envelope",20).items()):
        print(k,np.round(r["summary"],5),r["rows"]["both"]["outside"])
    for k,r in load("shift",6).items():
        assert .64<r["ratios"][1][3]/r["ratios"][2][3]<.72

