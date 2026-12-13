"""Three independent S6 chains with validated M04 resumable segments."""
import json
import multiprocessing
import shutil
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter
import campaign as c

OUT = c.ROOT/"results/M08"
RAW = OUT/"raw"
JOBS = [dict(seed=i,L=20,T=615,start="fm",equil=80000,measure=200000)
        for i in (81001,81002,81003)]


def run():
    c.OUT,c.RAW = OUT,RAW
    RAW.mkdir(exist_ok=True)
    folder = OUT/"baseline_completion"
    plan = dict(**c.guard(),jobs=JOBS)
    path = folder/"plan.json"
    if path.exists():
        assert json.loads(path.read_text())==plan
    else:
        c.dump(path,plan)
    c.compile_kernel()
    for end in range(70000,280001,70000):
        file = folder/f"wave{end}.json"
        if file.exists():
            continue
        free = shutil.disk_usage(OUT).free
        assert free>50_000_000
        stop = None if end==280000 else end
        print(end,"attempts",1680000000,"forecast s",1680/4.8,"bytes",35000000,"free",free,flush=True)
        t = perf_counter()
        with ProcessPoolExecutor(max_workers=2,mp_context=multiprocessing.get_context("fork")) as pool:
            rows = list(pool.map(c.worker,[(j,stop) for j in JOBS]))
        elapsed = perf_counter()-t
        c.dump(file,dict(end=end,wall=elapsed,attempts=1680000000,chains=rows))
        print("wall_s",elapsed,"attempts/s",1680000000/elapsed,flush=True)


if __name__=="__main__":
    run()
