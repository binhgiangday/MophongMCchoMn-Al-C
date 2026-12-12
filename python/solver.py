"""Float64 companion to the MATLAB solver. No parallel updates or fast math."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from numba import njit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = ROOT / "results/M04"
COLUMNS = "e mx my mz Ax Ay Az Cx Cy Cz Gx Gy Gz acceptance".split()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def material():
    """Pin the verified M00 files (LF-normalized to permit CRLF checkouts)."""
    registry = DATA / "source_registry.csv"
    with registry.open(encoding="utf8") as stream:
        records = list(csv.DictReader(stream))
    enabled = [r for r in records if r["simulation_eligible"] == "true"]
    if len(enabled) != 1 or any(r["simulation_eligible"] not in ("true", "false") for r in records):
        raise ValueError("Invalid registry")
    selected = enabled[0]
    folder = DATA / "standardized"
    files = [folder / f"nieves2017_{name}" for name in ("material.json", "exchange.csv")]
    hashes = [hashlib.sha256(f.read_text(encoding="utf8").encode()).hexdigest() for f in files]
    if hashes != ["c6bfadeb5e6712f5d48506961533d268e057412780be1b9b0f88ec5945506717",
                  "2604eb38ac1a625020fcb036a420f263c4fd365b2664bb5f7a0c6cd7010fbb79"]:
        raise ValueError("Revalidate changed standardized inputs before use")
    src = json.loads(files[0].read_text(encoding="utf8"))
    if (selected["dataset_id"] != src["dataset_id"] or selected["verification_status"] != "verified"
            or selected["dataset_type"] != "pair_exchange" or not src["simulation_eligible"]
            or selected["composition"] != src["composition"] or selected["DOI_or_article_id"] != src["DOI"]):
        raise ValueError("Ineligible dataset")
    with files[1].open(encoding="utf8") as stream:
        exchange = [float(row["J_standard_meV"]) for row in csv.DictReader(stream)]
    constants = src["constants"]
    volume = src["primitive_volume"]["standard_value"] * constants["metre_per_angstrom"]**3
    moment = src["magnetic_moments"]["effective_Mn"]["standard_value"] * 9.2740100657e-24
    ku = src["anisotropy"][src["anisotropy"]["default_key"]]["standard_value"]
    return dict(dataset=src["dataset_id"], DOI=src["DOI"], hashes=hashes, J=exchange,
                kB=constants["kB_meV_per_K"], ku=ku, Ms=moment/volume, mu0=1.25663706127e-6)


def lattice(L, mat):
    if not isinstance(L, int) or L < 4 or L % 2:
        raise ValueError("M04 requires even cubic lattices, L >= 4")
    xyz = np.column_stack(np.unravel_index(np.arange(L**3), (L,)*3, order="F"))
    x, y, z = xyz.T
    signs = np.column_stack([(-1.)**z, (-1.)**(x+y), (-1.)**(x+y+z)])
    directions = [1, -1]
    plane = [(1,0), (-1,0), (0,1), (0,-1)]
    shells = [[(a,b,0) for a,b in plane], [(0,0,c) for c in directions],
              [(a,b,0) for a in directions for b in directions],
              [(a,b,c) for a,b in plane for c in directions],
              [(a,b,c) for a in directions for b in directions for c in directions]]
    offsets = np.vstack(shells)
    w = np.repeat(mat["J"], [len(shell) for shell in shells])
    nb = ((xyz[:,None,:]+offsets) % L) @ np.array([1,L,L*L])
    return xyz, offsets, nb, w, signs


def directions(uv):
    u = 2*uv[:,0]-1
    phi = 2*np.pi*uv[:,1]
    r = np.sqrt(1-u*u)
    return np.column_stack((r*np.cos(phi), r*np.sin(phi), u))


def draws(rng, sweeps, sites):
    # Four consecutive uniforms per attempt, independent of checkpoint boundaries.
    raw = rng.random((sweeps*sites,4))
    return (raw[:,0]*sites).astype(np.int64), directions(raw[:,1:3]), raw[:,3].copy()


def totals(s, nb, w, signs, ku):
    energy = -.5*np.einsum("ij,ikj,k->", s, s[nb], w) - ku*np.sum(s[:,2]**2)
    return np.r_[energy, s.sum(axis=0), (signs.T@s).ravel()]


@njit
def evolve(s, sums, nb, w, signs, ku, thermal, sites, proposals, uniforms, replay, fixture):
    """Mutate spins and 13 sums sequentially. Optional per-attempt audit matrices."""
    n = len(s)
    trace = np.empty((len(sites)//n,14))
    accepted = 0
    for step in range(len(sites)):
        i = sites[step]
        hx = hy = hz = 0.
        for k in range(len(w)):
            j = nb[i,k]
            hx += w[k]*s[j,0]
            hy += w[k]*s[j,1]
            hz += w[k]*s[j,2]
        dx = proposals[step,0]-s[i,0]
        dy = proposals[step,1]-s[i,1]
        dz = proposals[step,2]-s[i,2]
        de = -(dx*hx+dy*hy+dz*hz)-ku*(proposals[step,2]**2-s[i,2]**2)
        take = de <= 0 or np.log(uniforms[step]) < -de/thermal
        if len(replay):
            replay[step,0] = de
            replay[step,1] = take
        if take:
            accepted += 1
            sums[0] += de
            for axis in range(3):
                delta = proposals[step,axis]-s[i,axis]
                s[i,axis] = proposals[step,axis]
                sums[1+axis] += delta
                for channel in range(3):
                    sums[4+3*channel+axis] += signs[i,channel]*delta
        if (step+1) % n == 0:
            row = step//n
            for k in range(13):
                trace[row,k] = sums[k]/n
            trace[row,13] = accepted/n
            accepted = 0
            if len(fixture):
                for axis in range(3):
                    fixture[row,axis] = np.mean(s[:,axis]**2)
                fixture[row,3] = np.dot(s[0],s[n-1])
    return trace


def advance(s, sums, graph, ku, thermal, rng, sweeps, fixture=None):
    if not np.isfinite(thermal) or thermal <= 0 or sweeps <= 0:
        raise ValueError("Positive thermal energy and number of sweeps required")
    random_inputs = draws(rng, sweeps, len(s))
    audit = np.empty((0,2))
    if fixture is None:
        fixture = np.empty((0,4))
    return evolve(s, sums, *graph, ku, thermal, *random_inputs, audit, fixture)
