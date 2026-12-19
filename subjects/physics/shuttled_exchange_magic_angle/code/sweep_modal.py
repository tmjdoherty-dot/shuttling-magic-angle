import json, os, sys, modal
HERE = os.path.dirname(os.path.abspath(__file__))
image = (modal.Image.debian_slim(python_version="3.11").pip_install("numpy==2.2.6", "scipy==1.15.3")
         .env({"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"})
         .add_local_python_source("dqd", "sweep"))
app = modal.App("dqd-magic-angle", image=image)


@app.function(cpu=1, memory=4096, timeout=1800)
def task(cfg):
    import sweep
    return sweep.run(cfg)


@app.local_entrypoint()
def main(out: str = "../data/data_sweep1.jsonl"):
    import sweep
    path = os.path.join(HERE, out)
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["name"] for l in open(path)}
    todo = [c for c in sweep.configs() if c["name"] not in done]
    print(f"{len(todo)} tasks ({len(done)} already saved)", flush=True)
    with open(path, "a") as f:
        for r in task.map(todo, order_outputs=False, return_exceptions=True):
            if isinstance(r, Exception):
                print("ERR", r, flush=True); continue
            f.write(json.dumps(r) + "\n"); f.flush()
            print(r["name"], f"J={r['J_ueV']:.4g}ueV th*={r['theta_star']}",
                  {k: round(v["theta_min"], 2) for k, v in r.get("mins", {}).items()}, f"{r['secs']:.0f}s", flush=True)
