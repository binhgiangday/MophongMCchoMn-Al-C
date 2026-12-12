"""Render the existing M02 smoke-test CSV if Octave has no graphics toolkit."""

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_summary(path):
    with path.open(newline="", encoding="utf-8") as source:
        rows = sorted(csv.DictReader(source), key=lambda row: float(row["T_K"]))

    temperature = [float(row["T_K"]) for row in rows]
    panels = [
        ("m_magnitude", "Mean |m|"),
        ("mz_abs", "Mean |m_z|"),
        ("e_meV_per_spin", "Energy per spin (meV)"),
        ("chi_z_per_meV", "Signed susceptibility (1/meV)"),
        ("chi_abs_per_meV", "Absolute estimator (1/meV)"),
        ("Cv_meV_per_spin_K", "Specific heat (meV/spin/K)"),
        ("binder", "Easy-axis Binder cumulant"),
        (("A_mag", "C_mag", "G_mag"), "Staggered order magnitude"),
        ("acceptance", "Acceptance fraction"),
    ]
    fig, axes = plt.subplots(3, 3, figsize=(13, 9), layout="constrained")
    for axis, (columns, title) in zip(axes.flat, panels):
        if isinstance(columns, str):
            columns = (columns,)
        for column in columns:
            axis.plot(temperature, [float(row[column]) for row in rows], "-o",
                      label=column[0] if len(columns) > 1 else None)
        axis.set(xlabel="Temperature (K)", title=title)
        axis.grid(alpha=0.22)
        if len(columns) > 1:
            axis.legend(title="AFM")
    fig.suptitle("τ-MnAl, 6 × 6 × 6 spins · M02 smoke test\nPreliminary, not converged")
    fig.savefig(path.with_name("observables.png"), dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    plot_summary(Path(sys.argv[1]))
