#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:05 KST · v1.1.0 (local build pending release)
"""09_make_fig6_monomer.py — Figure 6: v1.1.0 monomer AF3 job (seed 269001) vs the complexes.

Panels
  A  pTM — monomer (0.92) vs complex chain pTM A (0.90) and complex ipTM (0.74–0.75)
  B  full-length mean pLDDT — monomer vs complex chain A vs scrambled-complex chain A
     (same convention on each side: Cα mean and all-atom mean)
  C  per-residue pLDDT profile — monomer vs complex chain A (5-model mean, band = range)
  D  per-residue ΔpLDDT (complex − monomer)
  E  Cα RMSD — monomer self, complex-A self, monomer ↔ complex-A, monomer ↔ scrambled-A
  F  catalytic residues' Cα pLDDT — monomer vs complex chain A (R565, R677, D712, D714, D716, R936)

Reads results/af3_monomer_table.csv, af3_monomer_summary.json, af3_5model_table.csv/.json,
af3_scrambled_table.csv and v11_verified_numbers.json.
Writes figures/fig6_monomer_vs_complex.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")

mono = pd.read_csv(os.path.join(RES, "af3_monomer_table.csv"))
msum = json.load(open(os.path.join(RES, "af3_monomer_summary.json")))
real = pd.read_csv(os.path.join(RES, "af3_5model_table.csv"))
real_tab = json.load(open(os.path.join(RES, "af3_5model_table.json")))
scr = pd.read_csv(os.path.join(RES, "af3_scrambled_table.csv"))
v11 = json.load(open(os.path.join(RES, "v11_verified_numbers.json")))

NAVY = "#1B2A41"
TEAL = "#2B6F6E"
GOLD = "#B8862B"
RUST = "#B05A3C"
PURPLE = "#6B4C8A"
GREY = "#7A8797"
MODELS = np.arange(5)


def dot_groups(ax, series, ylim, hlines=(), ylabel="", fmt="{:.2f}", label_frac=0.035, rotation=None,
               ms=26):
    rng = np.random.default_rng(7)
    for i, (lab, vals, col) in enumerate(series):
        vals = np.asarray(vals, float)
        x = i + rng.uniform(-0.12, 0.12, len(vals))
        ax.scatter(x, vals, s=ms, color=col, edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([i - 0.27, i + 0.27], [vals.mean(), vals.mean()], color=col, lw=1.8, zorder=2)
        txt = f"{vals.min():.2f}–{vals.max():.2f}" if fmt == "{:.2f}" else fmt.format(vals.min(), vals.max())
        ax.text(i, ylim[1] - (ylim[1] - ylim[0]) * label_frac, txt, ha="center", va="top", fontsize=6.3, color=col)
    for y, lab in hlines:
        ax.axhline(y, color="#9AA4B1", ls="--", lw=0.8, zorder=1)
        ax.text(len(series) - 0.50, y, lab, ha="right", va="bottom", fontsize=6.0, color=GREY)
    ax.set_xticks(range(len(series)))
    ax.set_xticklabels([s[0] for s in series], fontsize=6.4, rotation=rotation)
    ax.set_xlim(-0.6, len(series) - 0.4)
    ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.grid(axis="y", alpha=0.15)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig = plt.figure(figsize=(15.6, 11.0))
gs = fig.add_gridspec(2, 3, hspace=0.62, wspace=0.30, left=0.050, right=0.985, top=0.895, bottom=0.165)

# A — pTM
ax = fig.add_subplot(gs[0, 0])
dot_groups(ax, [
    ("monomer\npTM (chain pTM A)", mono["ptm"], NAVY),
    ("complex\nchain pTM A", real["chain_ptm_A"], TEAL),
    ("complex\nipTM", real["iptm"], GOLD),
], ylim=(0, 1.0), hlines=[(0.8, "0.8")], ylabel="score")
ax.set_title("A  pTM: monomer 0.92 vs complex chain pTM A 0.90 / ipTM", loc="left",
             fontweight="bold", fontsize=8.6)

# B — full-length mean pLDDT
ax = fig.add_subplot(gs[0, 1])
dot_groups(ax, [
    ("monomer\nCα mean", mono["plddt_ca_mean"], NAVY),
    ("monomer\nall-atom mean", mono["plddt_atom_mean"], TEAL),
    ("complex A\nCα mean", real["plddt_A_ca_mean"], GOLD),
    ("complex A\nall-atom mean", v11["real_complex"]["plddt_A_atom_mean_per_model"], RUST),
    ("scrambled A\nCα mean", scr["plddt_A_ca_mean"], PURPLE),
    ("scrambled A\nall-atom mean", scr["plddt_A_atom_mean"], GREY),
], ylim=(80, 100), hlines=[(90, "90 very high")], ylabel="pLDDT (full-length mean)")
ax.set_title("B  Full-length mean pLDDT: monomer vs complex vs scrambled", loc="left",
             fontweight="bold", fontsize=8.6)

# C — per-residue pLDDT profile
ax = fig.add_subplot(gs[0, 2])
x = np.arange(1, 1002)
mp = np.array([d["plddt_ca"] for d in msum["per_model_details"]])
rp = np.array([real_tab["details"][m]["plddt_A"] for m in range(5)])
ax.fill_between(x, mp.min(0), mp.max(0), color=NAVY, alpha=0.15, lw=0)
ax.plot(x, mp.mean(0), color=NAVY, lw=1.0, label="monomer (seed 269001)")
ax.fill_between(x, rp.min(0), rp.max(0), color=GOLD, alpha=0.15, lw=0)
ax.plot(x, rp.mean(0), color=GOLD, lw=1.0, label="complex chain A (seed 269002)")
ax.axvspan(710, 716, color=RUST, alpha=0.25, lw=0)
ax.axvline(565, color=RUST, ls=":", lw=1.0)
ax.text(716, 30, " NADFDGD 710–716", fontsize=5.6, color=RUST)
ax.text(565, 30, "R565 ", fontsize=5.6, color=RUST, ha="right")
ax.set_ylim(20, 100)
ax.set_xlim(1, 1001)
ax.set_xlabel("mini-RNAP residue (chain A)", fontsize=7.4)
ax.set_ylabel("pLDDT (Cα)", fontsize=8.0)
ax.legend(fontsize=6.0, frameon=False, loc="lower left")
ax.set_title("C  Per-residue pLDDT: monomer vs complex chain A", loc="left",
             fontweight="bold", fontsize=8.6)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# D — ΔpLDDT
ax = fig.add_subplot(gs[1, 0])
delta = np.array(msum["profile"]["delta_complex_minus_monomer"])
ax.plot(x, delta, color=TEAL, lw=0.7)
ax.axhline(0, color="#555555", lw=0.7)
ax.fill_between(x, delta, 0, where=(delta < 0), color=RUST, alpha=0.4, lw=0)
ax.fill_between(x, delta, 0, where=(delta > 0), color=TEAL, alpha=0.4, lw=0)
ax.set_xlim(1, 1001)
ax.set_ylim(-15, 15)
ax.set_xlabel("mini-RNAP residue", fontsize=7.4)
ax.set_ylabel("Δ pLDDT (complex − monomer)", fontsize=7.8)
ax.set_title("D  ΔpLDDT (complex − monomer): mean %.2f, < −5: %d, > +5: %d" %
             (msum["profile"]["delta_mean"], msum["profile"]["n_res_delta_lt_minus5"],
              msum["profile"]["n_res_delta_gt5"]), loc="left", fontweight="bold", fontsize=8.6)
ax.axvspan(710, 716, color=RUST, alpha=0.25, lw=0)
ax.axvline(565, color=RUST, ls=":", lw=1.0)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# E — RMSD sets
ax = fig.add_subplot(gs[1, 1])
rng = np.random.default_rng(5)
sets = [
    ("monomer\nself (5×5)", np.array(msum["self_rmsd"]["matrix"])[np.triu_indices(5, 1)], NAVY),
    ("complex A\nself (5×5)", np.array(real_tab["summary"]["cross_model_rmsd"]["chain_A_1001CA"]["matrix"])[np.triu_indices(5, 1)], GOLD),
    ("monomer ↔\ncomplex A", np.array(msum["cross_job_rmsd"]["matrix_monomer_vs_complex"]).ravel(), TEAL),
    ("monomer ↔\nscrambled A", np.array(msum["cross_job_rmsd"]["matrix_monomer_vs_scrambled"]).ravel(), GREY),
]
for i, (lab, vals, col) in enumerate(sets):
    vals = vals[~np.isnan(vals)]
    xx = i + rng.uniform(-0.12, 0.12, len(vals))
    ax.scatter(xx, vals, s=22, color=col, edgecolors="white", linewidths=0.6, zorder=3)
    ax.plot([i - 0.27, i + 0.27], [vals.mean(), vals.mean()], color=col, lw=1.8, zorder=2)
    ax.text(i, vals.max() + 0.15, f"{vals.min():.2f}–{vals.max():.2f}", ha="center", va="bottom", fontsize=6.3, color=col)
ax.set_xticks(range(4))
ax.set_xticklabels([s[0] for s in sets], fontsize=6.4)
ax.set_ylim(0, 2.7)
ax.set_ylabel("Kabsch Cα RMSD over 1,001 Cα (Å)", fontsize=7.8)
ax.set_title("E  Cα RMSD: monomer fold matches complex (0.93–1.89 Å)", loc="left",
             fontweight="bold", fontsize=8.6)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# F — catalytic residue pLDDT
ax = fig.add_subplot(gs[1, 2])
resp = [565, 677, 936, 712, 714, 716]
labels = ["R565", "R677", "R936", "D712", "D714", "D716"]
mono_vals = {565: mono["plddt_R565_ca"], 677: mono["plddt_R677_ca"], 936: mono["plddt_R936_ca"],
             712: mono["plddt_D712_ca"], 714: mono["plddt_D714_ca"], 716: mono["plddt_D716_ca"]}
rng = np.random.default_rng(9)
for k, r in enumerate(resp):
    mv_ = np.asarray(mono_vals[r], float)
    cv_ = np.array([real_tab["details"][m]["plddt_A"][r - 1] for m in range(5)])
    ax.scatter(k - 0.16 + rng.uniform(-0.05, 0.05, 5), mv_, s=22, color=NAVY, zorder=3, edgecolors="white", linewidths=0.6)
    ax.scatter(k + 0.16 + rng.uniform(-0.05, 0.05, 5), cv_, s=22, color=GOLD, zorder=3, edgecolors="white", linewidths=0.6)
    ax.plot([k - 0.29, k - 0.03], [mv_.mean(), mv_.mean()], color=NAVY, lw=1.5)
    ax.plot([k + 0.03, k + 0.29], [cv_.mean(), cv_.mean()], color=GOLD, lw=1.5)
ax.set_xticks(range(6))
ax.set_xticklabels(labels, fontsize=7)
ax.set_ylim(60, 100)
ax.set_ylabel("Cα pLDDT", fontsize=7.8)
ax.set_title("F  Catalytic residue Cα pLDDT: monomer vs complex", loc="left",
             fontweight="bold", fontsize=8.6)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("Figure 6 · v1.1.0 monomer AF3 job — mini-RNAP alone (chain A, 1,001 aa; seed 269001, 5 models) compared with the σ-bound complex (seed 269002)\n"
             "pTM 0.92 (5/5), has_clash 0.0 (5/5), all-atom pLDDT 90.52–90.93 (Cα 93.74–94.11); fold matches complex chain A (Cα RMSD 0.93–1.89 Å); +σ lowers mini-RNAP pLDDT by ~2",
             fontsize=8.6, fontweight="bold", x=0.01, ha="left", y=0.985)
fig.text(0.01, 0.095,
         "A–B, F: one point per AF3 model (n = 5 per job, one seed — not independent replicates); bar = mean. B uses the SAME convention on both sides: monomer Cα 93.74–94.11 vs complex-A Cα 91.57–91.84 (Δ +1.9 to +2.5); monomer all-atom 90.52–90.93 vs complex-A all-atom 87.61–87.92 (Δ +2.6 to +3.3);",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.074,
         "vs scrambled-complex-A Cα 89.51–89.89 (Δ +3.9 to +4.6) and all-atom 85.56–85.97 (Δ +4.6 to +5.4). F: NADFDGD loop 710–716 all-atom mean pLDDT 90.45–91.40; R565 all-atom mean 78.88–79.20 (Cα 93.17–93.47).",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.053,
         "C–D: per-residue Cα pLDDT of mmCIF B-factors; monomer and complex chain A profiles are 5-model means; bands = min–max. E: Kabsch Cα RMSD over 1,001 Cα (self = 5×5 model pairs; monomer ↔ complex A = 5×5 pairs); complex-A self 0.33–0.48 Å, monomer self 0.35–1.00 Å.",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.015,
         "All values recomputed from raw AF3 output by scripts/08_analyze_af3_v11_monomer.py. AF3-derived statistics only; no coordinates or PAE matrices redistributed. AF3 Server Output Terms of Use apply.",
         fontsize=6.2, color="#555555")

out_png = os.path.join(FIG, "fig6_monomer_vs_complex.png")
out_pdf = os.path.join(FIG, "fig6_monomer_vs_complex.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
