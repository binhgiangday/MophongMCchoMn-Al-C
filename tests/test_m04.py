"""Run after run_m04_tests.m, with python/ and simulations/M03_validation on PYTHONPATH."""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter
import numpy as np
from scipy.integrate import quad
from solver import material, lattice, totals, evolve, advance, directions, OUTPUT, ROOT
from simulation import run, revision
from observables import estimate, acf
from statistics_mc import interval, correlation

out = OUTPUT/"validation"
mat = material()


def load(name):
    return np.loadtxt(out/(name+".csv"), delimiter=",")


def replay():
    coords, offsets, nb, w, signs = lattice(6,mat)
    np.testing.assert_array_equal(np.column_stack((coords,nb)),load("geometry"))
    np.testing.assert_array_equal(np.column_stack((offsets,w)),load("offsets"))
    s = np.zeros((216,3))
    energies = []
    for order in [np.ones(216),*signs.T]:
        s[:,2] = order
        energies.append(totals(s,nb,w,signs,mat["ku"])[0])
    s[:] = [1,0,0]
    energies.append(totals(s,nb,w,signs,mat["ku"])[0])
    np.testing.assert_allclose(energies,load("energy"),rtol=0,atol=1e-8)
    np.testing.assert_allclose((energies[-1]-energies[0])/216,mat["ku"],rtol=0,atol=1e-11)
    s = load("initial")
    sums = totals(s,nb,w,signs,mat["ku"])
    draws = load("draws")
    audit = np.zeros((216,2))
    start = perf_counter()
    evolve(s,sums,nb,w,signs,mat["ku"],650*mat["kB"],draws[:,0].astype(int)-1,
           draws[:,1:4].copy(),draws[:,4].copy(),audit,np.empty((0,4)))
    elapsed = perf_counter()-start
    ref = load("decisions")
    np.testing.assert_array_equal(audit[:,1],ref[:,1])
    np.testing.assert_allclose(audit[:,0],ref[:,0],rtol=0,atol=1e-8)
    np.testing.assert_allclose(s,load("final"),rtol=0,atol=1e-11)
    np.testing.assert_allclose(sums[:4],load("totals"),rtol=0,atol=1e-8)
    np.testing.assert_allclose(sums[1:4]/216,load("totals")[1:]/216,atol=1e-11,rtol=0)
    trace = np.column_stack((load("trace"),np.ones(8)))
    obs = estimate(trace,216,650,mat)
    keys = ["e","m","mz","abs_z","polarization_T","chi_z","chi_abs","Cv","binder",
            "A","C","G","chi_A","chi_C","chi_G","chi_abs_A","chi_abs_C","chi_abs_G"]
    np.testing.assert_allclose([obs[k] for k in keys],load("observables"),atol=1e-11,rtol=1e-10)
    for values in trace.T[:4]:
        np.testing.assert_allclose(acf(values)[0],correlation(values)[0],atol=1e-12)
    print("PASS geometry, energies, anisotropy, 216 decisions, sums, spin vectors, ACF and observables")
    print("max dE error",max(abs(audit[:,0]-ref[:,0])),"accepted",audit[:,1].sum(),"first call s",elapsed)
    return dict(energies=energies,first_call_s=elapsed,max_delta_error=max(abs(audit[:,0]-ref[:,0])))


def checkpoint():
    cfg = dict(L=6,T=650,start="random",seed=4200,equil=30,measure=130)
    with TemporaryDirectory() as tmp:
        complete, partial = Path(tmp)/"full", Path(tmp)/"split"
        ref = run(complete,cfg)
        run(partial,cfg,stop=47)
        np.testing.assert_array_equal(run(partial,cfg),ref)
        for field in ("spins","sums","rng"):
            with np.load(complete/"part-0000160/chain.npz") as a, np.load(partial/"part-0000160/chain.npz") as b:
                np.testing.assert_array_equal(a[field],b[field])
        for change in (True,False):
            if not change:
                (partial/"part-0000047/chain.npz").write_bytes(b"intentional test corruption")
            try:
                run(partial,dict(cfg,T=651 if change else 650))
            except ValueError:
                continue
            raise AssertionError("Bad checkpoint accepted")
    print("PASS bitwise replay across segment boundary, changed T and damaged archive rejected")


def synthetic():
    rows = []
    archive = {}
    for case in ["A",-2,-1,0,1,2,"U"]:
        n = 16 if case=="A" else 1 if case=="U" else 2
        ku = 2. if case=="U" else 0.
        J = 0. if isinstance(case,str) else float(case)
        nb = np.arange(n-1,-1,-1).reshape(n,1).copy()
        graph = (nb,np.array([J]),np.zeros((n,3)))
        steps = 2200 if case=="A" else 4200
        chains = []
        for rep in range(3 if n==2 else 2):
            seed = 4300+len(archive)
            rng = np.random.default_rng(seed)
            s = directions(rng.random((n,2)))
            sums = totals(s,*graph,ku)
            fixture = np.empty((steps,4))
            trace = advance(s,sums,graph,ku,1.,rng,steps,fixture)
            archive[f"seed{seed}"] = np.column_stack((trace,fixture))
            if n==16:
                assert np.all(trace[:,0]==0) and np.all(trace[:,13]==1) and trace[:,0].var()==0
                values = np.column_stack((trace[:,1:4],fixture[:,:3],np.sum(trace[:,1:4]**2,axis=1)))
                targets = [0.,0.,0.,1/3,1/3,1/3,1/16]
                names = ["mx","my","mz","sx2","sy2","sz2","m2"]
            elif n==2:
                np.testing.assert_allclose(trace[:,0]*2,-J*fixture[:,3],atol=1e-10,rtol=0)
                values = fixture[:,3:4]
                targets = [1/np.tanh(J)-1/J if J else 0.]
                names = [str(J)]
            else:
                z = trace[:,3]
                np.testing.assert_allclose(trace[:,0],-2*z*z,atol=1e-10,rtol=0)
                values = np.column_stack((z*z,z**4))
                integrals = [quad(lambda u:u**k*np.exp(2*u*u),-1,1)[0] for k in (0,2,4)]
                targets = np.array(integrals[1:])/integrals[0]
                names = ["u2","u4"]
            chains.append(values[200:])
        for col,(name,target) in enumerate(zip(names,targets)):
            py = interval([chain[:,col] for chain in chains])
            if case=="U":
                octv = interval([load(f"uniaxial{i}")[200:]**(2*col+2) for i in (4111,4112)])
            else:
                source = ROOT/"results/M03"/("A" if n==16 else "B")/"comparison.csv"
                with source.open() as f:
                    old = next(row for row in csv.DictReader(f) if row["key"]==name)
                octv = {k:float(old[k]) for k in ("mean","se","max_tau","blocks")}
            diff = (py["mean"]-octv["mean"])/np.hypot(py["se"],octv["se"])
            passed = all(v["blocks"]>=20 and v["max_tau"]<=20 and
                         abs(v["mean"]-target)<=4*v["se"] for v in (py,octv)) and abs(diff)<=4
            rows.append(dict(key=name,target=target,python=py["mean"],se=py["se"],octave=octv["mean"],
                             oct_se=octv["se"],z=diff,max_tau=max(py["max_tau"],octv["max_tau"]),passed=passed))
    print("Synthetic rows",len(rows),"max |z|",max(abs(r["z"]) for r in rows))
    if not all(r["passed"] for r in rows):
        raise AssertionError([r for r in rows if not r["passed"]])
    print("PASS free spins, reciprocal pair, uniaxial quadrature and independent chain comparisons")
    return rows,archive


if __name__=="__main__":
    result = replay()
    checkpoint()
    rows,archive = synthetic()
    if not (out/"gates.json").exists():
        with (out/"comparison.csv").open("x",newline="") as f:
            writer = csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        with (out/"synthetic.npz").open("xb") as f:
            np.savez_compressed(f,**archive)
        result.update(revision=revision(),status="PASS",mat=mat)
        (out/"gates.json").write_text(json.dumps(result,indent=2)+"\n")
