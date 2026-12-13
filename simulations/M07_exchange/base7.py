"""Use M05 validated batch and checked prefix continuation without changing old paths."""
import shutil
import campaign as c

OUT = c.ROOT/"results/M07"
RAW = OUT/"raw"


def base():
    c.OUT, c.RAW = OUT, RAW
    jobs = []
    for L, temps, starts in [(16,[630],["fm","random"]), (20,[615,625,635],["fm"]), (4,[635],["fm"])]:
        eq,n = c.SCHEDULE[3 if L==4 else 5]
        for T in temps:
            for start in starts:
                for _ in range(3):
                    jobs.append(dict(L=L,T=T,start=start,seed=71000+len(jobs),equil=eq,measure=n))
    for i in [0,2,4,6,8,10,12,14,15]:
        group = jobs[i:i+(1 if i==14 else 3 if i==15 else 2)]
        for stop in ([70000,None] if 6<=i<14 else [None]):
            key = f"A{i:02d}"+("half" if stop else "")
            if (OUT/"mcs"/key/"timings.json").exists():
                continue
            sweeps = sum(j["equil"]+j["measure"] for j in group)
            attempts = sweeps*group[0]["L"]**3//(2 if 6<=i<14 else 1)
            print(key,attempts,"estimated seconds",attempts/(6e6*min(2,len(group))),
                  "full bytes",220*sweeps,"free",shutil.disk_usage(OUT).free,flush=True)
            c.batch(key,group,stop)


if __name__=="__main__":
    base()
