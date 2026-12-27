#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:05 KST · v1.1.0 (local build pending release)
"""07_make_fig4_v11.py — v1.1.0 figures for Claude Conjecture #269:

  fig4_scrambled_sigma_vs_real_5body.png/.pdf  — scrambled-sigma negative control vs the real
        five-model complex (A-D) + five-body holoenzyme pairwise confidence (E-F)
  fig5_fivebody_holoenzyme.png/.pdf            — five-body holoenzyme: chain pTM, pLDDT, chain
        clashes, pair counts, catalytic-loop geometry, RNA pLDDT

Reads results/af3_5model_table.csv (real, v1.0.0), af3_scrambled_table.csv,
af3_5body_table.csv, af3_5body_summary.json and v11_verified_numbers.json.
Writes 300-dpi PNG and PDF (English labels only — no CJK glyph dependency).
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

real = pd.read_csv(os.path.join(RES, "af3_5model_table.csv"))
scr = pd.read_csv(os.path.join(RES, "af3_scrambled_table.csv"))
fb = pd.read_csv(os.path.join(RES, "af3_5body_table.csv"))
fb_sum = json.load(open(os.path.join(RES, "af3_5body_summary.json")))
v11 = json.load(open(os.path.join(RES, "v11_verified_numbers.json")))

NAVY = "#1B2A41"
TEAL = "#2B6F6E"
GOLD = "#B8862B"
RUST = "#B05A3C"
PURPLE = "#6B4C8A"
GREY = "#7A8797"
GREEN = "#2B6654"
RED = "#8E4139"
MODELS = np.arange(5)


def dot_groups(ax, series, ylim, hlines=(), ylabel="", fmt="{:.2f}", rot=None, ms=28,
               label_frac=0.035):
    """series: list of (label, values, color). One point per model, bar = mean."""
    rng = np.random.default_rng(7)
    for i, (lab, vals, col) in enumerate(series):
        vals = np.asarray(vals, float)
        x = i + rng.uniform(-0.12, 0.12, len(vals))
        ax.scatter(x, vals, s=ms, color=col, edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([i - 0.27, i + 0.27], [vals.mean(), vals.mean()], color=col, lw=1.8, zorder=2)
        txt = f"{vals.min():.2f}–{vals.max():.2f}" if fmt == "{:.2f}" else fmt.format(vals.min(), vals.max())
        ax.text(i, ylim[1] - (ylim[1] - ylim[0]) * label_frac, txt,
                ha="center", va="top", fontsize=6.4, color=col)
    for y, lab in hlines:
        ax.axhline(y, color="#9AA4B1", ls="--", lw=0.8, zorder=1)
        ax.text(len(series) - 0.50, y, lab, ha="right", va="bottom", fontsize=6.0, color=GREY)
    ax.set_xticks(range(len(series)))
    ax.set_xticklabels([s[0] for s in series], fontsize=6.5, rotation=rot)
    ax.set_xlim(-0.6, len(series) - 0.4)
    ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.grid(axis="y", alpha=0.15)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def dot_pairs(ax, groups, ylim, hlines=(), ylabel="", ms=26):
    """groups: list of (label, real_values, scrambled_values). Two dot clouds per group."""
    rng = np.random.default_rng(3)
    for i, (lab, rv, sv) in enumerate(groups):
        for off, vals, col in ((-0.16, rv, NAVY), (0.16, sv, RUST)):
            vals = np.asarray(vals, float)
            x = i + off + rng.uniform(-0.07, 0.07, len(vals))
            ax.scatter(x, vals, s=ms, color=col, edgecolors="white", linewidths=0.6, zorder=3)
            ax.plot([i + off - 0.13, i + off + 0.13], [vals.mean(), vals.mean()], color=col, lw=1.6, zorder=2)
    for y, lab in hlines:
        ax.axhline(y, color="#9AA4B1", ls="--", lw=0.8, zorder=1)
        ax.text(len(groups) - 0.52, y, lab, ha="right", va="bottom", fontsize=6.0, color=GREY)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([g[0] for g in groups], fontsize=6.5)
    ax.set_xlim(-0.6, len(groups) - 0.4)
    ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.grid(axis="y", alpha=0.15)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# ===================================================================== FIGURE 4
W4, H4 = 15.6, 10.4
fig = plt.figure(figsize=(W4, H4))
gs = fig.add_gridspec(2, 3, hspace=0.62, wspace=0.30, left=0.050, right=0.985, top=0.895, bottom=0.135)

# A — ipTM and sigma chain pTM, real vs scrambled
ax = fig.add_subplot(gs[0, 0])
dot_groups(ax, [
    ("real σ\nipTM", real["iptm"], NAVY),
    ("scrambled σ\nipTM", scr["iptm"], RUST),
    ("real σ\nchain pTM B", real["chain_ptm_B"], TEAL),
    ("scrambled σ\nchain pTM B", scr["chain_ptm_B"], GOLD),
], ylim=(0, 1.0), hlines=[(0.8, "0.8"), (0.5, "0.5")], ylabel="score")
ax.set_title("A  Interface confidence: real σ vs scrambled σ", loc="left", fontweight="bold", fontsize=8.8)

# B — cross-chain PAE min and interface PAE mean
ax = fig.add_subplot(gs[0, 1])
dot_groups(ax, [
    ("real\nPAE min B→A", real["pae_min_cross_B_to_A"], NAVY),
    ("scrambled\nPAE min B→A", scr["pae_min_cross_B_to_A"], RUST),
    ("real\ninterface PAE mean", real["pae_interface_mean"], TEAL),
    ("scrambled\ninterface PAE mean", scr["pae_interface_mean"], GOLD),
], ylim=(0, 31), hlines=[(5.0, "5 Å")], ylabel="PAE (Å)", fmt="{:.2f}")
ax.set_title("B  Cross-chain PAE: real σ vs scrambled σ", loc="left", fontweight="bold", fontsize=8.8)

# C — sigma pLDDT (CA mean and atom mean), real vs scrambled
ax = fig.add_subplot(gs[0, 2])
dot_groups(ax, [
    ("real σ\npLDDT Cα mean", real["plddt_B_ca_mean"], NAVY),
    ("real σ\npLDDT atom mean", v11["real_complex"]["plddt_B_atom_mean_per_model"], TEAL),
    ("scrambled σ\npLDDT Cα mean", scr["plddt_B_ca_mean"], RUST),
    ("scrambled σ\npLDDT atom mean", scr["plddt_B_atom_mean"], GOLD),
], ylim=(0, 100), hlines=[(70, "70 confident")], ylabel="pLDDT", fmt="{:.2f}")
ax.set_title("C  Sigma fold confidence: real σ vs scrambled σ", loc="left", fontweight="bold", fontsize=8.8)

# D — contact counts (the "distance/contact illusion"); dots = 5 models, blue = real, red = scrambled
ax = fig.add_subplot(gs[1, 0])
dot_pairs(ax, [
    ("contact\nresidues A", real["n_contact_A_4p5"], scr["n_contact_A_4p5"]),
    ("contact\nresidues B", real["n_contact_B_4p5"], scr["n_contact_B_4p5"]),
    ("residue\npairs", real["n_residue_pairs_4p5"], scr["n_residue_pairs_4p5"]),
    ("salt\nbridges", real["n_salt_bridges_4p0"], scr["n_salt_bridges_4p0"]),
    ("side-chain\npolar", real["n_polar_sidechain_3p5"], scr["n_polar_sidechain_3p5"]),
], ylim=(0, 215), hlines=[], ylabel="count (≤ 4.5 Å heavy atom)")
ax.set_title("D  Contact counts do not separate real (blue) from scrambled (red) σ", loc="left",
             fontweight="bold", fontsize=8.8)

# E — five-body chain_pair_ipTM heatmap (mean over 5 models)
ax = fig.add_subplot(gs[1, 1])
mats = np.array([d["pair_iptm"] for d in fb_sum["per_model_details"]])   # 5 x 5 x 5
M = mats.mean(axis=0)
labels = ["A\nmini-RNAP", "B\nσ", "C\nDNA", "D\nDNA", "E\nRNA"]
cmap = LinearSegmentedColormap.from_list("c", ["#F2F2F2", "#9CC5B4", "#2B6F6E", "#1B2A41"])
im = ax.imshow(M, cmap=cmap, vmin=0, vmax=1.0)
for i in range(5):
    for j in range(5):
        v = M[i, j]
        ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7.0,
                color="white" if v > 0.55 else "#222222")
ax.set_xticks(range(5)); ax.set_xticklabels(labels, fontsize=6.5)
ax.set_yticks(range(5)); ax.set_yticklabels(labels, fontsize=6.5)
ax.set_title("E  Five-body chain_pair_ipTM (mean of 5 models)", loc="left", fontweight="bold", fontsize=8.8)
plt.colorbar(im, ax=ax, fraction=0.046, pad=0.03).ax.tick_params(labelsize=6)

# F — five-body raw PAE minimum (mean over models) heatmap
ax = fig.add_subplot(gs[1, 2])
names = "ABCDE"
P_sum = np.zeros((5, 5))
for m in range(5):
    pm = fb_sum["per_model_details"][m]["pair_metrics"]
    Q = np.full((5, 5), np.nan)
    for key, v in pm.items():
        x_, y_ = key.split("-")
        Q[names.index(x_), names.index(y_)] = v["pae_min_xy"]
        Q[names.index(y_), names.index(x_)] = v["pae_min_yx"]
    P_sum = np.nansum([P_sum, Q], axis=0)
P = P_sum / 5.0
np.fill_diagonal(P, np.nan)
im2 = ax.imshow(P, cmap=LinearSegmentedColormap.from_list("p", ["#2B6F6E", "#D9B44A", "#B05A3C"]),
                vmin=2, vmax=21)
for i in range(5):
    for j in range(5):
        if not np.isnan(P[i, j]):
            ax.text(j, i, f"{P[i, j]:.1f}", ha="center", va="center", fontsize=7.0, color="white")
        elif i == j:
            ax.text(j, i, "—", ha="center", va="center", fontsize=7.0, color="#999999")
ax.set_xticks(range(5)); ax.set_xticklabels(["A", "B", "C", "D", "E"], fontsize=7)
ax.set_yticks(range(5)); ax.set_yticklabels(["A", "B", "C", "D", "E"], fontsize=7)
ax.set_xlabel("column chain (PAE row → column)", fontsize=7)
ax.set_ylabel("row chain", fontsize=7)
ax.set_title("F  Five-body raw PAE minimum (Å, mean of 5)", loc="left", fontweight="bold", fontsize=8.8)
plt.colorbar(im2, ax=ax, fraction=0.046, pad=0.03).ax.tick_params(labelsize=6)

fig.suptitle("Figure 4 · v1.1.0 AF3 controls for Conjecture #269 — scrambled-σ negative control (seed 269009) vs real σ (269002), and a five-body holoenzyme attempt (seed 269003)\n"
             "Scrambled σ abolishes the interface (ipTM 0.21–0.23; PAE min 17.5–18.5 Å) yet makes MORE contacts and salt bridges than the real σ; the five-body model puts RNA (E) on the active loop but not DNA or σ–DNA",
             fontsize=8.8, fontweight="bold", x=0.01, ha="left", y=0.985)
fig.text(0.01, 0.098,
         "A–C: one point per AF3 model (n = 5 per job, one seed — not independent replicates); bar = mean. Real = v1.0.0 complex (seed 269002); scrambled = sequence-scrambled σ, M1 fixed, amino-acid composition 100 % identical to OGG51547.1, identity 7.0 % (seed 269009).",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.078,
         "C: contact probability max 0.91 (50 pairs ≥ 0.5) for the real σ vs 0.18 (0 pairs) for the scrambled σ.  D: blue = real σ, red = scrambled σ.  E–F: five-body chains A mini-RNAP, B σ, C/D 50-bp DNA duplex, E RNA CAUA.",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.058,
         "F: raw PAE minimum (full-data PAE matrix, rows → columns), mean of 5 models. A→E 2.40–3.80 Å, E→A 2.80–4.80 Å (summary 2.81–4.76); B→C 18.3–21.0 Å; B→D 18.4–20.8 Å; A→B 3.6–8.7 Å (was 2.2–2.3 Å without DNA/RNA).",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.015,
         "All values recomputed from raw AF3 output by scripts/06_analyze_af3_v11_scrambled_5body.py (definitions identical to scripts/01_analyze_af3_5models.py). AF3-derived statistics only; no coordinates or PAE matrices redistributed. AF3 Server Output Terms of Use apply.",
         fontsize=6.2, color="#555555")

out_png = os.path.join(FIG, "fig4_scrambled_sigma_vs_real_5body.png")
out_pdf = os.path.join(FIG, "fig4_scrambled_sigma_vs_real_5body.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)


# ===================================================================== FIGURE 5
W5, H5 = 15.6, 10.4
fig = plt.figure(figsize=(W5, H5))
gs = fig.add_gridspec(2, 3, hspace=0.62, wspace=0.30, left=0.050, right=0.985, top=0.895, bottom=0.135)

# A — chain pTM by chain
ax = fig.add_subplot(gs[0, 0])
dot_groups(ax, [
    ("A\nmini-RNAP", fb["chain_ptm_A"], NAVY),
    ("B\nσ", fb["chain_ptm_B"], TEAL),
    ("C\nDNA 1", fb["chain_ptm_C"], GOLD),
    ("D\nDNA 2", fb["chain_ptm_D"], GOLD),
    ("E\nRNA", fb["chain_ptm_E"], RUST),
], ylim=(0, 1.0), hlines=[(0.5, "0.5")], ylabel="chain pTM")
ax.set_title("A  Five-body chain pTM", loc="left", fontweight="bold", fontsize=8.8)

# B — chain pLDDT (atom mean for C/D/E; Cα for A/B)
ax = fig.add_subplot(gs[0, 1])
dot_groups(ax, [
    ("A\nmini-RNAP", fb["plddt_A_ca_mean"], NAVY),
    ("B\nσ", fb["plddt_B_ca_mean"], TEAL),
    ("C\nDNA 1", fb["plddt_C_atom_mean"], GOLD),
    ("D\nDNA 2", fb["plddt_D_atom_mean"], GOLD),
    ("E\nRNA", fb["plddt_E_atom_mean"], RUST),
], ylim=(0, 100), hlines=[(70, "70 confident"), (50, "50 low")], ylabel="pLDDT")
ax.set_title("B  Chain pLDDT: DNA chains ~29–33 (disordered)", loc="left", fontweight="bold", fontsize=8.8)

# C — minimum heavy-atom distance per chain pair
ax = fig.add_subplot(gs[0, 2])
dot_groups(ax, [
    ("A–B\nσ", fb["min_heavy_AB"], NAVY),
    ("A–E\nRNA", fb["min_heavy_AE"], TEAL),
    ("B–C\nσ–DNA", fb["min_heavy_BC"], GOLD),
    ("B–D\nσ–DNA", fb["min_heavy_BD"], GOLD),
    ("C–D\nduplex", fb["min_heavy_CD"], GREY),
], ylim=(0, 3.2), hlines=[(2.0, "2.0 Å clash"), (2.6, "2.6 Å")], ylabel="min heavy-atom distance (Å)", fmt="{:.2f}")
ax.set_title("C  Inter-chain overlaps: nucleic-acid contacts are < 2 Å", loc="left",
             fontweight="bold", fontsize=8.8)

# D — heavy-atom pairs < 2.0 Å per model
ax = fig.add_subplot(gs[1, 0])
keys = [("A–B", "clash_lt2_AB", NAVY), ("A–E", "clash_lt2_AE", TEAL), ("B–C", "clash_lt2_BC", GOLD),
        ("B–D", "clash_lt2_BD", RUST), ("A–C", "clash_lt2_AC", PURPLE), ("A–D", "clash_lt2_AD", GREEN),
        ("C–E", "clash_lt2_CE", GREY), ("D–E", "clash_lt2_DE", "#9A8C98")]
bottom = np.zeros(5)
for lab, col, c in keys:
    vals = fb[col].values.astype(float)
    ax.bar(MODELS, vals, bottom=bottom, color=c, label=lab, width=0.62)
    bottom += vals
ax.set_xticks(MODELS); ax.set_xticklabels([f"m{i}" for i in MODELS], fontsize=7)
ax.set_ylabel("heavy-atom pairs < 2.0 Å", fontsize=7.8)
ax.set_ylim(0, max(bottom) * 1.45)
ax.legend(fontsize=5.8, frameon=False, ncol=4, loc="upper right")
ax.set_title("D  Clashing atom pairs (< 2.0 Å) — has_clash flag is 0.0 in all 5", loc="left",
             fontweight="bold", fontsize=8.8)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# E — catalytic loop → RNA distances
ax = fig.add_subplot(gs[1, 1])
dot_groups(ax, [
    ("loop 710–716\n→ RNA E", fb["loop_to_E"], RUST),
    ("D716\n→ RNA", fb["cat_D716_to_RNA"], GOLD),
    ("D714\n→ RNA", fb["cat_D714_to_RNA"], TEAL),
    ("D712\n→ RNA", fb["cat_D712_to_RNA"], NAVY),
    ("R677\n→ RNA", fb["cat_R677_to_RNA"], PURPLE),
    ("R936\n→ RNA", fb["cat_R936_to_RNA"], GREY),
], ylim=(0, 16), hlines=[(2.0, "2.0 Å"), (3.5, "3.5 Å")], ylabel="min heavy-atom distance (Å)", fmt="{:.2f}")
ax.set_title("E  RNA (CAUA) sits on the NADFDGD loop: 1.4–1.9 Å", loc="left",
             fontweight="bold", fontsize=8.8)

# F — RNA per-nucleotide pLDDT
ax = fig.add_subplot(gs[1, 2])
xs = np.arange(1, 5)
cols5 = ["#1B2A41", "#2B6F6E", "#B8862B", "#B05A3C", "#6B4C8A"]
mat = fb[["plddt_E_res1", "plddt_E_res2", "plddt_E_res3", "plddt_E_res4"]].values
for m in range(5):
    ax.plot(xs, mat[m], marker="o", ms=4, lw=1.2, color=cols5[m], label=f"m{m}")
ax.axhline(70, color="#9AA4B1", ls="--", lw=0.8)
ax.text(4.0, 71, "70", ha="right", fontsize=6.0, color=GREY)
ax.set_xticks(xs); ax.set_xticklabels(["C1", "A2", "U3", "A4"], fontsize=7)
ax.set_ylim(40, 80)
ax.set_ylabel("RNA pLDDT (atom mean per nt)", fontsize=7.8)
ax.set_xlabel("RNA (chain E) nucleotide", fontsize=7.4)
ax.legend(fontsize=6.0, frameon=False, ncol=5, loc="upper center")
ax.set_title("F  RNA per-nucleotide pLDDT (54–71; m0–m1 highest)", loc="left", fontweight="bold", fontsize=8.8)
ax.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("Figure 5 · v1.1.0 five-body holoenzyme attempt — mini-RNAP (A) + ECF σ OGG51547.1 (B) + 50-bp promoter duplex (C/D) + CAUA RNA (E), seed 269003, 5 models\n"
             "RNA is placed at the catalytic loop (pair_iptm A–E 0.84–0.89) but with sub-2 Å overlaps; DNA is disordered (pLDDT ~29–33), never docks on σ (pair_iptm 0.07–0.10; PAE 18.3–21.0 Å) and clashes when near",
             fontsize=8.8, fontweight="bold", x=0.01, ha="left", y=0.985)
fig.text(0.01, 0.098,
         "A–B: one point per AF3 model (n = 5, seed 269003 — not independent replicates); bar = mean. B: A, B = Cα mean; C, D, E = all-atom mean. Whole-job ipTM 0.47–0.68, pTM 0.77–0.81; chain pTM A 0.89–0.92, B 0.41–0.45, C/D 0.16–0.19, E 0.02–0.03.",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.078,
         "C–D: heavy-atom distances across chains; has_clash = 0.0 in every summary_confidences JSON despite these overlaps. E: loop → DNA C 7.4–47.5 Å, → DNA D 8.8–49.1 Å; R936 → RNA 11.5–14.5 Å. Pair_iptm B–C / B–D 0.07–0.10; C–D 0.24–0.26.",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.058,
         "DNA duplex sequence: C = promoter strand 5'-AGAAAAAAATGAACCTTTGTCTCTCCGCCGGTGTCCTGGGGCATAGAGGG-3' (motif GAAC-N16-GTGTC at C11–35), D = complement; RNA = CAUA.",
         fontsize=6.3, color="#555555")
fig.text(0.01, 0.015,
         "All values recomputed from raw AF3 output by scripts/06_analyze_af3_v11_scrambled_5body.py. AF3-derived statistics only; no coordinates or PAE matrices redistributed. AF3 Server Output Terms of Use apply.",
         fontsize=6.2, color="#555555")

out_png = os.path.join(FIG, "fig5_fivebody_holoenzyme.png")
out_pdf = os.path.join(FIG, "fig5_fivebody_holoenzyme.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
