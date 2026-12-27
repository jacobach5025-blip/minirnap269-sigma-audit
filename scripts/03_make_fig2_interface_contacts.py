#!/usr/bin/env python3
"""03_make_fig2_interface_contacts.py — Figure 2: contact residues and residue map of the
AF3 mini-RNAP (chain A) : ECF sigma OGG51547.1 (chain B) interface (Claude Conjecture #269).

Panels:
  A  chain A (mini-RNAP) contact residues along the 1,001-aa sequence, per model (dots),
     5/5 core underlined; the NADFDGD catalytic loop is marked
  B  chain B (sigma) contact residues along the 199-aa sequence, per model; 5/5 core
  C  residue-pair contact map (resA × resB), colour = number of models in contact
  D  catalytic-site proximity: nearest sigma heavy-atom distance from D712 / D714 / D716
     carboxylates, R677 and R565 (sigma-facing R278-equivalent), per model
  E  NADFDGD loop accessibility: SASA of residues 710-716 in complex vs the unbound AFDB
     model (637.9 A^2), and side-chain SASA of D712 / D714 / D716
  F  cross-model C-alpha RMSD (Kabsch; 10 model pairs): complex, chain A, chain B,
     core interface A, core interface B, catalytic loop

Reads results/af3_5model_table.csv / .json and results/af3_summary.json.
Writes figures/fig2_interface_contacts_and_residue_map.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import BoundaryNorm, ListedColormap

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
GREEN = "#2B6654"
GREY = "#7A8797"
MODELS = np.arange(5)

fig = plt.figure(figsize=(13.2, 8.6))
gs = fig.add_gridspec(2, 3, hspace=0.46, wspace=0.30, left=0.06, right=0.955, top=0.885,
                      bottom=0.135)

# ---------------- A: chain A contact map
ax = fig.add_subplot(gs[0, 0])
for i in MODELS:
    cs = details[i]["contacts_A"]
    ax.scatter(cs, np.full(len(cs), i), s=5.5, color=NAVY, alpha=0.55, linewidths=0)
coreA = summary["interface"]["core_A_5of5"]
for r in coreA:
    ax.plot([r, r], [-1.0, -0.55], color=GOLD, lw=1.6, solid_capstyle="butt")
ax.axvspan(710, 716, color=RUST, alpha=0.25, lw=0)
ax.text(713, 4.75, "NADFDGD", ha="center", va="bottom", fontsize=6.0, color=RUST, rotation=90)
for k, (lo, hi, lab) in enumerate([(105, 140, "109–135"), (180, 250, "186–238"), (555, 595, "561–589"),
                                   (670, 755, "677–750"), (885, 960, "893–952")]):
    yy = 5.4 if k % 2 == 0 else 6.35
    ax.plot([lo, hi], [yy, yy], color=GREY, lw=0.8)
    ax.text((lo + hi) / 2, yy + 0.12, lab, ha="center", va="bottom", fontsize=5.6, color=GREY)
ax.set_ylim(6.9, -1.5)
ax.set_yticks(MODELS)
ax.set_yticklabels([f"m{i}" for i in MODELS], fontsize=7)
ax.set_xlim(1, 1001)
ax.set_xlabel("mini-RNAP (chain A) residue", fontsize=7.6)
ax.set_title("A  Chain A contact residues (≤ 4.5 Å)", loc="left", fontweight="bold", fontsize=9.3)
ax.text(0.015, 0.97, f"5/5 core: {len(coreA)} residues (gold ticks under m0)", transform=ax.transAxes,
        fontsize=6.1, va="top", color="#333333")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- B: chain B contact map
ax = fig.add_subplot(gs[0, 1])
for i in MODELS:
    cs = details[i]["contacts_B"]
    ax.scatter(cs, np.full(len(cs), i), s=9, color=RUST, alpha=0.6, linewidths=0)
coreB = summary["interface"]["core_B_5of5"]
for r in coreB:
    ax.plot([r, r], [-1.0, -0.55], color=GOLD, lw=1.6, solid_capstyle="butt")
ax.set_ylim(5.6, -1.5)
ax.set_yticks(MODELS)
ax.set_yticklabels([f"m{i}" for i in MODELS], fontsize=7)
ax.set_xlim(1, 199)
ax.set_xlabel("sigma OGG51547.1 (chain B) residue", fontsize=7.6)
ax.set_title("B  Chain B (sigma) contact residues", loc="left", fontweight="bold", fontsize=9.3)
ax.text(0.02, 0.03, f"5/5 core: {len(coreB)} residues (gold ticks under m0)\ncontacts span 15–199; C-terminal ~70 aa mostly free",
        transform=ax.transAxes, fontsize=6.1, va="bottom", color="#333333")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C: residue-pair contact map
ax = fig.add_subplot(gs[0, 2])
cmap = ListedColormap(["#C9D6DF", "#84A9C0", "#4C78A8", "#E08214", "#B03A2E"])
norm = BoundaryNorm([0.5, 1.5, 2.5, 3.5, 4.5, 5.5], cmap.N)
pm = summary["contact_pair_matrix"]
xs = [p["resA"] for p in pm]
ys = [p["resB"] for p in pm]
ns = [p["n_models"] for p in pm]
sc = ax.scatter(xs, ys, c=ns, cmap=cmap, norm=norm, s=9, alpha=0.85, linewidths=0)
ax.axvspan(710, 716, color=RUST, alpha=0.18, lw=0)
ax.text(714, 196, "NADFDGD", ha="center", va="bottom", fontsize=5.8, color=RUST, rotation=90)
cbar = fig.colorbar(sc, ax=ax, ticks=[1, 2, 3, 4, 5], pad=0.02, fraction=0.045)
cbar.ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=6)
cbar.set_label("models in contact", fontsize=6.4)
cbar.ax.tick_params(labelsize=6, length=2)
ax.set_xlim(1, 1001)
ax.set_ylim(1, 199)
ax.set_xlabel("mini-RNAP (A) residue", fontsize=7.6)
ax.set_ylabel("sigma (B) residue", fontsize=7.6)
ax.set_title("C  Residue-pair contact map", loc="left", fontweight="bold", fontsize=9.3)
ax.text(0.015, 0.97, f"{len(pm)} residue pairs in ≥1 model · {summary['interface']['core_interface_pairs_5of5']} pairs in 5/5",
        transform=ax.transAxes, fontsize=6.1, va="top", color="#333333")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- D: catalytic-site proximity
ax = fig.add_subplot(gs[1, 0])
series = [
    ("D712 carboxylate", df["cat_D712_min_to_sigma"], TEAL),
    ("D714 carboxylate", df["cat_D714_min_to_sigma"], GOLD),
    ("D716 carboxylate", df["cat_D716_min_to_sigma"], RUST),
    ("R677 guanidinium", df["cat_R677_min_to_sigma"], NAVY),
    ("R565 (R278 equiv.)", df["r278equiv_R565_to_sigma"], PURPLE),
]
rng = np.random.default_rng(5)
for i, (lab, vals, col) in enumerate(series):
    v = np.asarray(vals, float)
    x = i + rng.uniform(-0.10, 0.10, len(v))
    ax.scatter(x, v, s=32, color=col, edgecolors="white", linewidths=0.6, zorder=3)
    ax.plot([i - 0.25, i + 0.25], [v.mean(), v.mean()], color=col, lw=1.6)
    ax.text(i, max(v) + 0.25, f"{v.min():.1f}–{v.max():.1f}", ha="center", va="bottom",
            fontsize=6.0, color=col)
ax.axhline(4.5, color="#9AA4B1", ls="--", lw=0.8)
ax.text(4.45, 4.55, "4.5 Å contact cutoff", ha="right", va="bottom", fontsize=6.0, color=GREY)
ax.set_xticks(range(len(series)))
ax.set_xticklabels([s[0] for s in series], fontsize=6.3, rotation=18, ha="right")
ax.set_ylim(0, 7.0)
ax.set_ylabel("nearest sigma heavy-atom distance (Å)", fontsize=7.6)
ax.set_title("D  Catalytic site vs sigma", loc="left", fontweight="bold", fontsize=9.3)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- E: SASA
ax = fig.add_subplot(gs[1, 1])
sasa = df["cat_sasa_total_710_716"].values
ref = summary["sasa_reference_unbound_AFDB"]["cat_sasa_total_710_716"]
ax.bar(MODELS - 0.20, sasa, width=0.40, color=TEAL, label="710–716 in complex")
ax.scatter(MODELS + 0.20, df["cat_sasa_D712_sidechain"], s=22, color=GOLD, zorder=3, label="D712 side chain")
ax.scatter(MODELS + 0.20, df["cat_sasa_D714_sidechain"], s=22, color=RUST, zorder=3, label="D714 side chain")
ax.scatter(MODELS + 0.20, df["cat_sasa_D716_sidechain"], s=22, color=NAVY, zorder=3, label="D716 side chain")
ax.axhline(ref, color=GREY, ls="--", lw=1.0)
ax.text(4.45, ref + 8, f"unbound AFDB model 710–716: {ref:.1f} Å²", ha="right", fontsize=6.0, color=GREY)
ax.set_xticks(MODELS)
ax.set_xticklabels([f"m{i}" for i in MODELS], fontsize=7)
ax.set_ylim(0, 900)
ax.set_ylabel("SASA (Å²)", fontsize=7.6)
ax.set_title("E  NADFDGD loop accessibility (SASA)", loc="left", fontweight="bold", fontsize=9.3)
ax.legend(fontsize=5.8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.19), ncol=2)
ax.text(0.02, 0.97, "sigma contacts the loop rim (2.8–5.6 Å) but occludes ≤ 3.2 % of its SASA\n→ catalytic aspartates stay solvent-exposed",
        transform=ax.transAxes, fontsize=6.0, va="top", color="#333333")
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- F: cross-model RMSD
ax = fig.add_subplot(gs[1, 2])
rm = summary["cross_model_rmsd"]
order = [("complex_1200CA", "complex (1,200 CA)"), ("chain_A_1001CA", "chain A (1,001 CA)"),
         ("chain_B_199CA", "chain B (199 CA)"), ("core_interface_A", "core interface A (53)"),
         ("core_interface_B", "core interface B (38)"), ("cat_loop_710_716", "catalytic loop (7)")]
rng = np.random.default_rng(3)
for i, (key, lab) in enumerate(order):
    M = np.array(rm[key]["matrix"])
    iu = np.triu_indices(5, 1)
    vals = M[iu]
    ax.plot([i, i], [vals.min(), vals.max()], color=GREY, lw=1.6, zorder=1)
    ax.scatter(i + rng.uniform(-0.14, 0.14, len(vals)), vals, s=16, color=NAVY, alpha=0.7,
               linewidths=0, zorder=3)
    ax.text(i, vals.max() + 0.25, f"mean {vals.mean():.2f}", ha="center", va="bottom",
            fontsize=6.0, color="#333333")
ax.set_yscale("symlog", linthresh=1.0)
ax.set_yticks([0, 0.5, 1, 2, 5, 10, 15])
ax.set_yticklabels(["0", "0.5", "1", "2", "5", "10", "15"], fontsize=6.5)
ax.set_ylim(0, 25)
ax.set_xticks(range(len(order)))
ax.set_xticklabels([o[1] for o in order], fontsize=6.4, rotation=18, ha="right")
ax.set_ylabel("pairwise Cα RMSD (Å, Kabsch)", fontsize=7.6)
ax.set_title("F  Cross-model reproducibility (10 pairs)", loc="left", fontweight="bold", fontsize=9.3)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("Figure 2 · Interface contacts and residue map — AF3 mini-RNAP (A) : ECF sigma OGG51547.1 (B), 5 models, seed 269002\n"
             "The 5/5 core interface (53 A + 38 B residues, 80 residue pairs) sits at the rim of the NADFDGD catalytic loop; the sigma chain re-orients across models",
             fontsize=9.4, fontweight="bold", x=0.01, ha="left", y=0.988)
fig.text(0.01, 0.010,
         "Contact residue: any heavy atom ≤ 4.5 Å from any heavy atom of the other chain; residue-pair contact = minimum heavy-atom distance ≤ 4.5 Å. Distances from mmCIF coordinates; SASA by Shrake–Rupley (128 points; C 1.70, N 1.55, O 1.52, S 1.80 Å).\n"
         "Unbound reference = AlphaFold DB AF-A0A1F6CQV8-F1 v6 chain A alone (same 7,761 heavy atoms). Kabsch RMSD computed after optimal superposition on the stated Cα set. scripts/01_analyze_af3_5models.py → results/.",
         fontsize=6.4, color="#555555")
out_png = os.path.join(FIG, "fig2_interface_contacts_and_residue_map.png")
out_pdf = os.path.join(FIG, "fig2_interface_contacts_and_residue_map.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
