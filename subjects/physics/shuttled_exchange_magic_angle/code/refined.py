from report import load
def show(name):
    for k,r in sorted(load(name).items()):
        z=r['spec']
        print(k,*(f"{v:.5g}" for v in [r['roots'][0],r['m4'],r['m6'],r.get('err0',0),*[z[i]['shift'] for i in ('10','30','100','300')],z['30']['raw']/z['30']['ax'],z['100']['raw']/z['100']['ax']]))
if __name__=='__main__':show('refine')
