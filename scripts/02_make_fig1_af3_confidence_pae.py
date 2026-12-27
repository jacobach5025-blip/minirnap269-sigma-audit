#!/usr/bin/env python3
"""02_make_fig1_af3_confidence_pae.py — Figure 1: five-model AF3 complex confidence and PAE
for Claude Conjecture #269 (mini-RNAP 1,001 aa + ECF sigma OGG51547.1 199 aa; seed 269002).

Panels:
  A  interface / fold confidence — ipTM, pTM, chain pTM A (mini-RNAP), chain pTM B (sigma)
  B  chain pLDDT (C-alpha mean) — chain A, chain B, chain-B interface residues
  C  cross-chain PAE minimum — B->A (sigma->mini-RNAP) and A->B, per model
  D  cross-chain PAE distribution (A->B), stacked fractions <5 / 5-10 / 10-20 / >=20 A
  E  sigma pLDDT along residues 1-199 (mean +/- 5-model range), contact residues marked
  F  interface size per model — contact residues of chain A and chain B vs 5/5 core

Reads results/af3_5model_table.csv, results/af3_5model_table.json and results/af3_summary.json.
Writes figures/fig1_af3_5model_confidence_and_pae.png (300 dpi) and .pdf.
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
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_5model_table.csv"))
table = json.load(open(os.path.join(RES, "af3_5model_table.json")))
summary = json.load(open(os.path.join(RES, "af3_summary.json")))
details = table["details"]

NAVY = "#1B2A41"
TEAL = "#2B6F6E"
GOLD = "#B8862B"
RUST = "#B05A3C"
PURPLE = "#6B4C8A"
GREY = "#7A8797"
MODELS = np.arange(5)


def dot_groups(ax, series, ylim, hlines=(), fmt="{:.2f}", ylabel=""):
    """series: list of (label, values, color)"""
    rng = np.random.default_rng(11)
    for i, (lab, vals, col) in enumerate(series):
        vals = np.asarray(vals, float)
        x = i + rng.uniform(-0.12, 0.12, len(vals))
        ax.scatter(x, vals, s=34, color=col, edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([i - 0.26, i + 0.26], [vals.mean(), vals.mean()], color=col, lw=1.8, zorder=2)
        ax.text(i, ylim[1] - (ylim[1] - ylim[0]) * 0.035, f"{vals.min():.2f}–{vals.max():.2f}",
                ha="center", va="top", fontsize=6.4, color=col)
    for y, lab in hlines:
        ax.axhline(y, color="#9AA4B1", ls="--", lw=0.8, zorder=1)
        ax.text(len(series) - 0.52, y, lab, ha="right", va="bottom", fontsize=6.0, color=GREY)
    ax.set_xticks(range(len(series)))
    ax.set_xticklabels([s[0] for s in series], fontsize=6.8)
    ax.set_xlim(-0.6, len(series) - 0.4)
    ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.grid(axis="y", alpha=0.15)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig = plt.figure(figsize=(13.2, 8.4))
gs = fig.add_gridspec(2, 3, hspace=0.46, wspace=0.30, left=0.055, right=0.985, top=0.885, bottom=0.13)

# ---------------- A: confidence
ax = fig.add_subplot(gs[0, 0])
dot_groups(ax, [
    ("ipTM\n(interface)", df["iptm"], NAVY),
    ("pTM\n(complex)", df["ptm"], TEAL),
    ("chain pTM\nA mini-RNAP", df["chain_ptm_A"], GOLD),
    ("chain pTM\nB sigma", df["chain_ptm_B"], RUST),
], ylim=(0.35, 1.03), hlines=[(0.8, "0.8"), (0.5, "0.5")], ylabel="score")
ax.set_title("A  Interface and fold confidence", loc="left", fontweight="bold", fontsize=9.4)
ax.text(0.02, 0.02, "5 models, one seed (269002)\nbar = mean", transform=ax.transAxes,
        fontsize=6.2, color="#444444")

# ---------------- B: chain pLDDT
ax = fig.add_subplot(gs[0, 1])
dot_groups(ax, [
    ("A mini-RNAP\n(1,001 aa)", df["plddt_A_ca_mean"], NAVY),
    ("B sigma\n(199 aa)", df["plddt_B_ca_mean"], RUST),
    ("B sigma\ninterface res.", df["plddt_B_interface_mean"], PURPLE),
], ylim=(55, 100), hlines=[(90, "90 very high"), (70, "70 confident")], fmt="{:.1f}",
    ylabel="pLDDT (Cα mean)")
ax.set_title("B  Chain pLDDT (Cα mean)", loc="left", fontweight="bold", fontsize=9.4)
ax.text(0.02, 0.02, "sigma chain is below the 70\nconfidence line (65.2–66.7)", transform=ax.transAxes,
        fontsize=6.2, color="#444444")

# ---------------- C: cross-chain PAE minimum
ax = fig.add_subplot(gs[0, 2])
dot_groups(ax, [
    ("B→A min\n(sigma→mini-RNAP)", df["pae_min_cross_B_to_A"], TEAL),
    ("A→B min\n(mini-RNAP→sigma)", df["pae_min_cross_A_to_B"], GOLD),
], ylim=(0, 7.5), hlines=[(5.0, "5 Å")], fmt="{:.1f}", ylabel="cross-chain PAE min (Å)")
ax.set_title("C  Cross-chain PAE minimum", loc="left", fontweight="bold", fontsize=9.4)
ax.text(0.02, 0.03, "B→A min at B49–A578 in 5/5 models\nA→B min at A562–B50 (3/5) or A110–B40 (2/5)",
        transform=ax.transAxes, fontsize=6.2, color="#444444")

# ---------------- D: cross-chain PAE distribution
ax = fig.add_subplot(gs[1, 0])
bins = [("<5 Å", "pae_cross_AB_frac_lt5", "#1B7837"),
        ("5–10 Å", None, "#7FB069"),
        ("10–20 Å", None, "#D9B44A"),
        ("≥20 Å", None, "#9A8C98")]
f5 = df["pae_cross_AB_frac_lt5"].values
f10 = df["pae_cross_AB_frac_lt10"].values
f20 = df["pae_cross_AB_frac_lt20"].values
parts = [f5, f10 - f5, f20 - f10, 1 - f20]
left = np.zeros(5)
for (lab, _, col), p in zip(bins, parts):
    ax.barh(MODELS, p, left=left, color=col, edgecolor="white", height=0.62, label=lab)
    left = left + p
ax.set_yticks(MODELS)
ax.set_yticklabels([f"m{i}" for i in MODELS], fontsize=7)
ax.set_xlim(0, 1)
ax.set_xlabel("fraction of all A→B residue pairs (199 × 1,001)", fontsize=7.6)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.20), ncol=4, fontsize=6.2, frameon=False)
ax.invert_yaxis()
ax.set_title("D  Cross-chain PAE distribution (A→B)", loc="left", fontweight="bold", fontsize=9.4)
# segment labels are drawn directly on the m0 bar (no legend)
for i in MODELS:
    ax.text(0.985, i, f"median {df['pae_cross_AB_median'].iloc[i]:.1f} Å", ha="right", va="center",
            fontsize=6.0, color="#222222")
# (segment colours are spelled out in the x-label; no in-bar labels)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- E: sigma pLDDT profile
ax = fig.add_subplot(gs[1, 1])
prof = np.array([d["plddt_B"] for d in details])
x = np.arange(1, 200)
ax.fill_between(x, prof.min(axis=0), prof.max(axis=0), color=RUST, alpha=0.22, lw=0)
ax.plot(x, prof.mean(axis=0), color=RUST, lw=1.2)
ax.axhline(70, color="#9AA4B1", ls="--", lw=0.8)
ax.text(198, 71, "70", ha="right", va="bottom", fontsize=6.0, color=GREY)
# contact residues (any model) as ticks; core 5/5 darker
rm = summary["residue_contact_matrix_B"]
for e in rm:
    if e["n_models"] >= 3:
        ax.plot([e["res"]], [24], marker="|", ms=5.5, color="#333333", alpha=0.85)
    elif e["n_models"] >= 1:
        ax.plot([e["res"]], [24], marker="|", ms=4.5, color="#999999", alpha=0.8)
ax.set_ylim(20, 100)
ax.set_xlim(1, 199)
ax.set_yticks([30, 50, 70, 90])
ax.set_xlabel("sigma (OGG51547.1) residue", fontsize=7.6)
ax.set_ylabel("pLDDT (Cα)", fontsize=8.0)
ax.set_title("E  Sigma pLDDT profile and contact residues", loc="left", fontweight="bold", fontsize=9.4)
ax.text(0.98, 0.97, "line = 5-model mean, band = min–max\nbottom ticks: contact in ≥3/5 (dark) or 1–2/5 (grey)",
        transform=ax.transAxes, fontsize=6.2, va="top", ha="right", color="#444444")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- F: interface size
ax = fig.add_subplot(gs[1, 2])
w = 0.36
ax.bar(MODELS - w / 2, df["n_contact_A_4p5"], width=w, color=NAVY, label="chain A contact residues")
ax.bar(MODELS + w / 2, df["n_contact_B_4p5"], width=w, color=RUST, label="chain B contact residues")
ax.axhline(summary["interface"]["core_A_count"], color=NAVY, ls=":", lw=1.2)
ax.axhline(summary["interface"]["core_B_count"], color=RUST, ls=":", lw=1.2)
ax.text(-w / 2, df["n_contact_A_4p5"].iloc[0] + 2, "A", ha="center", va="bottom", fontsize=6.6, color=NAVY, fontweight="bold")
ax.text(+w / 2, df["n_contact_B_4p5"].iloc[0] + 2, "B", ha="center", va="bottom", fontsize=6.6, color=RUST, fontweight="bold")
ax.text(0.985, 0.97, "dotted lines = 5/5 core\nA = 53 · B = 38", transform=ax.transAxes,
        ha="right", va="top", fontsize=6.2, color="#333333")
ax.set_xticks(MODELS)
ax.set_xticklabels([f"m{i}" for i in MODELS], fontsize=7)
ax.set_ylim(0, 100)
ax.set_ylabel("contact residues (≤ 4.5 Å, heavy atom)", fontsize=7.6)
ax.set_title("F  Interface size and 5/5 core", loc="left", fontweight="bold", fontsize=9.4)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("Figure 1 · AF3 five-model complex — mini-RNAP (A, 1,001 aa) + paired ECF sigma OGG51547.1 (B, 199 aa), seed 269002\n"
             "Interface confidence is moderate (ipTM 0.74–0.75) with one high-precision contact patch; the sigma chain is low-confidence (pTM 0.47–0.48, pLDDT 65.2–66.7)",
             fontsize=9.4, fontweight="bold", x=0.01, ha="left", y=0.988)
fig.text(0.01, 0.010,
         "One point per AF3 model (n = 5, one seed — not independent replicates). ipTM/pTM/chain pTM: summary_confidences JSON; pLDDT: Cα B-factor of mmCIF; PAE: 1,200 × 1,200 PAE matrix (derived statistics only; matrix not redistributed).\n"
         "Contact residue: any heavy atom ≤ 4.5 Å from any heavy atom of the other chain. All values recomputed from the raw AF3 output by scripts/01_analyze_af3_5models.py.",
         fontsize=6.4, color="#555555")
out_png = os.path.join(FIG, "fig1_af3_5model_confidence_and_pae.png")
out_pdf = os.path.join(FIG, "fig1_af3_5model_confidence_and_pae.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
