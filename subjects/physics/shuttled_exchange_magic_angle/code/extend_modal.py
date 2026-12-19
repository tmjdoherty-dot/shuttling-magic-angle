import modal,json,os
image=(modal.Image.debian_slim(python_version="3.11").pip_install("numpy==2.2.6","scipy==1.15.3")
       .env({"OMP_NUM_THREADS":"1","OPENBLAS_NUM_THREADS":"1","MKL_NUM_THREADS":"1"})
       .add_local_python_source("dqd","extend"))
app=modal.App("dqd-extension",image=image)

@app.function(cpu=1,memory=4096,timeout=300)
def task(cfg):
    import extend
    return extend.run(cfg)

@app.local_entrypoint()
def main(stage:str="pilot"):
    import extend
    path=os.path.join(os.path.dirname(__file__),"../data/data_"+stage+".jsonl")
    with open(path,"a+") as f:
        f.seek(0)
        done={json.loads(l)["name"] for l in f}
        todo=[p for p in extend.configs(stage) if p["name"] not in done]
        print(len(todo),"pending",flush=True)
        for r in task.map(todo,order_outputs=False):
            f.write(json.dumps(r,allow_nan=False)+"\n")
            f.flush()
            print(r["name"],r["J"],r.get("q"),round(r["secs"],2),flush=True)

