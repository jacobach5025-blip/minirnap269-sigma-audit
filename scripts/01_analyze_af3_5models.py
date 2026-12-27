#!/usr/bin/env python3
"""01_analyze_af3_5models.py — independent recomputation of the five-model AlphaFold Server
(AF3) complex for Claude Conjecture #269: beta/beta'-fused mini-RNAP (1,001 aa) + its
genome-neighbour ECF sigma factor OGG51547.1 (199 aa).

Job:  name "miniRNAP269_sigma", modelSeeds ["269002"], chain A = mini-RNAP (A0A1F6CQV8 /
      OGG51546.1), chain B = ECF sigma (OGG51547.1), 1,001 + 199 = 1,200 aa; five models
      (model_0 .. model_4), one seed.

All metrics are recomputed from the raw AF3 output (summary_confidences_*.json,
full_data_*.json, model_*.cif, template_hits_*_query_to_hit.json, *_job_request.json).
Raw AF3 outputs are NOT redistributed (AlphaFold Server Output Terms of Use); the script
defaults to --af3-root ../../../research/minirnap-269/af3_miniRNAP_sigma.

Definitions
-----------
* ipTM / pTM / ranking_score / has_clash / fraction_disordered / chain_ptm / chain_iptm /
  chain_pair_iptm / chain_pair_pae_min: read verbatim from summary_confidences_*.json.
* Cross-chain PAE minimum (A): minimum of the full 1,200 x 1,200 PAE matrix in each
  direction (token rows = chain A, columns = chain B, and vice versa).  The summary value
  chain_pair_pae_min[0][1] is the A->B minimum, [1][0] the B->A minimum.
* Interface PAE: mean / median / min / max of the PAE sub-matrix over residue pairs that
  are in heavy-atom contact (<= 4.5 A) in that model.
* pLDDT: C-alpha B_iso_or_equiv of the mmCIF (AF3 writes pLDDT there).  Chain means,
  min/max, fraction >= 90 / >= 70, and interface-residue means.
* Contact residues (primary definition, same as the #306 package): a residue with at least
  one heavy atom <= 4.5 A from any heavy atom of the other chain.  min_heavy_atom_A is the
  smallest inter-chain heavy-atom distance; min_backbone_A uses N/CA/C/O only.
* Residue-pair contacts: pairs (resA, resB) whose minimum heavy-atom distance <= 4.5 A.
* Side-chain polar contacts: pairs of side-chain N/O atoms (one per chain) <= 3.5 A.
* Salt bridges: pairs of oppositely charged side-chain groups (Asp/Glu carboxylate O vs
  Arg/Lys/His N; His counted) with any atom pair <= 4.0 A.
* Backbone H-bonds: inter-chain N/O pairs (backbone only) <= 3.5 A.
* Active site: the conserved Beta'-equivalent catalytic loop 710-716 `NADFDGD`
  (N710-D712-D714-D716).  For every model:
    - sequence of 710-716 from the mmCIF (must equal NADFDGD);
    - Shrake-Rupley SASA (N_pts = 128, radii C 1.70 / N 1.55 / O 1.52 / S 1.80 A) of
      residues 710-716 (total and the three Asp side-chain carboxylates CG/OD1/OD2);
      the same calculation on the unbound AlphaFold DB model AF-A0A1F6CQV8-F1 v6 (chain A
      alone) is reported for comparison (accessibility / occlusion by sigma);
    - nearest sigma heavy-atom distance from the side-chain atoms (CG/OD1/OD2) of D712,
      D714, D716 and from the catalytic Arg677 (NH1/NH2/NE) and Arg936 (NH1/NH2/NE);
    - number of sigma heavy atoms within 4.5 A of any 710-716 atom, and the nearest sigma
      residue for each catalytic Asp.
* AF3 template hits: template_hits_chains_{a,b}_query_to_hit.json (PDB id parsed from the
  template mmCIF `data_<pdb>` line, description from `_entity.pdbx_description`).
* Cross-model reproducibility: Kabsch C-alpha RMSD over all 5x5 model pairs for the whole
  complex (1,200 CA), chain A, chain B, the 5/5 core interface residues of each chain, and
  the catalytic loop 710-716.

Outputs (results/):
  af3_5model_table.csv          one row per model, all scalar metrics
  af3_5model_table.json         full nested table + contacts + residue matrices + RMSDs
  af3_summary.json              ranges, core interface, RMSD summary, template summary
  template_hits.json            AF3 template hit list for chain A and chain B
  verified_numbers.json         headline numbers + SHA-256 of the tables
"""
from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
DEFAULT_AF3_ROOT = os.path.join(WS, "research", "minirnap-269", "af3_miniRNAP_sigma")
DEFAULT_AFDB_PDB = os.path.join(WS, "research", "minirnap-269", "data", "structures",
                                "AF-A0A1F6CQV8-F1-model_v6.pdb")

JOB_NAME = "miniRNAP269_sigma"
PREFIX = "fold_minirnap269_sigma"
SEED = "269002"
N_A, N_B = 1001, 199
CONTACT_CUTOFF = 4.5
POLAR_CUTOFF = 3.5
SALT_CUTOFF = 4.0
CAT_LOOP = (710, 716)          # NADFDGD
CAT_ASP = (712, 714, 716)
CAT_ARG = (677, 936)
SIGMA_FACING = {"R275_equiv_A562": 562, "R278_equiv_R565": 565, "E295_equiv_A582": 582}

RADII = {"C": 1.70, "N": 1.55, "O": 1.52, "S": 1.80, "P": 1.80}
N_SPHERE = 128
CHARGED_POS = {"ARG": ("NH1", "NH2", "NE"), "LYS": ("NZ",), "HIS": ("ND1", "NE2")}
CHARGED_NEG = {"ASP": ("OD1", "OD2"), "GLU": ("OE1", "OE2")}


# --------------------------------------------------------------------------- parsing
def parse_cif(path):
    cols, rows = [], []
    with open(path) as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                cols.append(line.split(".", 1)[1].strip())
            elif line.startswith("ATOM"):
                rows.append(line.split())
    idx = {c: k for k, c in enumerate(cols)}
    atoms = []
    for p in rows:
        atoms.append(dict(
            atom=p[idx["label_atom_id"]], comp=p[idx["label_comp_id"]],
            chain=p[idx["label_asym_id"]], resseq=int(p[idx["label_seq_id"]]),
            xyz=np.array([float(p[idx["Cartn_x"]]), float(p[idx["Cartn_y"]]),
                          float(p[idx["Cartn_z"]])]),
            b=float(p[idx["B_iso_or_equiv"]]), elem=p[idx["type_symbol"]]))
    return atoms


def parse_pdb(path):
    atoms = []
    with open(path) as fh:
        for line in fh:
            if line.startswith("ATOM"):
                elem = line[76:78].strip() or line[12:16].strip()[0]
                atoms.append(dict(
                    atom=line[12:16].strip(), comp=line[17:20].strip(),
                    chain=line[21], resseq=int(line[22:26]),
                    xyz=np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])]),
                    b=float(line[60:66]), elem=elem))
    return atoms


def sphere_points(n=N_SPHERE):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    theta = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(theta) * np.sin(phi), np.sin(theta) * np.sin(phi), np.cos(phi)], 1)


SPHERE = sphere_points()


def sasa_shrake_rupley(xyz, rad):
    """Shrake-Rupley SASA (A^2) per atom; pure numpy, blockwise distance evaluation."""
    n = len(xyz)
    areas = np.zeros(n)
    for start in range(0, n, 256):
        stop = min(n, start + 256)
        d = np.linalg.norm(xyz[start:stop][:, None, :] - xyz[None, :, :], axis=2)
        for ii, i in enumerate(range(start, stop)):
            nb = np.where((d[ii] < rad[i] + rad + 1e-9) & (np.arange(n) != i))[0]
            pts = xyz[i] + SPHERE * rad[i]
            if len(nb):
                dd = np.linalg.norm(pts[:, None, :] - xyz[nb][None, :, :], axis=2)
                exposed = (dd >= rad[nb][None, :]).all(axis=1)
            else:
                exposed = np.ones(len(SPHERE), dtype=bool)
            areas[i] = 4 * np.pi * rad[i] ** 2 * exposed.mean()
    return areas


def kabsch_rmsd(P, Q):
    Pc, Qc = P.mean(0), Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    U, _S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    Pr = (P - Pc) @ R.T + Qc
    return float(np.sqrt(np.mean(np.sum((Pr - Q) ** 2, axis=1))))


def seq_from_atoms(atoms, chain):
    return {a["resseq"]: a["comp"] for a in atoms if a["chain"] == chain and a["atom"] == "CA"}


AA3TO1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E",
    "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F",
    "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
}


# --------------------------------------------------------------------------- templates
def template_hits(af3_root):
    """Parse AF3 template-hit JSONs for chain A and chain B; PDB id + description from CIF."""
    tdir = os.path.join(af3_root, "templates")
    out = {}
    for ch in ("a", "b"):
        qh = json.load(open(os.path.join(tdir, f"{PREFIX}_template_hits_chains_{ch}_query_to_hit.json")))
        hits = []
        for k, h in enumerate(qh):
            cif = os.path.join(tdir, h["name"])
            pdb_id, desc, method = None, None, None
            if os.path.exists(cif):
                with open(cif) as fh:
                    txt = fh.read(400000)
                m = re.search(r"^data_(\w+)", txt, re.M)
                pdb_id = m.group(1) if m else None
                m = re.search(r'_entity\.pdbx_description\s+"?([^"\n]+)', txt)
                desc = m.group(1).strip() if m else None
                m = re.search(r'_exptl\.method\s+"?([^"\n]+)', txt)
                method = m.group(1).strip() if m else None
            q = h["queryIndices"]
            t = h["templateIndices"]
            hits.append(dict(
                hit_index=k, template_file=h["name"], pdb_id=pdb_id,
                description=desc, method=method,
                n_aligned=len(q), query_start=min(q) + 1, query_end=max(q) + 1,
                template_start=min(t) + 1, template_end=max(t) + 1,
                query_coverage_fraction_of_chain=round(len(q) / (N_A if ch == "a" else N_B), 3)))
        out[f"chain_{ch.upper()}"] = hits
    return out


# --------------------------------------------------------------------------- per model
def analyse_model(i, af3_root, afdb_pdb_sasa=None):
    d = af3_root
    conf = json.load(open(os.path.join(d, f"{PREFIX}_summary_confidences_{i}.json")))
    fd = json.load(open(os.path.join(d, f"{PREFIX}_full_data_{i}.json")))
    atoms = parse_cif(os.path.join(d, f"{PREFIX}_model_{i}.cif"))

    A = [a for a in atoms if a["chain"] == "A"]
    B = [a for a in atoms if a["chain"] == "B"]
    assert len({a["resseq"] for a in A}) == N_A, "chain A residue count mismatch"
    assert len({a["resseq"] for a in B}) == N_B, "chain B residue count mismatch"

    pae = np.array(fd["pae"], dtype=float)            # 1200 x 1200, token order A then B
    tch = np.array(fd["token_chain_ids"])
    trid = np.array(fd["token_res_ids"], dtype=int)
    assert list(tch[:N_A]) == ["A"] * N_A and list(tch[N_A:]) == ["B"] * N_B
    assert list(trid[:N_A]) == list(range(1, N_A + 1))
    assert list(trid[N_A:]) == list(range(1, N_B + 1))

    tokA = np.where(tch == "A")[0]
    tokB = np.where(tch == "B")[0]
    M_AB = pae[np.ix_(tokA, tokB)]     # rows A -> cols B
    M_BA = pae[np.ix_(tokB, tokA)]     # rows B -> cols A

    kmin_AB = np.unravel_index(np.argmin(M_AB), M_AB.shape)
    kmin_BA = np.unravel_index(np.argmin(M_BA), M_BA.shape)

    # ---- pLDDT (CA B-factor); label_seq_id restarts at 1 for chain B
    plddt_A = {a["resseq"]: a["b"] for a in A if a["atom"] == "CA"}
    plddt_B = {a["resseq"]: a["b"] for a in B if a["atom"] == "CA"}
    pA = np.array([plddt_A[r] for r in range(1, N_A + 1)])
    pB = np.array([plddt_B[r] for r in range(1, N_B + 1)])

    # ---- coordinates and contact analysis
    ax = np.array([a["xyz"] for a in A])
    bx = np.array([a["xyz"] for a in B])
    ar_a = np.array([a["resseq"] for a in A])
    ar_b = np.array([a["resseq"] for a in B])
    D = np.linalg.norm(bx[:, None, :] - ax[None, :, :], axis=2)   # B x A

    resmin_A = np.full(N_A + 1, 99.0)
    np.minimum.at(resmin_A, ar_a, D.min(axis=0))
    resmin_B = np.full(N_B + 1, 99.0)
    np.minimum.at(resmin_B, ar_b, D.min(axis=1))
    contactA = sorted(int(r) for r in range(1, N_A + 1) if resmin_A[r] <= CONTACT_CUTOFF)
    contactB = sorted(int(r) for r in range(1, N_B + 1) if resmin_B[r] <= CONTACT_CUTOFF)

    # backbone-only minimum
    abb = [k for k, a in enumerate(A) if a["atom"] in ("N", "CA", "C", "O")]
    bbb = [k for k, a in enumerate(B) if a["atom"] in ("N", "CA", "C", "O")]
    Dbb = D[np.ix_(bbb, abb)]
    min_bb = float(Dbb.min())

    # residue-pair contact table (resA, resB) at <= CONTACT_CUTOFF
    pair_min = {}
    for b_i, a_i in np.argwhere(D <= CONTACT_CUTOFF):
        key = (int(ar_a[a_i]), int(ar_b[b_i]))
        v = float(D[b_i, a_i])
        if key not in pair_min or v < pair_min[key]:
            pair_min[key] = v
    pairs = [dict(resA=ra, resB=rb, min_heavy_atom_A=round(v, 2)) for (ra, rb), v in
             sorted(pair_min.items(), key=lambda kv: kv[1])]

    # side-chain polar contacts <= 3.5 A (N/O side-chain atoms, one per chain)
    SC_NO = {"N", "O", "ND1", "ND2", "NE", "NE1", "NE2", "NH1", "NH2", "NZ",
             "OD1", "OD2", "OE1", "OE2", "OG", "OG1", "OH", "SG", "SD"}
    A_pol = [a for a in A if a["elem"] in ("N", "O") and a["atom"] not in ("N", "O")]
    B_pol = [a for a in B if a["elem"] in ("N", "O") and a["atom"] not in ("N", "O")]
    polar = []
    if A_pol and B_pol:
        axp = np.array([a["xyz"] for a in A_pol])
        bxp = np.array([a["xyz"] for a in B_pol])
        Dp = np.linalg.norm(bxp[:, None, :] - axp[None, :, :], axis=2)
        for bi, ai in np.argwhere(Dp <= POLAR_CUTOFF):
            pa, pb = A_pol[ai], B_pol[bi]
            polar.append(dict(resA=pa["resseq"], compA=pa["comp"], atomA=pa["atom"],
                              resB=pb["resseq"], compB=pb["comp"], atomB=pb["atom"],
                              dist_A=round(float(Dp[bi, ai]), 2)))
    polar.sort(key=lambda x: x["dist_A"])

    # salt bridges <= 4.0 A (oppositely charged side chains)
    def charged(atoms_c, table):
        out = []
        for a in atoms_c:
            if a["comp"] in table and a["atom"] in table[a["comp"]]:
                out.append(a)
        return out

    A_pos, A_neg = charged(A, CHARGED_POS), charged(A, CHARGED_NEG)
    B_pos, B_neg = charged(B, CHARGED_POS), charged(B, CHARGED_NEG)
    salt = []
    for grp1, grp2 in ((A_pos, B_neg), (A_neg, B_pos)):
        for a in grp1:
            for b in grp2:
                dd = float(np.linalg.norm(a["xyz"] - b["xyz"]))
                if dd <= SALT_CUTOFF:
                    salt.append(dict(resA=a["resseq"], compA=a["comp"], atomA=a["atom"],
                                     resB=b["resseq"], compB=b["comp"], atomB=b["atom"],
                                     dist_A=round(dd, 2)))
    salt.sort(key=lambda x: x["dist_A"])

    # backbone H-bonds <= 3.5 A
    A_bb = [a for a in A if a["atom"] in ("N", "O")]
    B_bb = [a for a in B if a["atom"] in ("N", "O")]
    bb_hb = 0
    if A_bb and B_bb:
        Dbb2 = np.linalg.norm(np.array([a["xyz"] for a in B_bb])[:, None, :] -
                              np.array([a["xyz"] for a in A_bb])[None, :, :], axis=2)
        bb_hb = int((Dbb2 <= POLAR_CUTOFF).sum())

    # ---- interface PAE sub-matrix (contact residue pairs)
    ia = [r - 1 for r in contactA]
    ib = [r - 1 for r in contactB]
    sub = pae[np.ix_([tokA[k] for k in ia], [tokB[k] for k in ib])]
    interface_pae = dict(mean=round(float(sub.mean()), 2), median=round(float(np.median(sub)), 2),
                         min=round(float(sub.min()), 2), max=round(float(sub.max()), 2))

    cp = np.array(fd["contact_probs"], dtype=float)
    cpsub = cp[np.ix_([tokA[k] for k in ia], [tokB[k] for k in ib])]
    cont_prob = dict(max=round(float(cpsub.max()), 3), mean=round(float(cpsub.mean()), 4),
                     n_pairs_ge_0p5=int((cpsub >= 0.5).sum()))

    # ---- SASA
    xyz = np.array([a["xyz"] for a in atoms])
    rad = np.array([RADII.get(a["elem"], 1.70) for a in atoms])
    areas = sasa_shrake_rupley(xyz, rad)
    for k, a in enumerate(atoms):
        a["sasa"] = float(areas[k])
    A_sc = {"CG", "OD1", "OD2"}
    cat_atoms = [a for a in A if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1]]
    cat_sasa_total = round(float(sum(a["sasa"] for a in cat_atoms)), 1)
    cat_asp = {}
    for r in CAT_ASP:
        ra_ = [a for a in A if a["resseq"] == r]
        cat_asp[f"D{r}"] = dict(sasa_total=round(float(sum(a["sasa"] for a in ra_)), 1),
                                sasa_sidechain=round(float(sum(a["sasa"] for a in ra_ if a["atom"] in A_sc)), 1))

    # ---- catalytic geometry vs sigma
    cat_min = {}
    for r in CAT_ASP:
        sel = [a for a in A if a["resseq"] == r and a["atom"] in A_sc]
        best = None
        for a in sel:
            dd = np.linalg.norm(bx - a["xyz"], axis=1)
            k = int(dd.argmin())
            if best is None or dd[k] < best[0]:
                best = (float(dd[k]), int(ar_b[k]), B[k]["comp"], B[k]["atom"], a["atom"])
        cat_min[f"D{r}"] = dict(min_dist_to_sigma_A=round(best[0], 2), nearest_sigma_res=best[1],
                                nearest_sigma_comp=best[2], nearest_sigma_atom=best[3],
                                nearest_cat_atom=best[4])
    arg_min = {}
    for r in CAT_ARG:
        sel = [a for a in A if a["resseq"] == r and a["atom"] in ("NH1", "NH2", "NE", "CZ")]
        best = None
        for a in sel:
            dd = np.linalg.norm(bx - a["xyz"], axis=1)
            k = int(dd.argmin())
            if best is None or dd[k] < best[0]:
                best = (float(dd[k]), int(ar_b[k]), B[k]["comp"], B[k]["atom"], a["atom"])
        arg_min[f"R{r}"] = dict(min_dist_to_sigma_A=round(best[0], 2), nearest_sigma_res=best[1],
                                nearest_sigma_comp=best[2], nearest_sigma_atom=best[3],
                                nearest_arg_atom=best[4])

    cat_xyz = np.array([a["xyz"] for a in cat_atoms])
    Dcat = np.linalg.norm(bx[:, None, :] - cat_xyz[None, :, :], axis=2)
    n_sigma_atoms_cat = int((Dcat.min(axis=1) <= CONTACT_CUTOFF).sum())
    sigma_res_cat = sorted(set(int(ar_b[k]) for k in np.where(Dcat.min(axis=1) <= CONTACT_CUTOFF)[0]))

    # sigma-facing residues of the coiled coil (Phase 1 mapping)
    facing = {}
    for label, r in SIGMA_FACING.items():
        sel = [a for a in A if a["resseq"] == r and a["atom"] != "CA"]
        if not sel:
            facing[label] = None
            continue
        dd = np.linalg.norm(bx[:, None, :] - np.array([a["xyz"] for a in sel])[None, :, :], axis=2)
        k = np.unravel_index(np.argmin(dd), dd.shape)
        facing[label] = dict(resA=r, compA=sel[0]["comp"],
                             min_dist_to_sigma_A=round(float(dd[k]), 2),
                             nearest_sigma_res=int(ar_b[k[0]]), nearest_sigma_comp=B[k[0]]["comp"])

    # ---- sequence checks
    seqA = seq_from_atoms(A, "A")
    seqB = seq_from_atoms(B, "B")
    cat_seq = "".join(AA3TO1.get(seqA[r], "X") for r in range(CAT_LOOP[0], CAT_LOOP[1] + 1))
    res = {
        "model": i, "seed": SEED, "job_name": JOB_NAME,
        "n_res_total": len(A) + len(B), "n_res_A": N_A, "n_res_B": N_B,
        "iptm": conf.get("iptm"), "ptm": conf.get("ptm"), "ranking_score": conf.get("ranking_score"),
        "has_clash": conf.get("has_clash"), "fraction_disordered": conf.get("fraction_disordered"),
        "chain_ptm_A": conf["chain_ptm"][0], "chain_ptm_B": conf["chain_ptm"][1],
        "chain_iptm_A": conf["chain_iptm"][0], "chain_iptm_B": conf["chain_iptm"][1],
        "chain_pair_iptm_A_to_B": conf["chain_pair_iptm"][0][1],
        "chain_pair_iptm_B_to_A": conf["chain_pair_iptm"][1][0],
        "chain_pair_pae_min_A_to_B_summary": conf["chain_pair_pae_min"][0][1],
        "chain_pair_pae_min_B_to_A_summary": conf["chain_pair_pae_min"][1][0],
        "pae_min_cross_A_to_B": round(float(M_AB.min()), 2),
        "pae_min_cross_B_to_A": round(float(M_BA.min()), 2),
        "pae_min_cross_min": round(float(min(M_AB.min(), M_BA.min())), 2),
        "pae_min_A_to_B_at": f"A{trid[tokA[kmin_AB[0]]]}-B{trid[tokB[kmin_AB[1]]]}",
        "pae_min_B_to_A_at": f"B{trid[tokB[kmin_BA[0]]]}-A{trid[tokA[kmin_BA[1]]]}",
        "pae_cross_AB_median": round(float(np.median(M_AB)), 1),
        "pae_cross_AB_frac_lt5": round(float((M_AB < 5).mean()), 4),
        "pae_cross_AB_frac_lt10": round(float((M_AB < 10).mean()), 4),
        "pae_cross_AB_frac_lt20": round(float((M_AB < 20).mean()), 4),
        "pae_B_res_with_min_pae_lt8": int((M_BA.min(axis=1) < 8).sum()),
        "pae_B_res_with_min_pae_lt10": int((M_BA.min(axis=1) < 10).sum()),
        "pae_interface_mean": interface_pae["mean"], "pae_interface_median": interface_pae["median"],
        "pae_interface_min": interface_pae["min"], "pae_interface_max": interface_pae["max"],
        "plddt_A_ca_mean": round(float(pA.mean()), 2), "plddt_B_ca_mean": round(float(pB.mean()), 2),
        "plddt_all_ca_mean": round(float(np.mean(list(pA) + list(pB))), 2),
        "plddt_A_ca_min": round(float(pA.min()), 1), "plddt_A_ca_max": round(float(pA.max()), 1),
        "plddt_B_ca_min": round(float(pB.min()), 1), "plddt_B_ca_max": round(float(pB.max()), 1),
        "plddt_A_frac_ge90": round(float((pA >= 90).mean()), 3),
        "plddt_A_frac_lt70": round(float((pA < 70).mean()), 3),
        "plddt_B_frac_ge70": round(float((pB >= 70).mean()), 3),
        "plddt_B_interface_mean": round(float(np.mean([plddt_B[r] for r in contactB])), 2),
        "plddt_B_noninterface_mean": round(float(np.mean([plddt_B[r] for r in range(1, N_B + 1)
                                                           if r not in set(contactB)])), 2),
        "n_contact_A_4p5": len(contactA), "n_contact_B_4p5": len(contactB),
        "contact_range_A_4p5": f"{min(contactA)}-{max(contactA)}" if contactA else None,
        "contact_range_B_4p5": f"{min(contactB)}-{max(contactB)}" if contactB else None,
        "min_heavy_atom_A_B": round(float(D.min()), 2),
        "min_backbone_A_B": round(min_bb, 2),
        "n_residue_pairs_4p5": len(pairs),
        "n_polar_sidechain_3p5": len(polar),
        "n_salt_bridges_4p0": len(salt),
        "n_backbone_hbond_3p5": bb_hb,
        "contact_prob_max": cont_prob["max"], "contact_prob_mean": cont_prob["mean"],
        "contact_prob_n_pairs_ge_0p5": cont_prob["n_pairs_ge_0p5"],
        "cat_seq_710_716": cat_seq,
        "cat_sasa_total_710_716": cat_sasa_total,
        "cat_sasa_D712_total": cat_asp["D712"]["sasa_total"],
        "cat_sasa_D712_sidechain": cat_asp["D712"]["sasa_sidechain"],
        "cat_sasa_D714_total": cat_asp["D714"]["sasa_total"],
        "cat_sasa_D714_sidechain": cat_asp["D714"]["sasa_sidechain"],
        "cat_sasa_D716_total": cat_asp["D716"]["sasa_total"],
        "cat_sasa_D716_sidechain": cat_asp["D716"]["sasa_sidechain"],
        "cat_D712_min_to_sigma": cat_min["D712"]["min_dist_to_sigma_A"],
        "cat_D714_min_to_sigma": cat_min["D714"]["min_dist_to_sigma_A"],
        "cat_D716_min_to_sigma": cat_min["D716"]["min_dist_to_sigma_A"],
        "cat_R677_min_to_sigma": arg_min["R677"]["min_dist_to_sigma_A"],
        "cat_R936_min_to_sigma": arg_min["R936"]["min_dist_to_sigma_A"],
        "n_sigma_atoms_within_4p5_of_cat_loop": n_sigma_atoms_cat,
        "sigma_res_within_4p5_of_cat_loop": sigma_res_cat,
        "r278equiv_R565_to_sigma": facing["R278_equiv_R565"]["min_dist_to_sigma_A"] if facing["R278_equiv_R565"] else None,
    }

    detail = {
        "contacts_A": contactA, "contacts_B": contactB,
        "resmin_A": {str(r): round(float(resmin_A[r]), 2) for r in range(1, N_A + 1)},
        "resmin_B": {str(r): round(float(resmin_B[r]), 2) for r in range(1, N_B + 1)},
        "pairs": pairs, "polar_contacts": polar, "salt_bridges": salt,
        "interface_pae": interface_pae, "contact_prob": cont_prob,
        "pae_B_min_per_res": [round(float(v), 1) for v in M_BA.min(axis=1)],
        "pae_A_min_per_res": [round(float(v), 1) for v in M_AB.min(axis=1)],
        "catalytic": {"seq_710_716": cat_seq, "sasa_total_710_716": cat_sasa_total,
                      "asp": cat_asp, "asp_to_sigma": cat_min, "arg_to_sigma": arg_min,
                      "n_sigma_atoms_within_4p5_of_cat_loop": n_sigma_atoms_cat,
                      "sigma_res_within_4p5_of_cat_loop": sigma_res_cat},
        "sigma_facing": facing,
        "plddt_A": [round(float(v), 1) for v in pA],
        "plddt_B": [round(float(v), 1) for v in pB],
    }
    return res, detail, atoms


# --------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=DEFAULT_AF3_ROOT)
    ap.add_argument("--outdir", default=os.path.join(PKG, "results"))
    ap.add_argument("--inputs-dir", default=os.path.join(PKG, "inputs"))
    ap.add_argument("--afdb-pdb", default=DEFAULT_AFDB_PDB)
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    outdir = os.path.abspath(args.outdir)
    os.makedirs(outdir, exist_ok=True)

    # ---- verify the submitted job request against inputs/ JSON
    jr = json.load(open(os.path.join(af3_root, f"{PREFIX}_job_request.json")))[0]
    in_job = json.load(open(os.path.join(args.inputs_dir, "af3_miniRNAP_269_ECFsigma_complex.json")))[0]
    seqs_jr = [s["proteinChain"]["sequence"] for s in jr["sequences"]]
    seqs_in = [s["proteinChain"]["sequence"] for s in in_job["sequences"]]
    job_check = dict(
        seed_match=str(jr["modelSeeds"][0]) == SEED,
        name_match=jr["name"] == JOB_NAME,
        sequences_match=seqs_jr == seqs_in,
        chain_lengths=[len(s) for s in seqs_jr],
        total_residues=sum(len(s) for s in seqs_jr),
        input_file="inputs/af3_miniRNAP_269_ECFsigma_complex.json",
    )
    assert all(job_check[k] for k in ("seed_match", "name_match", "sequences_match")), job_check

    # ---- SASA reference: unbound AFDB monomer AF-A0A1F6CQV8-F1 v6 (chain A only)
    afdb_ref = None
    if os.path.exists(args.afdb_pdb):
        mono = parse_pdb(args.afdb_pdb)
        mx = np.array([a["xyz"] for a in mono])
        mr = np.array([RADII.get(a["elem"], 1.70) for a in mono])
        ma = sasa_shrake_rupley(mx, mr)
        for k, a in enumerate(mono):
            a["sasa"] = float(ma[k])
        afdb_ref = dict(
            source="AlphaFold DB AF-A0A1F6CQV8-F1 model v6 (chain A alone, 1,001 aa)",
            cat_sasa_total_710_716=round(float(sum(a["sasa"] for a in mono if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1])), 1),
            asp={f"D{r}": dict(sasa_total=round(float(sum(a["sasa"] for a in mono if a["resseq"] == r)), 1),
                               sasa_sidechain=round(float(sum(a["sasa"] for a in mono if a["resseq"] == r and a["atom"] in {"CG", "OD1", "OD2"})), 1))
                 for r in CAT_ASP},
            total_protein_sasa=round(float(ma.sum()), 1),
            n_atoms=len(mono),
        )

    # ---- models 0..4
    rows, details, atoms_all = [], [], []
    for i in range(5):
        r, d, atoms = analyse_model(i, af3_root, afdb_ref)
        rows.append(r)
        details.append(d)
        atoms_all.append(atoms)

    # ---- cross-model consistency of contact residues
    def consistency(details, key, n):
        freq = {}
        for r in range(1, n + 1):
            freq[r] = sum(1 for d in details if r in set(d[key]))
        return freq

    freqA = consistency(details, "contacts_A", N_A)
    freqB = consistency(details, "contacts_B", N_B)
    coreA = sorted(r for r, c in freqA.items() if c == 5)
    coreB = sorted(r for r, c in freqB.items() if c == 5)
    unionA = sorted(r for r, c in freqA.items() if c >= 1)
    unionB = sorted(r for r, c in freqB.items() if c >= 1)

    # residue contact matrix (A and B): number of models in contact, mean min-distance, mean pLDDT
    seqA = seq_from_atoms(atoms_all[0], "A")
    seqB = seq_from_atoms(atoms_all[0], "B")
    res_matrix_A = []
    for r in range(1, N_A + 1):
        if freqA[r] == 0:
            continue
        res_matrix_A.append(dict(res=r, aa=AA3TO1.get(seqA[r], "X"), n_models=freqA[r],
                                 min_dist_mean=round(float(np.mean([details[m]["resmin_A"][str(r)] for m in range(5)])), 2),
                                 min_dist_min=round(float(min(details[m]["resmin_A"][str(r)] for m in range(5))), 2),
                                 plddt_mean=round(float(np.mean([details[m]["plddt_A"][r - 1] for m in range(5)])), 1)))
    res_matrix_B = []
    for r in range(1, N_B + 1):
        if freqB[r] == 0:
            continue
        res_matrix_B.append(dict(res=r, aa=AA3TO1.get(seqB[r], "X"), n_models=freqB[r],
                                 min_dist_mean=round(float(np.mean([details[m]["resmin_B"][str(r)] for m in range(5)])), 2),
                                 min_dist_min=round(float(min(details[m]["resmin_B"][str(r)] for m in range(5))), 2),
                                 plddt_mean=round(float(np.mean([details[m]["plddt_B"][r - 1] for m in range(5)])), 1)))

    # residue-pair contact matrix across models
    pair_freq = {}
    for m, d in enumerate(details):
        for p in d["pairs"]:
            key = (p["resA"], p["resB"])
            pair_freq.setdefault(key, []).append((m, p["min_heavy_atom_A"]))
    pair_matrix = []
    for (ra, rb), lst in sorted(pair_freq.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        dists = [None] * 5
        for m, v in lst:
            dists[m] = v
        pair_matrix.append(dict(resA=ra, aaA=AA3TO1.get(seqA[ra], "X"), resB=rb,
                                aaB=AA3TO1.get(seqB[rb], "X"), n_models=len(lst),
                                min_dist_per_model=dists,
                                min_dist=round(float(min(v for _, v in lst)), 2)))

    # ---- cross-model Kabsch RMSD
    ca = []
    for atoms in atoms_all:
        ca.append({(a["chain"], a["resseq"]): a["xyz"] for a in atoms if a["atom"] == "CA"})
    orders = {
        "complex_1200CA": [("A", r) for r in range(1, N_A + 1)] + [("B", r) for r in range(1, N_B + 1)],
        "chain_A_1001CA": [("A", r) for r in range(1, N_A + 1)],
        "chain_B_199CA": [("B", r) for r in range(1, N_B + 1)],
        "core_interface_A": [("A", r) for r in coreA],
        "core_interface_B": [("B", r) for r in coreB],
        "cat_loop_710_716": [("A", r) for r in range(CAT_LOOP[0], CAT_LOOP[1] + 1)],
    }
    rmsd = {}
    for name, order in orders.items():
        M = np.zeros((5, 5))
        for i in range(5):
            for j in range(5):
                P = np.array([ca[i][k] for k in order])
                Q = np.array([ca[j][k] for k in order])
                M[i, j] = kabsch_rmsd(P, Q)
        iu = np.triu_indices(5, 1)
        rmsd[name] = dict(matrix=[[round(float(v), 3) for v in row] for row in M],
                          min=round(float(M[iu].min()), 3), max=round(float(M[iu].max()), 3),
                          mean=round(float(M[iu].mean()), 3),
                          max_pair=[int(np.unravel_index(np.argmax(M), M.shape)[0]),
                                    int(np.unravel_index(np.argmax(M), M.shape)[1])],
                          n_ca=len(order))

    # ---- template hits
    th = template_hits(af3_root)

    # ---- write CSV
    cols = list(rows[0].keys())
    with open(os.path.join(outdir, "af3_5model_table.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(cols)
        for r in rows:
            wr.writerow([r[c] for c in cols])

    # ---- summary ranges
    def rng(key):
        vals = [r[key] for r in rows if r[key] is not None]
        return [min(vals), max(vals)]

    def mean(key):
        vals = [r[key] for r in rows if r[key] is not None]
        return round(float(np.mean(vals)), 3)

    summary = {
        "job": dict(name=JOB_NAME, seed=SEED, n_models=5, n_res_A=N_A, n_res_B=N_B,
                    total_residues=N_A + N_B, job_request_check=job_check),
        "per_model_ranges": {
            "iptm": rng("iptm"), "ptm": rng("ptm"), "ranking_score": rng("ranking_score"),
            "has_clash": rng("has_clash"), "fraction_disordered": rng("fraction_disordered"),
            "chain_ptm_A": rng("chain_ptm_A"), "chain_ptm_B": rng("chain_ptm_B"),
            "chain_iptm_A": rng("chain_iptm_A"), "chain_iptm_B": rng("chain_iptm_B"),
            "pae_min_cross_A_to_B": rng("pae_min_cross_A_to_B"),
            "pae_min_cross_B_to_A": rng("pae_min_cross_B_to_A"),
            "pae_min_cross_min": rng("pae_min_cross_min"),
            "pae_interface_mean": rng("pae_interface_mean"),
            "pae_interface_median": rng("pae_interface_median"),
            "pae_cross_AB_median": rng("pae_cross_AB_median"),
            "pae_cross_AB_frac_lt5": rng("pae_cross_AB_frac_lt5"),
            "pae_cross_AB_frac_lt10": rng("pae_cross_AB_frac_lt10"),
            "pae_cross_AB_frac_lt20": rng("pae_cross_AB_frac_lt20"),
            "pae_B_res_with_min_pae_lt8": rng("pae_B_res_with_min_pae_lt8"),
            "pae_B_res_with_min_pae_lt10": rng("pae_B_res_with_min_pae_lt10"),
            "plddt_A_ca_mean": rng("plddt_A_ca_mean"), "plddt_B_ca_mean": rng("plddt_B_ca_mean"),
            "plddt_all_ca_mean": rng("plddt_all_ca_mean"),
            "plddt_A_frac_ge90": rng("plddt_A_frac_ge90"),
            "plddt_B_interface_mean": rng("plddt_B_interface_mean"),
            "n_contact_A_4p5": rng("n_contact_A_4p5"), "n_contact_B_4p5": rng("n_contact_B_4p5"),
            "min_heavy_atom_A_B": rng("min_heavy_atom_A_B"),
            "min_backbone_A_B": rng("min_backbone_A_B"),
            "n_residue_pairs_4p5": rng("n_residue_pairs_4p5"),
            "n_polar_sidechain_3p5": rng("n_polar_sidechain_3p5"),
            "n_salt_bridges_4p0": rng("n_salt_bridges_4p0"),
            "n_backbone_hbond_3p5": rng("n_backbone_hbond_3p5"),
            "cat_sasa_total_710_716": rng("cat_sasa_total_710_716"),
            "cat_sasa_D712_sidechain": rng("cat_sasa_D712_sidechain"),
            "cat_sasa_D714_sidechain": rng("cat_sasa_D714_sidechain"),
            "cat_sasa_D716_sidechain": rng("cat_sasa_D716_sidechain"),
            "cat_D712_min_to_sigma": rng("cat_D712_min_to_sigma"),
            "cat_D714_min_to_sigma": rng("cat_D714_min_to_sigma"),
            "cat_D716_min_to_sigma": rng("cat_D716_min_to_sigma"),
            "cat_R677_min_to_sigma": rng("cat_R677_min_to_sigma"),
            "cat_R936_min_to_sigma": rng("cat_R936_min_to_sigma"),
            "n_sigma_atoms_within_4p5_of_cat_loop": rng("n_sigma_atoms_within_4p5_of_cat_loop"),
            "r278equiv_R565_to_sigma": rng("r278equiv_R565_to_sigma"),
            "contact_prob_max": rng("contact_prob_max"),
            "contact_prob_n_pairs_ge_0p5": rng("contact_prob_n_pairs_ge_0p5"),
        },
        "per_model_means": {
            "iptm": mean("iptm"), "ptm": mean("ptm"), "plddt_A_ca_mean": mean("plddt_A_ca_mean"),
            "plddt_B_ca_mean": mean("plddt_B_ca_mean"), "pae_min_cross_min": mean("pae_min_cross_min"),
            "n_contact_A_4p5": mean("n_contact_A_4p5"), "n_contact_B_4p5": mean("n_contact_B_4p5"),
        },
        "interface": {
            "core_A_5of5": coreA, "core_B_5of5": coreB,
            "core_A_count": len(coreA), "core_B_count": len(coreB),
            "union_A_count": len(unionA), "union_B_count": len(unionB),
            "union_A": unionA, "union_B": unionB,
            "core_interface_pairs_5of5": int(sum(1 for p in pair_matrix if p["n_models"] == 5)),
        },
        "residue_contact_matrix_A": res_matrix_A,
        "residue_contact_matrix_B": res_matrix_B,
        "contact_pair_matrix": pair_matrix,
        "cross_model_rmsd": rmsd,
        "sasa_reference_unbound_AFDB": afdb_ref,
        "template_hits": th,
        "notes": [
            "Five models from one seed (269002) are not independent biological replicates.",
            "AF3 template hits: chain A templated on bacterial RNAP beta subunits; chain B templated on ECF sigma structures.",
            "Contact residue = any heavy atom <= 4.5 A from any heavy atom of the other chain.",
            "SASA: Shrake-Rupley, 128 sphere points, radii C 1.70 / N 1.55 / O 1.52 / S 1.80 A.",
        ],
    }

    table = {
        "job": summary["job"],
        "models": rows,
        "details": details,
        "summary": summary,
    }
    with open(os.path.join(outdir, "af3_5model_table.json"), "w") as fh:
        json.dump(table, fh, indent=1, ensure_ascii=False)
    with open(os.path.join(outdir, "af3_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, ensure_ascii=False)
    with open(os.path.join(outdir, "template_hits.json"), "w") as fh:
        json.dump(th, fh, indent=1, ensure_ascii=False)

    def sha256(path):
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()

    verified = {
        "job_request_check": job_check,
        "headline": {
            "iptm_range": rng("iptm"), "ptm_range": rng("ptm"),
            "has_clash_all_zero": all(r["has_clash"] == 0.0 for r in rows),
            "pae_min_cross_B_to_A_range": rng("pae_min_cross_B_to_A"),
            "pae_min_cross_A_to_B_range": rng("pae_min_cross_A_to_B"),
            "plddt_A_ca_mean_range": rng("plddt_A_ca_mean"),
            "plddt_B_ca_mean_range": rng("plddt_B_ca_mean"),
            "chain_ptm_B_range": rng("chain_ptm_B"),
            "n_contact_A_range": rng("n_contact_A_4p5"), "n_contact_B_range": rng("n_contact_B_4p5"),
            "min_backbone_range": rng("min_backbone_A_B"),
            "pae_min_B_to_A_locations": sorted(set(r["pae_min_B_to_A_at"] for r in rows)),
            "pae_min_A_to_B_locations": sorted(set(r["pae_min_A_to_B_at"] for r in rows)),
            "cat_seq_all_NADFDGD": all(r["cat_seq_710_716"] == "NADFDGD" for r in rows),
            "cat_sasa_range": rng("cat_sasa_total_710_716"),
            "cat_sasa_unbound_AFDB": afdb_ref["cat_sasa_total_710_716"] if afdb_ref else None,
            "cat_D716_to_sigma_range": rng("cat_D716_min_to_sigma"),
            "cat_R677_to_sigma_range": rng("cat_R677_min_to_sigma"),
            "core_interface_A_count": len(coreA), "core_interface_B_count": len(coreB),
            "template_chain_A_pdbs": [h["pdb_id"] for h in th["chain_A"]],
            "template_chain_B_pdbs": [h["pdb_id"] for h in th["chain_B"]],
        },
        "sha256": {
            "af3_5model_table.csv": sha256(os.path.join(outdir, "af3_5model_table.csv")),
            "af3_5model_table.json": sha256(os.path.join(outdir, "af3_5model_table.json")),
            "af3_summary.json": sha256(os.path.join(outdir, "af3_summary.json")),
        },
    }
    with open(os.path.join(outdir, "verified_numbers.json"), "w") as fh:
        json.dump(verified, fh, indent=1, ensure_ascii=False)

    print("wrote", outdir)
    for k, v in verified["headline"].items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
