import modal,json,os
image=(modal.Image.debian_slim(python_version="3.11").pip_install("numpy==2.2.6","scipy==1.15.3")
       .env({"OMP_NUM_THREADS":"1","OPENBLAS_NUM_THREADS":"1","MKL_NUM_THREADS":"1"})
       .add_local_python_source("dqd","nextpass","triple","servo","nodes","tracking","metal","pulses","fourth"))
app=modal.App("exchange-tests",image=image)

@app.function(cpu=1,memory=5500,timeout=300)
def task(cfg):
    import fourth
    return fourth.run(cfg)

@app.local_entrypoint()
def main(stage:str="edgepilot"):
    import fourth
    path=os.path.join(os.path.dirname(__file__),"../data/data_"+stage+".jsonl")
    with open(path,"a+") as f:
        f.seek(0)
        done={json.loads(l)["name"] for l in f}
        todo=[p for p in fourth.configs(stage) if p["name"] not in done]
        print(len(todo),"pending",flush=True)
        for r in task.map(todo,order_outputs=False):
            f.write(json.dumps(r,allow_nan=False)+"\n")
            f.flush()
            print(r["name"],str(r.get("summary"))[:220],round(r["secs"],2),flush=True)









