#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:05 KST · v1.1.0 (local build pending release)
"""06_analyze_af3_v11_scrambled_5body.py — v1.1.0 independent recomputation of the two NEW
AlphaFold Server (AF3) jobs for Claude Conjecture #269:

  (1) "miniRNAP269_sigma_scrambled"  (seed 269009, 5 models)
      chain A = mini-RNAP (A0A1F6CQV8 / OGG51546.1, 1,001 aa)
      chain B = SCRAMBLED ECF sigma (199 aa; M1 fixed; amino-acid composition 100 % identical
                to OGG51547.1; sequence identity 7.0 %) — negative control
  (2) "miniRNAP269_sigma_DNA_RNA4"  (seed 269003, 5 models)
      chain A = mini-RNAP (1,001 aa), chain B = paired ECF sigma OGG51547.1 (199 aa),
      chain C/D = 50 + 50 nt promoter duplex (GAAC-N16-GTGTC at C 11-35),
      chain E = 4-nt RNA CAUA — five-body holoenzyme attempt

All metrics are recomputed from the raw AF3 output (summary_confidences_*.json,
full_data_*.json, model_*.cif, templates/*_query_to_hit.json, *_job_request.json).
Raw AF3 outputs are NOT redistributed (AlphaFold Server Output Terms of Use).

Definitions are the same as scripts/01_analyze_af3_5models.py (contact <= 4.5 A heavy atom;
side-chain polar <= 3.5 A; salt bridge <= 4.0 A; backbone H-bond <= 3.5 A; Shrake-Rupley SASA
128 points).  New here:
  * pLDDT_atom_mean: mean over ALL heavy atoms of a chain, read from the mmCIF B_iso_or_equiv
    (equals full_data["atom_plddts"] per chain); protein chains also report the CA mean.
  * severe-overlap ("clash") count: inter-chain heavy-atom pairs < 2.0 A (and < 1.0 A).
  * five-body pairwise tables for every unordered chain pair X-Y: minimum heavy-atom
    distance, number of heavy-atom pairs <= 4.5 A, residue-pair contacts, contact residues
    on each side, PAE minimum in both directions (raw PAE matrix), summary chain_pair_iptm
    and chain_pair_pae_min.
  * catalytic geometry of the 5-body model: nearest atom distance from the NADFDGD loop
    (710-716) and from D712/D714/D716/R677/R936 to the RNA (E) and DNA (C, D) chains.
  * sequence checks: scrambled sigma composition identical to OGG51547.1; 5-body DNA
    duplex sequence and RNA CAUA read back from the mmCIF.

Outputs (results/):
  af3_scrambled_table.csv / .json      per-model table for the scrambled-sigma control
  af3_scrambled_summary.json
  af3_5body_table.csv / .json          per-model table for the five-body holoenzyme job
  af3_5body_summary.json
  v11_verified_numbers.json            headline numbers + SHA-256 of the four tables
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
RESEARCH = os.path.join(WS, "research", "minirnap-269")
DEFAULT_SCRAMBLED_ROOT = os.path.join(RESEARCH, "af3_sigma_scrambled")
DEFAULT_FIVEBODY_ROOT = os.path.join(RESEARCH, "af3_sigma_DNA_RNA4")
DEFAULT_REAL_ROOT = os.path.join(RESEARCH, "af3_miniRNAP_sigma")
DEFAULT_AFDB_PDB = os.path.join(RESEARCH, "data", "structures", "AF-A0A1F6CQV8-F1-model_v6.pdb")

CONTACT_CUTOFF = 4.5
POLAR_CUTOFF = 3.5
SALT_CUTOFF = 4.0
CLASH_2A = 2.0
CLASH_1A = 1.0
CAT_LOOP = (710, 716)
CAT_ASP = (712, 714, 716)
CAT_ARG = (677, 936)

RADII = {"C": 1.70, "N": 1.55, "O": 1.52, "S": 1.80, "P": 1.80}
N_SPHERE = 128
CHARGED_POS = {"ARG": ("NH1", "NH2", "NE"), "LYS": ("NZ",), "HIS": ("ND1", "NE2")}
CHARGED_NEG = {"ASP": ("OD1", "OD2"), "GLU": ("OE1", "OE2")}
AA3TO1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E",
    "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F",
    "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
}
NUC1 = {"DA": "A", "DC": "C", "DG": "G", "DT": "T", "A": "A", "C": "C", "G": "G", "U": "U"}

# chain layouts of the two new jobs
SCRAMBLED = dict(job="miniRNAP269_sigma_scrambled", prefix="fold_minirnap269_sigma_scrambled",
                 seed="269009", chains=["A", "B"], n_res={"A": 1001, "B": 199},
                 input_file="af3_miniRNAP_269_ECFsigma_scrambled.json")
FIVEBODY = dict(job="miniRNAP269_sigma_DNA_RNA4", prefix="fold_minirnap269_sigma_dna_rna4",
                seed="269003", chains=["A", "B", "C", "D", "E"],
                n_res={"A": 1001, "B": 199, "C": 50, "D": 50, "E": 4},
                input_file="af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json")


# --------------------------------------------------------------------------- helpers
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
        atoms.append(dict(atom=p[idx["label_atom_id"]].strip('"'), comp=p[idx["label_comp_id"]],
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
                atoms.append(dict(atom=line[12:16].strip(), comp=line[17:20].strip(),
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


def chain_atoms(atoms, ch):
    return [a for a in atoms if a["chain"] == ch]


def min_dist(X, Y):
    D = np.linalg.norm(X[:, None, :] - Y[None, :, :], axis=2)
    return float(D.min())


def pair_metrics(A, B, pae_AB, pae_BA, cp_AB=None):
    """Same conventions as scripts/01_analyze_af3_5models.py for a pair of chain atom lists
    (A = row chain in pae_AB, B = column chain)."""
    ax = np.array([a["xyz"] for a in A])
    bx = np.array([a["xyz"] for a in B])
    ar_a = np.array([a["resseq"] for a in A])
    ar_b = np.array([a["resseq"] for a in B])
    D = np.linalg.norm(bx[:, None, :] - ax[None, :, :], axis=2)       # B x A
    resmin_A = {}
    resmin_B = {}
    for r in np.unique(ar_a):
        resmin_A[int(r)] = float(D[:, ar_a == r].min())
    for r in np.unique(ar_b):
        resmin_B[int(r)] = float(D[ar_b == r, :].min())
    contactA = sorted(r for r, v in resmin_A.items() if v <= CONTACT_CUTOFF)
    contactB = sorted(r for r, v in resmin_B.items() if v <= CONTACT_CUTOFF)
    abb = [k for k, a in enumerate(A) if a["atom"] in ("N", "CA", "C", "O")]
    bbb = [k for k, a in enumerate(B) if a["atom"] in ("N", "CA", "C", "O")]
    min_bb = float(D[np.ix_(bbb, abb)].min()) if abb and bbb else None
    pair_min = {}
    n_atoms_le = int((D <= CONTACT_CUTOFF).sum())
    for b_i, a_i in np.argwhere(D <= CONTACT_CUTOFF):
        key = (int(ar_a[a_i]), int(ar_b[b_i]))
        v = float(D[b_i, a_i])
        if key not in pair_min or v < pair_min[key]:
            pair_min[key] = v
    pairs = [dict(resA=ra, resB=rb, min_heavy_atom_A=round(v, 2))
             for (ra, rb), v in sorted(pair_min.items(), key=lambda kv: kv[1])]

    A_pol = [a for a in A if a["elem"] in ("N", "O") and a["atom"] not in ("N", "O")]
    B_pol = [a for a in B if a["elem"] in ("N", "O") and a["atom"] not in ("N", "O")]
    n_polar = 0
    if A_pol and B_pol:
        Dp = np.linalg.norm(np.array([a["xyz"] for a in B_pol])[:, None, :] -
                            np.array([a["xyz"] for a in A_pol])[None, :, :], axis=2)
        n_polar = int((Dp <= POLAR_CUTOFF).sum())

    def charged(atoms_c, table):
        return [a for a in atoms_c if a["comp"] in table and a["atom"] in table[a["comp"]]]

    n_salt = 0
    for grp1, grp2 in ((charged(A, CHARGED_POS), charged(B, CHARGED_NEG)),
                       (charged(A, CHARGED_NEG), charged(B, CHARGED_POS))):
        for a in grp1:
            for b in grp2:
                if float(np.linalg.norm(a["xyz"] - b["xyz"])) <= SALT_CUTOFF:
                    n_salt += 1
    A_bb = [a for a in A if a["atom"] in ("N", "O")]
    B_bb = [a for a in B if a["atom"] in ("N", "O")]
    n_bbhb = 0
    if A_bb and B_bb:
        D2 = np.linalg.norm(np.array([a["xyz"] for a in B_bb])[:, None, :] -
                            np.array([a["xyz"] for a in A_bb])[None, :, :], axis=2)
        n_bbhb = int((D2 <= POLAR_CUTOFF).sum())

    ia = [r - 1 for r in contactA]
    ib = [r - 1 for r in contactB]
    if ia and ib:
        sub = pae_AB[np.ix_(ia, ib)]
        ipae = dict(mean=round(float(sub.mean()), 2), median=round(float(np.median(sub)), 2),
                    min=round(float(sub.min()), 2), max=round(float(sub.max()), 2))
    else:
        ipae = dict(mean=None, median=None, min=None, max=None)

    n_clash2 = int((D < CLASH_2A).sum())
    n_clash1 = int((D < CLASH_1A).sum())
    return dict(
        n_contact_A=len(contactA), n_contact_B=len(contactB),
        contactA=contactA, contactB=contactB,
        resmin_A=resmin_A, resmin_B=resmin_B,
        min_heavy=round(float(D.min()), 2),
        min_backbone=None if min_bb is None else round(min_bb, 2),
        n_atom_pairs_le_4p5=n_atoms_le,
        n_residue_pairs=len(pairs), pairs=pairs,
        n_polar_sidechain=n_polar, n_salt_bridges=n_salt, n_backbone_hbond=n_bbhb,
        interface_pae=ipae,
        n_heavy_pairs_lt_2p0=n_clash2, n_heavy_pairs_lt_1p0=n_clash1,
        min_pae_AB=round(float(pae_AB.min()), 2), min_pae_BA=round(float(pae_BA.min()), 2),
    )


def pae_block(fd, ch_a, ch_b):
    """Return the PAE sub-matrix rows=ch_a tokens, columns=ch_b tokens."""
    pae = np.array(fd["pae"], dtype=float)
    tch = np.array(fd["token_chain_ids"])
    ta = np.where(tch == ch_a)[0]
    tb = np.where(tch == ch_b)[0]
    return pae[np.ix_(ta, tb)], ta, tb


def template_hits(af3_root, prefix, n_res):
    tdir = os.path.join(af3_root, "templates")
    out = {}
    for ch in ("a", "b"):
        f = os.path.join(tdir, f"{prefix}_template_hits_chains_{ch}_query_to_hit.json")
        if not os.path.exists(f):
            continue
        qh = json.load(open(f))
        hits = []
        for k, h in enumerate(qh):
            cif = os.path.join(tdir, h["name"])
            pdb_id = desc = None
            if os.path.exists(cif):
                with open(cif) as fh:
                    txt = fh.read(400000)
                m = re.search(r"^data_(\w+)", txt, re.M)
                pdb_id = m.group(1) if m else None
                m = re.search(r'_entity\.pdbx_description\s+"?([^"\n]+)', txt)
                desc = m.group(1).strip() if m else None
            q, t = h["queryIndices"], h["templateIndices"]
            hits.append(dict(hit_index=k, template_file=h["name"], pdb_id=pdb_id, description=desc,
                             n_aligned=len(q), query_start=min(q) + 1, query_end=max(q) + 1,
                             template_start=min(t) + 1, template_end=max(t) + 1,
                             query_coverage_fraction_of_chain=round(len(q) / n_res[ch.upper()], 3)))
        out[f"chain_{ch.upper()}"] = hits
    return out


def check_job_request(root, cfg, inputs_dir):
    jr = json.load(open(os.path.join(root, f"{cfg['prefix']}_job_request.json")))[0]
    in_job = json.load(open(os.path.join(inputs_dir, cfg["input_file"])))[0]
    seqs_jr = [list(s.values())[0]["sequence"] for s in jr["sequences"]]
    seqs_in = [list(s.values())[0]["sequence"] for s in in_job["sequences"]]
    out = dict(seed_match=str(jr["modelSeeds"][0]) == cfg["seed"],
               name_match=jr["name"] == cfg["job"],
               sequences_match=seqs_jr == seqs_in,
               chain_lengths=[len(s) for s in seqs_jr],
               total_residues=sum(len(s) for s in seqs_jr),
               input_file=f"inputs/{cfg['input_file']}",
               chains=[list(s.keys())[0] for s in jr["sequences"]])
    return out, jr, seqs_jr


# --------------------------------------------------------------------------- scrambled sigma (2 chains)
def analyse_scrambled(root, afdb_loop_sasa):
    cfg = SCRAMBLED
    rows, details, atoms_all = [], [], []
    for i in range(5):
        conf = json.load(open(os.path.join(root, f"{cfg['prefix']}_summary_confidences_{i}.json")))
        fd = json.load(open(os.path.join(root, f"{cfg['prefix']}_full_data_{i}.json")))
        atoms = parse_cif(os.path.join(root, f"{cfg['prefix']}_model_{i}.cif"))
        A = chain_atoms(atoms, "A")
        B = chain_atoms(atoms, "B")
        assert len({a["resseq"] for a in A}) == cfg["n_res"]["A"]
        assert len({a["resseq"] for a in B}) == cfg["n_res"]["B"]

        paeAB, tokA, tokB = pae_block(fd, "A", "B")
        paeBA, _, _ = pae_block(fd, "B", "A")
        cp = np.array(fd["contact_probs"], dtype=float)
        cpAB = cp[np.ix_(tokA, tokB)]
        pm = pair_metrics(A, B, paeAB, paeBA)

        plddt_A = {a["resseq"]: a["b"] for a in A if a["atom"] == "CA"}
        plddt_B = {a["resseq"]: a["b"] for a in B if a["atom"] == "CA"}
        pA = np.array([plddt_A[r] for r in range(1, 1002)])
        pB = np.array([plddt_B[r] for r in range(1, 200)])
        atomA = np.array([a["b"] for a in A])
        atomB = np.array([a["b"] for a in B])

        # SASA
        xyz = np.array([a["xyz"] for a in atoms])
        rad = np.array([RADII.get(a["elem"], 1.70) for a in atoms])
        areas = sasa_shrake_rupley(xyz, rad)
        for k, a in enumerate(atoms):
            a["sasa"] = float(areas[k])
        loop = [a for a in A if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1]]
        loop_sasa = round(float(sum(a["sasa"] for a in loop)), 1)
        bx = np.array([a["xyz"] for a in B])
        ar_b = np.array([a["resseq"] for a in B])
        loop_xyz = np.array([a["xyz"] for a in loop])
        loop_min = float(np.linalg.norm(bx[:, None, :] - loop_xyz[None, :, :], axis=2).min())

        cat_min, cat_near = {}, {}
        for r in CAT_ASP:
            sel = [a for a in A if a["resseq"] == r and a["atom"] in ("CG", "OD1", "OD2")]
            best = None
            for a in sel:
                dd = np.linalg.norm(bx - a["xyz"], axis=1)
                k = int(dd.argmin())
                if best is None or dd[k] < best[0]:
                    best = (float(dd[k]), int(ar_b[k]))
            cat_min[f"D{r}"] = round(best[0], 2)
            cat_near[f"D{r}"] = best[1]
        for r in CAT_ARG + (565,):
            at_names = ("NH1", "NH2", "NE", "CZ") if r in CAT_ARG else None
            sel = [a for a in A if a["resseq"] == r and (a["atom"] in at_names if at_names else a["atom"] != "CA")]
            best = None
            for a in sel:
                dd = np.linalg.norm(bx - a["xyz"], axis=1)
                k = int(dd.argmin())
                if best is None or dd[k] < best[0]:
                    best = (float(dd[k]), int(ar_b[k]))
            key = f"R{r}"
            cat_min[key] = round(best[0], 2)
            cat_near[key] = best[1]

        r565_contact = any(x <= CONTACT_CUTOFF for x in
                           [float(np.linalg.norm(bx - a["xyz"], axis=1).min())
                            for a in A if a["resseq"] == 565])
        n_sig_atoms_loop = int((np.linalg.norm(bx[:, None, :] - loop_xyz[None, :, :], axis=2).min(axis=1) <= CONTACT_CUTOFF).sum())
        sig_res_loop = sorted(set(int(ar_b[k]) for k in
                                   np.where(np.linalg.norm(bx[:, None, :] - loop_xyz[None, :, :], axis=2).min(axis=1) <= CONTACT_CUTOFF)[0]))

        cross_med = round(float(np.median(paeAB)), 1)
        row = dict(
            model=i, seed=cfg["seed"], job_name=cfg["job"], n_atoms=len(atoms),
            iptm=conf["iptm"], ptm=conf["ptm"], ranking_score=conf["ranking_score"],
            has_clash=conf["has_clash"], fraction_disordered=conf["fraction_disordered"],
            chain_ptm_A=conf["chain_ptm"][0], chain_ptm_B=conf["chain_ptm"][1],
            chain_iptm_A=conf["chain_iptm"][0], chain_iptm_B=conf["chain_iptm"][1],
            chain_pair_iptm_A_to_B=conf["chain_pair_iptm"][0][1],
            chain_pair_iptm_B_to_A=conf["chain_pair_iptm"][1][0],
            chain_pair_pae_min_A_to_B_summary=conf["chain_pair_pae_min"][0][1],
            chain_pair_pae_min_B_to_A_summary=conf["chain_pair_pae_min"][1][0],
            pae_min_cross_A_to_B=pm["min_pae_AB"], pae_min_cross_B_to_A=pm["min_pae_BA"],
            pae_min_cross_min=min(pm["min_pae_AB"], pm["min_pae_BA"]),
            pae_cross_AB_median=cross_med,
            pae_cross_AB_frac_lt5=round(float((paeAB < 5).mean()), 4),
            pae_cross_AB_frac_lt10=round(float((paeAB < 10).mean()), 4),
            pae_cross_AB_frac_lt20=round(float((paeAB < 20).mean()), 4),
            pae_B_res_with_min_pae_lt8=int((paeBA.min(axis=1) < 8).sum()),
            pae_interface_mean=pm["interface_pae"]["mean"], pae_interface_median=pm["interface_pae"]["median"],
            pae_interface_min=pm["interface_pae"]["min"], pae_interface_max=pm["interface_pae"]["max"],
            plddt_A_ca_mean=round(float(pA.mean()), 2), plddt_B_ca_mean=round(float(pB.mean()), 2),
            plddt_A_atom_mean=round(float(atomA.mean()), 2), plddt_B_atom_mean=round(float(atomB.mean()), 2),
            plddt_B_ca_min=round(float(pB.min()), 1), plddt_B_ca_max=round(float(pB.max()), 1),
            plddt_B_frac_ge70=round(float((pB >= 70).mean()), 3),
            plddt_A_frac_ge90=round(float((pA >= 90).mean()), 3),
            plddt_B_interface_mean=round(float(np.mean([plddt_B[r] for r in pm["contactB"]])), 2) if pm["contactB"] else None,
            n_contact_A_4p5=pm["n_contact_A"], n_contact_B_4p5=pm["n_contact_B"],
            min_heavy_atom_A_B=pm["min_heavy"], min_backbone_A_B=pm["min_backbone"],
            n_atom_pairs_le_4p5=pm["n_atom_pairs_le_4p5"],
            n_residue_pairs_4p5=pm["n_residue_pairs"],
            n_polar_sidechain_3p5=pm["n_polar_sidechain"], n_salt_bridges_4p0=pm["n_salt_bridges"],
            n_backbone_hbond_3p5=pm["n_backbone_hbond"],
            n_heavy_pairs_lt_2p0=pm["n_heavy_pairs_lt_2p0"], n_heavy_pairs_lt_1p0=pm["n_heavy_pairs_lt_1p0"],
            contact_prob_max=round(float(cpAB.max()), 3),
            contact_prob_n_pairs_ge_0p5=int((cpAB >= 0.5).sum()),
            cat_seq_710_716="".join(AA3TO1.get({a["resseq"]: a["comp"] for a in A if a["atom"] == "CA"}[r], "X")
                                   for r in range(CAT_LOOP[0], CAT_LOOP[1] + 1)),
            cat_sasa_total_710_716=loop_sasa,
            cat_loop_to_sigma_min=round(loop_min, 2),
            cat_D712_min_to_sigma=cat_min["D712"], cat_D714_min_to_sigma=cat_min["D714"],
            cat_D716_min_to_sigma=cat_min["D716"], cat_R677_min_to_sigma=cat_min["R677"],
            cat_R936_min_to_sigma=cat_min["R936"], r278equiv_R565_to_sigma=cat_min["R565"],
            r565_in_contact=r565_contact,
            n_sigma_atoms_within_4p5_of_cat_loop=n_sig_atoms_loop,
            sigma_res_within_4p5_of_cat_loop=json.dumps(sig_res_loop),
        )
        rows.append(row)
        details.append(dict(
            contacts_A=pm["contactA"], contacts_B=pm["contactB"],
            pair_list=pm["pairs"], resmin_A={str(k): round(v, 2) for k, v in pm["resmin_A"].items()},
            resmin_B={str(k): round(v, 2) for k, v in pm["resmin_B"].items()},
            pae_B_min_per_res=[round(float(v), 1) for v in paeBA.min(axis=1)],
            pae_A_min_per_res=[round(float(v), 1) for v in paeAB.min(axis=1)],
            plddt_A=[round(float(v), 1) for v in pA], plddt_B=[round(float(v), 1) for v in pB],
            cat_near=cat_near, loop_sasa=loop_sasa,
        ))
        atoms_all.append(atoms)

    # ---- cross-model consistency / core
    coreA = [r for r in range(1, 1002) if sum(1 for d in details if r in set(d["contacts_A"])) == 5]
    coreB = [r for r in range(1, 200) if sum(1 for d in details if r in set(d["contacts_B"])) == 5]
    unionA = sorted({r for d in details for r in d["contacts_A"]})
    unionB = sorted({r for d in details for r in d["contacts_B"]})

    # ---- cross-model RMSD
    ca = [{(a["chain"], a["resseq"]): a["xyz"] for a in ats if a["atom"] == "CA"} for ats in atoms_all]
    orders = {
        "complex_1200CA": [("A", r) for r in range(1, 1002)] + [("B", r) for r in range(1, 200)],
        "chain_A_1001CA": [("A", r) for r in range(1, 1002)],
        "chain_B_199CA": [("B", r) for r in range(1, 200)],
        "core_interface_A": [("A", r) for r in coreA],
        "core_interface_B": [("B", r) for r in coreB],
    }
    rmsd = {}
    for name, order in orders.items():
        if not order:
            continue
        M = np.zeros((5, 5))
        for i in range(5):
            for j in range(5):
                P = np.array([ca[i][k] for k in order])
                Q = np.array([ca[j][k] for k in order])
                M[i, j] = kabsch_rmsd(P, Q)
        iu = np.triu_indices(5, 1)
        rmsd[name] = dict(min=round(float(M[iu].min()), 3), max=round(float(M[iu].max()), 3),
                          mean=round(float(M[iu].mean()), 3), n_ca=len(order),
                          max_pair=[int(np.unravel_index(np.argmax(M), M.shape)[0]),
                                    int(np.unravel_index(np.argmax(M), M.shape)[1])],
                          matrix=[[round(float(v), 3) for v in row] for row in M])
    return rows, details, dict(coreA=coreA, coreB=coreB, unionA=unionA, unionB=unionB), rmsd


# --------------------------------------------------------------------------- five-body holoenzyme
PAIR_KEYS = [("A", "B"), ("A", "C"), ("A", "D"), ("A", "E"), ("B", "C"), ("B", "D"),
             ("B", "E"), ("C", "D"), ("C", "E"), ("D", "E")]


def analyse_fivebody(root):
    cfg = FIVEBODY
    rows, details, atoms_all = [], [], []
    for i in range(5):
        conf = json.load(open(os.path.join(root, f"{cfg['prefix']}_summary_confidences_{i}.json")))
        fd = json.load(open(os.path.join(root, f"{cfg['prefix']}_full_data_{i}.json")))
        atoms = parse_cif(os.path.join(root, f"{cfg['prefix']}_model_{i}.cif"))
        ch = {c: chain_atoms(atoms, c) for c in cfg["chains"]}
        for c in cfg["chains"]:
            assert len({a["resseq"] for a in ch[c]}) == cfg["n_res"][c], (c, len({a["resseq"] for a in ch[c]}))

        # PAE blocks (rows chain X, cols chain Y)
        pae_cache = {}
        tch = np.array(fd["token_chain_ids"])
        tok = {c: np.where(tch == c)[0] for c in cfg["chains"]}
        pae_full = np.array(fd["pae"], dtype=float)
        for x in cfg["chains"]:
            for y in cfg["chains"]:
                if x != y:
                    pae_cache[(x, y)] = pae_full[np.ix_(tok[x], tok[y])]

        pm, detail_pairs = {}, {}
        for x, y in PAIR_KEYS:
            p = pair_metrics(ch[x], ch[y], pae_cache[(x, y)], pae_cache[(y, x)])
            pm[(x, y)] = p
            detail_pairs[f"{x}-{y}"] = dict(
                n_contact_x=p["n_contact_A"], n_contact_y=p["n_contact_B"],
                contacts_x=p["contactA"], contacts_y=p["contactB"],
                min_heavy=p["min_heavy"], min_backbone=p["min_backbone"],
                n_residue_pairs=p["n_residue_pairs"], n_atom_pairs_le_4p5=p["n_atom_pairs_le_4p5"],
                n_polar_sidechain=p["n_polar_sidechain"], n_salt_bridges=p["n_salt_bridges"],
                n_backbone_hbond=p["n_backbone_hbond"],
                interface_pae=p["interface_pae"],
                n_heavy_pairs_lt_2p0=p["n_heavy_pairs_lt_2p0"],
                n_heavy_pairs_lt_1p0=p["n_heavy_pairs_lt_1p0"],
                pae_min_xy=p["min_pae_AB"], pae_min_yx=p["min_pae_BA"],
            )

        # pLDDT per chain
        plddt = {}
        for c in cfg["chains"]:
            vals = np.array([a["b"] for a in ch[c]])
            ca_vals = np.array([a["b"] for a in ch[c] if a["atom"] == "CA"])
            plddt[c] = dict(atom_mean=round(float(vals.mean()), 2), atom_min=round(float(vals.min()), 1),
                            atom_max=round(float(vals.max()), 1), n_atoms=int(len(vals)),
                            ca_mean=None if len(ca_vals) == 0 else round(float(ca_vals.mean()), 2),
                            n_ca=int(len(ca_vals)))

        # sequence readback from CIF
        def seq_of(c, key_atom):
            out = {}
            for a in ch[c]:
                if a["atom"] == key_atom:
                    out[a["resseq"]] = NUC1.get(a["comp"], "?")
            return "".join(out[k] for k in sorted(out))
        seqC, seqD, seqE = seq_of("C", "C1'"), seq_of("D", "C1'"), seq_of("E", "C1'")

        # catalytic geometry: loop 710-716 and catalytic atoms -> RNA (E) / DNA (C, D)
        loop = [a for a in ch["A"] if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1]]
        loop_xyz = np.array([a["xyz"] for a in loop])
        loop_to = {}
        for c in ("B", "C", "D", "E"):
            Y = np.array([a["xyz"] for a in ch[c]])
            loop_to[c] = round(float(np.linalg.norm(loop_xyz[:, None, :] - Y[None, :, :], axis=2).min()), 2)
        cat_to_E = {}
        for r in CAT_ASP:
            sel = [a for a in ch["A"] if a["resseq"] == r and a["atom"] in ("CG", "OD1", "OD2")]
            cat_to_E[f"D{r}"] = round(min_dist(np.array([a["xyz"] for a in sel]),
                                               np.array([a["xyz"] for a in ch["E"]])), 2)
        for r in CAT_ARG:
            sel = [a for a in ch["A"] if a["resseq"] == r and a["atom"] in ("NH1", "NH2", "NE", "CZ")]
            cat_to_E[f"R{r}"] = round(min_dist(np.array([a["xyz"] for a in sel]),
                                               np.array([a["xyz"] for a in ch["E"]])), 2)
        # RNA per-residue pLDDT (atom mean)
        e_plddt = {}
        for r in range(1, 5):
            v = [a["b"] for a in ch["E"] if a["resseq"] == r]
            e_plddt[r] = round(float(np.mean(v)), 1)

        # base pairing of the C-D duplex: residue pairs with >=2 N/O contacts <= 3.5 A
        Cn = [a for a in ch["C"] if a["elem"] in ("N", "O")]
        Dn = [a for a in ch["D"] if a["elem"] in ("N", "O")]
        Dm = np.linalg.norm(np.array([a["xyz"] for a in Cn])[:, None, :] -
                            np.array([a["xyz"] for a in Dn])[None, :, :], axis=2)
        bp = Counter()
        for a_i, b_i in np.argwhere(Dm <= 3.5):
            bp[(Cn[a_i]["resseq"], Dn[b_i]["resseq"])] += 1
        n_wc = sum(1 for v in bp.values() if v >= 2)

        row = dict(
            model=i, seed=cfg["seed"], job_name=cfg["job"], n_atoms=len(atoms),
            iptm=conf["iptm"], ptm=conf["ptm"], ranking_score=conf["ranking_score"],
            has_clash=conf["has_clash"], fraction_disordered=conf["fraction_disordered"],
            chain_ptm_A=conf["chain_ptm"][0], chain_ptm_B=conf["chain_ptm"][1],
            chain_ptm_C=conf["chain_ptm"][2], chain_ptm_D=conf["chain_ptm"][3],
            chain_ptm_E=conf["chain_ptm"][4],
            chain_iptm_A=conf["chain_iptm"][0], chain_iptm_B=conf["chain_iptm"][1],
            chain_iptm_C=conf["chain_iptm"][2], chain_iptm_D=conf["chain_iptm"][3],
            chain_iptm_E=conf["chain_iptm"][4],
            chain_ptm=",".join(str(v) for v in conf["chain_ptm"]),
            chain_iptm=",".join(str(v) for v in conf["chain_iptm"]),
            pair_iptm_AC=conf["chain_pair_iptm"][0][2], pair_iptm_AD=conf["chain_pair_iptm"][0][3],
            pair_iptm_AE=conf["chain_pair_iptm"][0][4], pair_iptm_AB=conf["chain_pair_iptm"][0][1],
            pair_iptm_BC=conf["chain_pair_iptm"][1][2], pair_iptm_BD=conf["chain_pair_iptm"][1][3],
            pair_iptm_BE=conf["chain_pair_iptm"][1][4], pair_iptm_CD=conf["chain_pair_iptm"][2][3],
            pair_iptm_CE=conf["chain_pair_iptm"][2][4], pair_iptm_DE=conf["chain_pair_iptm"][3][4],
            summary_pae_min_AB=conf["chain_pair_pae_min"][0][1], summary_pae_min_BA=conf["chain_pair_pae_min"][1][0],
            summary_pae_min_AE=conf["chain_pair_pae_min"][0][4], summary_pae_min_EA=conf["chain_pair_pae_min"][4][0],
            summary_pae_min_BC=conf["chain_pair_pae_min"][1][2], summary_pae_min_CB=conf["chain_pair_pae_min"][2][1],
            summary_pae_min_BD=conf["chain_pair_pae_min"][1][3], summary_pae_min_DB=conf["chain_pair_pae_min"][3][1],
            summary_pae_min_CD=conf["chain_pair_pae_min"][2][3], summary_pae_min_DC=conf["chain_pair_pae_min"][3][2],
            raw_pae_min_AB=pm[("A", "B")]["min_pae_AB"], raw_pae_min_BA=pm[("A", "B")]["min_pae_BA"],
            raw_pae_min_AE=pm[("A", "E")]["min_pae_AB"], raw_pae_min_EA=pm[("A", "E")]["min_pae_BA"],
            raw_pae_min_BC=pm[("B", "C")]["min_pae_AB"], raw_pae_min_CB=pm[("B", "C")]["min_pae_BA"],
            raw_pae_min_BD=pm[("B", "D")]["min_pae_AB"], raw_pae_min_DB=pm[("B", "D")]["min_pae_BA"],
            raw_pae_min_CD=pm[("C", "D")]["min_pae_AB"], raw_pae_min_DC=pm[("C", "D")]["min_pae_BA"],
            raw_pae_min_AC=pm[("A", "C")]["min_pae_AB"], raw_pae_min_AD=pm[("A", "D")]["min_pae_AB"],
            raw_pae_min_BE=pm[("B", "E")]["min_pae_AB"], raw_pae_min_CE=pm[("C", "E")]["min_pae_AB"],
            raw_pae_min_DE=pm[("D", "E")]["min_pae_AB"],
            min_heavy_AB=pm[("A", "B")]["min_heavy"], min_heavy_AE=pm[("A", "E")]["min_heavy"],
            min_heavy_AC=pm[("A", "C")]["min_heavy"], min_heavy_AD=pm[("A", "D")]["min_heavy"],
            min_heavy_BC=pm[("B", "C")]["min_heavy"], min_heavy_BD=pm[("B", "D")]["min_heavy"],
            min_heavy_BE=pm[("B", "E")]["min_heavy"], min_heavy_CD=pm[("C", "D")]["min_heavy"],
            min_heavy_CE=pm[("C", "E")]["min_heavy"], min_heavy_DE=pm[("D", "E")]["min_heavy"],
            clash_lt2_AB=pm[("A", "B")]["n_heavy_pairs_lt_2p0"], clash_lt2_AE=pm[("A", "E")]["n_heavy_pairs_lt_2p0"],
            clash_lt2_AC=pm[("A", "C")]["n_heavy_pairs_lt_2p0"], clash_lt2_AD=pm[("A", "D")]["n_heavy_pairs_lt_2p0"],
            clash_lt2_BC=pm[("B", "C")]["n_heavy_pairs_lt_2p0"], clash_lt2_BD=pm[("B", "D")]["n_heavy_pairs_lt_2p0"],
            clash_lt2_CD=pm[("C", "D")]["n_heavy_pairs_lt_2p0"], clash_lt2_CE=pm[("C", "E")]["n_heavy_pairs_lt_2p0"],
            clash_lt2_DE=pm[("D", "E")]["n_heavy_pairs_lt_2p0"],
            nres_contacts_AB=pm[("A", "B")]["n_residue_pairs"], nres_contacts_AE=pm[("A", "E")]["n_residue_pairs"],
            nres_contacts_AC=pm[("A", "C")]["n_residue_pairs"], nres_contacts_AD=pm[("A", "D")]["n_residue_pairs"],
            nres_contacts_BC=pm[("B", "C")]["n_residue_pairs"], nres_contacts_BD=pm[("B", "D")]["n_residue_pairs"],
            nres_contacts_CE=pm[("C", "E")]["n_residue_pairs"], nres_contacts_DE=pm[("D", "E")]["n_residue_pairs"],
            n_contact_res_AB_A=pm[("A", "B")]["n_contact_A"], n_contact_res_AB_B=pm[("A", "B")]["n_contact_B"],
            n_contact_res_AE_A=pm[("A", "E")]["n_contact_A"], n_contact_res_AE_E=pm[("A", "E")]["n_contact_B"],
            n_contact_res_AC_A=pm[("A", "C")]["n_contact_A"], n_contact_res_AC_C=pm[("A", "C")]["n_contact_B"],
            n_contact_res_AD_A=pm[("A", "D")]["n_contact_A"], n_contact_res_AD_D=pm[("A", "D")]["n_contact_B"],
            n_contact_res_BC_B=pm[("B", "C")]["n_contact_A"], n_contact_res_BC_C=pm[("B", "C")]["n_contact_B"],
            n_contact_res_BD_B=pm[("B", "D")]["n_contact_A"], n_contact_res_BD_D=pm[("B", "D")]["n_contact_B"],
            plddt_A_ca_mean=plddt["A"]["ca_mean"], plddt_B_ca_mean=plddt["B"]["ca_mean"],
            plddt_A_atom_mean=plddt["A"]["atom_mean"], plddt_B_atom_mean=plddt["B"]["atom_mean"],
            plddt_C_atom_mean=plddt["C"]["atom_mean"], plddt_D_atom_mean=plddt["D"]["atom_mean"],
            plddt_E_atom_mean=plddt["E"]["atom_mean"],
            plddt_E_res1=e_plddt[1], plddt_E_res2=e_plddt[2], plddt_E_res3=e_plddt[3], plddt_E_res4=e_plddt[4],
            loop_to_B=loop_to["B"], loop_to_C=loop_to["C"], loop_to_D=loop_to["D"], loop_to_E=loop_to["E"],
            cat_D712_to_RNA=cat_to_E["D712"], cat_D714_to_RNA=cat_to_E["D714"],
            cat_D716_to_RNA=cat_to_E["D716"], cat_R677_to_RNA=cat_to_E["R677"],
            cat_R936_to_RNA=cat_to_E["R936"],
            n_wc_basepairs_CD=n_wc, seq_C=seqC, seq_D=seqD, seq_E=seqE,
            RNA_residues_contacting_A=json.dumps(sorted({rb for (ra, rb) in
                [(p["resA"], p["resB"]) for p in pm[("A", "E")]["pairs"]]})),
            A_residues_contacting_RNA=json.dumps(sorted({ra for (ra, rb) in
                [(p["resA"], p["resB"]) for p in pm[("A", "E")]["pairs"]]})),
        )
        rows.append(row)
        details.append(dict(
            plddt=plddt, e_plddt_res=e_plddt,
            pair_metrics=detail_pairs,
            pair_iptm=np.round(np.array(conf["chain_pair_iptm"], dtype=float), 3).tolist(),
            pair_pae_min_summary=np.round(np.array(conf["chain_pair_pae_min"], dtype=float), 2).tolist(),
            loop_to=loop_to, cat_to_E=cat_to_E,
            plddt_A=[round(a["b"], 1) for a in ch["A"] if a["atom"] == "CA"],
            plddt_B=[round(a["b"], 1) for a in ch["B"] if a["atom"] == "CA"],
        ))
        atoms_all.append(atoms)

    # ---- cross-model RMSD for the 5-body
    def ca_map(ats):
        out = {}
        for a in ats:
            key = "CA" if a["chain"] in ("A", "B") else "C1'"
            if a["atom"] == key:
                out[(a["chain"], a["resseq"])] = a["xyz"]
        return out
    ca = [ca_map(ats) for ats in atoms_all]
    # chain B plddt correlation with the real complex is not needed here
    orders = {
        "complex_1304CA": [("A", r) for r in range(1, 1002)] + [("B", r) for r in range(1, 200)] +
                          [("C", r) for r in range(1, 51)] + [("D", r) for r in range(1, 51)] +
                          [("E", r) for r in range(1, 5)],
        "chain_A_1001CA": [("A", r) for r in range(1, 1002)],
        "chain_B_199CA": [("B", r) for r in range(1, 200)],
        "duplex_CD_100C1": [("C", r) for r in range(1, 51)] + [("D", r) for r in range(1, 51)],
        "RNA_E_4C1": [("E", r) for r in range(1, 5)],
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
        rmsd[name] = dict(min=round(float(M[iu].min()), 3), max=round(float(M[iu].max()), 3),
                          mean=round(float(M[iu].mean()), 3), n=len(order),
                          max_pair=[int(np.unravel_index(np.argmax(M), M.shape)[0]),
                                    int(np.unravel_index(np.argmax(M), M.shape)[1])],
                          matrix=[[round(float(v), 3) for v in row] for row in M])
    return rows, details, rmsd


# --------------------------------------------------------------------------- main
def rng(rows, key):
    vals = [r[key] for r in rows if r.get(key) is not None]
    return [min(vals), max(vals)] if vals else None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_table(rows, outdir, stem):
    cols = list(rows[0].keys())
    with open(os.path.join(outdir, f"{stem}_table.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(cols)
        for r in rows:
            wr.writerow([r[c] for c in cols])
    return cols


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scrambled-root", default=DEFAULT_SCRAMBLED_ROOT)
    ap.add_argument("--fivebody-root", default=DEFAULT_FIVEBODY_ROOT)
    ap.add_argument("--real-root", default=DEFAULT_REAL_ROOT)
    ap.add_argument("--outdir", default=os.path.join(PKG, "results"))
    ap.add_argument("--inputs-dir", default=os.path.join(PKG, "inputs"))
    ap.add_argument("--afdb-pdb", default=DEFAULT_AFDB_PDB)
    args = ap.parse_args()
    outdir = os.path.abspath(args.outdir)
    os.makedirs(outdir, exist_ok=True)

    # ---- job-request checks against inputs/
    job_sc, jr_sc, seqs_sc = check_job_request(args.scrambled_root, SCRAMBLED, args.inputs_dir)
    job_fb, jr_fb, seqs_fb = check_job_request(args.fivebody_root, FIVEBODY, args.inputs_dir)
    assert all(job_sc[k] for k in ("seed_match", "name_match", "sequences_match")), job_sc
    assert all(job_fb[k] for k in ("seed_match", "name_match", "sequences_match")), job_fb

    # ---- sequence checks: scrambled composition identical, 5-body chains equal to real complex
    real_jr = json.load(open(os.path.join(args.real_root, "fold_minirnap269_sigma_job_request.json")))[0]
    real_seqs = [list(s.values())[0]["sequence"] for s in real_jr["sequences"]]
    comp_identical = Counter(seqs_sc[1]) == Counter(real_seqs[1])
    ident = sum(a == b for a, b in zip(seqs_sc[1], real_seqs[1])) / len(real_seqs[1])
    seq_checks = dict(
        scrambled_sigma_length=len(seqs_sc[1]), real_sigma_length=len(real_seqs[1]),
        scrambled_vs_real_composition_identical=bool(comp_identical),
        scrambled_vs_real_sequence_identity=round(float(ident), 4),
        scrambled_sigma_first_residue=seqs_sc[1][0], real_sigma_first_residue=real_seqs[1][0],
        scrambled_A_equals_real_miniRNAP=seqs_sc[0] == real_seqs[0],
        fivebody_A_equals_real_miniRNAP=seqs_fb[0] == real_seqs[0],
        fivebody_B_equals_real_sigma=seqs_fb[1] == real_seqs[1],
        fivebody_DNA_C=seqs_fb[2], fivebody_DNA_D=seqs_fb[3], fivebody_RNA_E=seqs_fb[4],
        fivebody_DNA_motif_position_C="11-35 (GAAC + 16 nt + GTGTC)"
        if seqs_fb[2][10:35] == "GAACCTTTGTCTCTCCGCCGGTGTC" else None,
    )
    assert comp_identical, "scrambled sigma composition must equal the real sigma"
    assert seq_checks["scrambled_A_equals_real_miniRNAP"] and seq_checks["fivebody_B_equals_real_sigma"]

    # ---- unbound AFDB loop SASA reference (for the scrambled control context)
    afdb_ref = None
    if os.path.exists(args.afdb_pdb):
        mono = parse_pdb(args.afdb_pdb)
        mx = np.array([a["xyz"] for a in mono])
        mr = np.array([RADII.get(a["elem"], 1.70) for a in mono])
        ma = sasa_shrake_rupley(mx, mr)
        afdb_ref = round(float(sum(ma[k] for k, a in enumerate(mono)
                                   if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1])), 1)

    # ---- scrambled
    rows_s, det_s, core_s, rmsd_s = analyse_scrambled(args.scrambled_root, afdb_ref)
    tmpl_s = template_hits(args.scrambled_root, SCRAMBLED["prefix"], SCRAMBLED["n_res"])
    write_table(rows_s, outdir, "af3_scrambled")
    # ---- five-body
    rows_f, det_f, rmsd_f = analyse_fivebody(args.fivebody_root)
    tmpl_f = template_hits(args.fivebody_root, FIVEBODY["prefix"], FIVEBODY["n_res"])
    write_table(rows_f, outdir, "af3_5body")

    # ---- comparison to the real v1.0.0 complex (read the saved results)
    real_table = json.load(open(os.path.join(outdir, "af3_5model_table.json")))
    real_rows = real_table["models"]
    real_sum = json.load(open(os.path.join(outdir, "af3_summary.json")))
    coreA_real = set(real_sum["interface"]["core_A_5of5"])
    coreB_real = set(real_sum["interface"]["core_B_5of5"])
    overlap = {f"model{m}": dict(
        scrambled_contactA_in_real_core=len(set(det_s[m]["contacts_A"]) & coreA_real),
        scrambled_contactB_in_real_core=len(set(det_s[m]["contacts_B"]) & coreB_real),
    ) for m in range(5)}

    scrambled_summary = dict(
        job=dict(name=SCRAMBLED["job"], seed=SCRAMBLED["seed"], n_models=5,
                 n_res_A=1001, n_res_B=199, total_residues=1200, job_request_check=job_sc,
                 design="sequence-scrambled sigma (M1 fixed; composition 100 % identical to OGG51547.1; identity 7.0 %)"),
        per_model_ranges={
            "iptm": rng(rows_s, "iptm"), "ptm": rng(rows_s, "ptm"),
            "chain_ptm_A": rng(rows_s, "chain_ptm_A"), "chain_ptm_B": rng(rows_s, "chain_ptm_B"),
            "pae_min_cross_B_to_A": rng(rows_s, "pae_min_cross_B_to_A"),
            "pae_min_cross_A_to_B": rng(rows_s, "pae_min_cross_A_to_B"),
            "pae_cross_AB_median": rng(rows_s, "pae_cross_AB_median"),
            "pae_cross_AB_frac_lt5": rng(rows_s, "pae_cross_AB_frac_lt5"),
            "pae_cross_AB_frac_lt10": rng(rows_s, "pae_cross_AB_frac_lt10"),
            "pae_interface_mean": rng(rows_s, "pae_interface_mean"),
            "plddt_A_ca_mean": rng(rows_s, "plddt_A_ca_mean"),
            "plddt_B_ca_mean": rng(rows_s, "plddt_B_ca_mean"),
            "plddt_B_atom_mean": rng(rows_s, "plddt_B_atom_mean"),
            "n_contact_A_4p5": rng(rows_s, "n_contact_A_4p5"),
            "n_contact_B_4p5": rng(rows_s, "n_contact_B_4p5"),
            "n_residue_pairs_4p5": rng(rows_s, "n_residue_pairs_4p5"),
            "n_salt_bridges_4p0": rng(rows_s, "n_salt_bridges_4p0"),
            "n_polar_sidechain_3p5": rng(rows_s, "n_polar_sidechain_3p5"),
            "min_heavy_atom_A_B": rng(rows_s, "min_heavy_atom_A_B"),
            "min_backbone_A_B": rng(rows_s, "min_backbone_A_B"),
            "n_heavy_pairs_lt_2p0": rng(rows_s, "n_heavy_pairs_lt_2p0"),
            "cat_loop_to_sigma_min": rng(rows_s, "cat_loop_to_sigma_min"),
            "cat_D712_min_to_sigma": rng(rows_s, "cat_D712_min_to_sigma"),
            "cat_D714_min_to_sigma": rng(rows_s, "cat_D714_min_to_sigma"),
            "cat_D716_min_to_sigma": rng(rows_s, "cat_D716_min_to_sigma"),
            "cat_R677_min_to_sigma": rng(rows_s, "cat_R677_min_to_sigma"),
            "r278equiv_R565_to_sigma": rng(rows_s, "r278equiv_R565_to_sigma"),
            "cat_sasa_total_710_716": rng(rows_s, "cat_sasa_total_710_716"),
            "contact_prob_max": rng(rows_s, "contact_prob_max"),
        },
        r565_in_contact_models=[m for m, r in enumerate(rows_s) if r["r565_in_contact"]],
        r565_contact_count=sum(1 for r in rows_s if r["r565_in_contact"]),
        core_A_5of5_count=len(core_s["coreA"]), core_B_5of5_count=len(core_s["coreB"]),
        core_A_5of5=core_s["coreA"], core_B_5of5=core_s["coreB"],
        union_A_count=len(core_s["unionA"]), union_B_count=len(core_s["unionB"]),
        overlap_with_real_5of5_core=overlap,
        cross_model_rmsd=rmsd_s,
        template_hits=tmpl_s,
        loop_sasa_unbound_AFDB=afdb_ref,
        per_model_details=[
            dict(model=m, contacts_A=det_s[m]["contacts_A"], contacts_B=det_s[m]["contacts_B"],
                 n_pairs=len(det_s[m]["pair_list"]),
                 pae_B_min_per_res=det_s[m]["pae_B_min_per_res"],
                 plddt_B=det_s[m]["plddt_B"], cat_near=det_s[m]["cat_near"])
            for m in range(5)],
        notes=[
            "Negative control: the scrambled sigma is sequence-scrambled (M1 fixed; amino-acid composition 100 % identical "
            "to OGG51547.1; sequence identity 7.0 %). It unfolds (sigma pLDDT atom mean 28.2-29.6; CA mean ~31-33) and "
            "is NOT a folded non-paired ECF sigma control.",
            "Same metric definitions as scripts/01_analyze_af3_5models.py.",
            "Five models from one seed (269009) are not independent biological replicates.",
        ],
    )
    summary_5body = dict(
        job=dict(name=FIVEBODY["job"], seed=FIVEBODY["seed"], n_models=5,
                 chains=dict(A="mini-RNAP 1,001 aa", B="ECF sigma OGG51547.1 199 aa",
                             C="DNA 50 nt (promoter strand)", D="DNA 50 nt (complement)",
                             E="RNA CAUA 4 nt"),
                 total_residues=1304, job_request_check=job_fb),
        per_model_ranges={
            "iptm": rng(rows_f, "iptm"), "ptm": rng(rows_f, "ptm"),
            "ranking_score": rng(rows_f, "ranking_score"),
            "chain_ptm_A": rng(rows_f, "chain_ptm_A"), "chain_ptm_B": rng(rows_f, "chain_ptm_B"),
            "pair_iptm_AB": rng(rows_f, "pair_iptm_AB"), "pair_iptm_AE": rng(rows_f, "pair_iptm_AE"),
            "pair_iptm_BC": rng(rows_f, "pair_iptm_BC"), "pair_iptm_BD": rng(rows_f, "pair_iptm_BD"),
            "pair_iptm_CD": rng(rows_f, "pair_iptm_CD"),
            "summary_pae_min_AE": rng(rows_f, "summary_pae_min_AE"),
            "summary_pae_min_EA": rng(rows_f, "summary_pae_min_EA"),
            "raw_pae_min_AE": rng(rows_f, "raw_pae_min_AE"), "raw_pae_min_EA": rng(rows_f, "raw_pae_min_EA"),
            "raw_pae_min_AB": rng(rows_f, "raw_pae_min_AB"), "raw_pae_min_BA": rng(rows_f, "raw_pae_min_BA"),
            "raw_pae_min_BC": rng(rows_f, "raw_pae_min_BC"), "raw_pae_min_BD": rng(rows_f, "raw_pae_min_BD"),
            "raw_pae_min_CD": rng(rows_f, "raw_pae_min_CD"),
            "plddt_A_ca_mean": rng(rows_f, "plddt_A_ca_mean"), "plddt_B_ca_mean": rng(rows_f, "plddt_B_ca_mean"),
            "plddt_A_atom_mean": rng(rows_f, "plddt_A_atom_mean"),
            "plddt_B_atom_mean": rng(rows_f, "plddt_B_atom_mean"),
            "plddt_C_atom_mean": rng(rows_f, "plddt_C_atom_mean"),
            "plddt_D_atom_mean": rng(rows_f, "plddt_D_atom_mean"),
            "plddt_E_atom_mean": rng(rows_f, "plddt_E_atom_mean"),
            "min_heavy_AB": rng(rows_f, "min_heavy_AB"), "min_heavy_AE": rng(rows_f, "min_heavy_AE"),
            "min_heavy_AC": rng(rows_f, "min_heavy_AC"), "min_heavy_AD": rng(rows_f, "min_heavy_AD"),
            "min_heavy_BC": rng(rows_f, "min_heavy_BC"), "min_heavy_BD": rng(rows_f, "min_heavy_BD"),
            "min_heavy_CD": rng(rows_f, "min_heavy_CD"), "min_heavy_CE": rng(rows_f, "min_heavy_CE"),
            "min_heavy_DE": rng(rows_f, "min_heavy_DE"),
            "clash_lt2_AB": rng(rows_f, "clash_lt2_AB"), "clash_lt2_AE": rng(rows_f, "clash_lt2_AE"),
            "clash_lt2_AC": rng(rows_f, "clash_lt2_AC"), "clash_lt2_AD": rng(rows_f, "clash_lt2_AD"),
            "clash_lt2_BC": rng(rows_f, "clash_lt2_BC"), "clash_lt2_BD": rng(rows_f, "clash_lt2_BD"),
            "clash_lt2_CD": rng(rows_f, "clash_lt2_CD"), "clash_lt2_CE": rng(rows_f, "clash_lt2_CE"),
            "clash_lt2_DE": rng(rows_f, "clash_lt2_DE"),
            "nres_contacts_AB": rng(rows_f, "nres_contacts_AB"), "nres_contacts_AE": rng(rows_f, "nres_contacts_AE"),
            "nres_contacts_AC": rng(rows_f, "nres_contacts_AC"), "nres_contacts_AD": rng(rows_f, "nres_contacts_AD"),
            "nres_contacts_BC": rng(rows_f, "nres_contacts_BC"), "nres_contacts_BD": rng(rows_f, "nres_contacts_BD"),
            "loop_to_E": rng(rows_f, "loop_to_E"), "loop_to_C": rng(rows_f, "loop_to_C"),
            "loop_to_D": rng(rows_f, "loop_to_D"),
            "cat_D712_to_RNA": rng(rows_f, "cat_D712_to_RNA"), "cat_D714_to_RNA": rng(rows_f, "cat_D714_to_RNA"),
            "cat_D716_to_RNA": rng(rows_f, "cat_D716_to_RNA"), "cat_R677_to_RNA": rng(rows_f, "cat_R677_to_RNA"),
            "cat_R936_to_RNA": rng(rows_f, "cat_R936_to_RNA"),
            "n_wc_basepairs_CD": rng(rows_f, "n_wc_basepairs_CD"),
        },
        cross_model_rmsd=rmsd_f,
        template_hits=tmpl_f,
        per_model_details=[
            dict(model=m, pair_iptm=det_f[m]["pair_iptm"], pair_pae_min_summary=det_f[m]["pair_pae_min_summary"],
                 plddt=det_f[m]["plddt"], e_plddt_res=det_f[m]["e_plddt_res"],
                 loop_to=det_f[m]["loop_to"], cat_to_E=det_f[m]["cat_to_E"],
                 pair_metrics={k: {kk: vv for kk, vv in v.items() if kk not in ("contacts_x", "contacts_y")}
                               for k, v in det_f[m]["pair_metrics"].items()},
                 contacts={k: dict(x=v["contacts_x"], y=v["contacts_y"])
                           for k, v in det_f[m]["pair_metrics"].items()})
            for m in range(5)],
        notes=[
            "Five-body: A mini-RNAP, B ECF sigma OGG51547.1, C/D 50-bp promoter duplex (GAAC-N16-GTGTC at C 11-35), E RNA CAUA.",
            "has_clash = 0.0 in every AF3 summary_confidences JSON, yet inter-chain heavy-atom pairs < 2.0 A exist "
            "(see min_heavy_* / clash_lt2_*): the AF3 has_clash flag did not capture these steric overlaps.",
            "Five models from one seed (269003) are not independent biological replicates.",
        ],
    )

    with open(os.path.join(outdir, "af3_scrambled_table.json"), "w") as fh:
        json.dump(dict(job=scrambled_summary["job"], models=rows_s, details=det_s, summary=scrambled_summary), fh,
                  indent=1, ensure_ascii=False)
    with open(os.path.join(outdir, "af3_scrambled_summary.json"), "w") as fh:
        json.dump(scrambled_summary, fh, indent=1, ensure_ascii=False)
    with open(os.path.join(outdir, "af3_5body_table.json"), "w") as fh:
        json.dump(dict(job=summary_5body["job"], models=rows_f, details=det_f, summary=summary_5body), fh,
                  indent=1, ensure_ascii=False)
    with open(os.path.join(outdir, "af3_5body_summary.json"), "w") as fh:
        json.dump(summary_5body, fh, indent=1, ensure_ascii=False)

    # ---- headline verified numbers (v1.1.0)
    # ---- same loop-to-sigma metric on the real v1.0.0 complex (for an apples-to-apples comparison)
    real_loop = []
    real_atom_plddt_B = []
    real_atom_plddt_A = []
    for i in range(5):
        at = parse_cif(os.path.join(args.real_root, f"fold_minirnap269_sigma_model_{i}.cif"))
        A_ = chain_atoms(at, "A")
        B_ = chain_atoms(at, "B")
        lx = np.array([a["xyz"] for a in A_ if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1]])
        bx = np.array([a["xyz"] for a in B_])
        real_loop.append(round(float(np.linalg.norm(lx[:, None, :] - bx[None, :, :], axis=2).min()), 2))
        real_atom_plddt_B.append(round(float(np.mean([a["b"] for a in B_])), 2))
        real_atom_plddt_A.append(round(float(np.mean([a["b"] for a in A_])), 2))

    real_hl = dict(
        iptm=rng(real_rows, "iptm"), ptm=rng(real_rows, "ptm"),
        pae_min_cross_B_to_A=rng(real_rows, "pae_min_cross_B_to_A"),
        plddt_B_ca_mean=rng(real_rows, "plddt_B_ca_mean"),
        chain_ptm_B=rng(real_rows, "chain_ptm_B"),
        n_contact_A=rng(real_rows, "n_contact_A_4p5"), n_contact_B=rng(real_rows, "n_contact_B_4p5"),
        n_residue_pairs=rng(real_rows, "n_residue_pairs_4p5"),
        n_salt_bridges=rng(real_rows, "n_salt_bridges_4p0"),
        contact_prob_max=rng(real_rows, "contact_prob_max"),
        contact_prob_n_pairs_ge_0p5=rng(real_rows, "contact_prob_n_pairs_ge_0p5"),
        loop_to_sigma_min=[min(real_loop), max(real_loop)],
        loop_to_sigma_min_per_model=real_loop,
        plddt_B_atom_mean=[min(real_atom_plddt_B), max(real_atom_plddt_B)],
        plddt_A_atom_mean=[min(real_atom_plddt_A), max(real_atom_plddt_A)],
        plddt_B_atom_mean_per_model=real_atom_plddt_B,
        plddt_A_atom_mean_per_model=real_atom_plddt_A,
    )
    v11 = dict(
        version="1.1.0-local",
        job_request_checks=dict(scrambled=job_sc, fivebody=job_fb),
        sequence_checks=seq_checks,
        real_complex=real_hl,
        scrambled_sigma={
            "iptm": rng(rows_s, "iptm"), "ptm": rng(rows_s, "ptm"),
            "chain_ptm_B": rng(rows_s, "chain_ptm_B"),
            "pae_min_cross_B_to_A": rng(rows_s, "pae_min_cross_B_to_A"),
            "pae_min_cross_A_to_B": rng(rows_s, "pae_min_cross_A_to_B"),
            "plddt_B_atom_mean": rng(rows_s, "plddt_B_atom_mean"),
            "plddt_B_ca_mean": rng(rows_s, "plddt_B_ca_mean"),
            "plddt_B_frac_ge70": rng(rows_s, "plddt_B_frac_ge70"),
            "contact_prob_max": rng(rows_s, "contact_prob_max"),
            "contact_prob_n_pairs_ge_0p5": rng(rows_s, "contact_prob_n_pairs_ge_0p5"),
            "n_contact_A": rng(rows_s, "n_contact_A_4p5"), "n_contact_B": rng(rows_s, "n_contact_B_4p5"),
            "n_residue_pairs": rng(rows_s, "n_residue_pairs_4p5"),
            "n_salt_bridges": rng(rows_s, "n_salt_bridges_4p0"),
            "r565_in_contact_models": [m for m, r in enumerate(rows_s) if r["r565_in_contact"]],
            "r565_contact_count": sum(1 for r in rows_s if r["r565_in_contact"]),
            "cat_loop_to_sigma_min": rng(rows_s, "cat_loop_to_sigma_min"),
            "cat_sasa_total_710_716": rng(rows_s, "cat_sasa_total_710_716"),
            "min_heavy_atom_A_B": rng(rows_s, "min_heavy_atom_A_B"),
            "min_backbone_A_B": rng(rows_s, "min_backbone_A_B"),
            "n_heavy_pairs_lt_2p0": rng(rows_s, "n_heavy_pairs_lt_2p0"),
            "core_A_5of5_count": len(core_s["coreA"]), "core_B_5of5_count": len(core_s["coreB"]),
            "has_clash_all_zero": all(r["has_clash"] == 0.0 for r in rows_s),
            "template_chain_B_pdbs": [h["pdb_id"] for h in tmpl_s.get("chain_B", [])],
        },
        fivebody={
            "iptm": rng(rows_f, "iptm"), "ptm": rng(rows_f, "ptm"),
            "pair_iptm_AB": rng(rows_f, "pair_iptm_AB"), "pair_iptm_AE": rng(rows_f, "pair_iptm_AE"),
            "pair_iptm_BC": rng(rows_f, "pair_iptm_BC"), "pair_iptm_BD": rng(rows_f, "pair_iptm_BD"),
            "pair_iptm_CD": rng(rows_f, "pair_iptm_CD"),
            "summary_pae_min_EA": rng(rows_f, "summary_pae_min_EA"),
            "raw_pae_min_EA": rng(rows_f, "raw_pae_min_EA"),
            "summary_pae_min_AE": rng(rows_f, "summary_pae_min_AE"),
            "raw_pae_min_AE": rng(rows_f, "raw_pae_min_AE"),
            "raw_pae_min_AB": rng(rows_f, "raw_pae_min_AB"),
            "raw_pae_min_BA": rng(rows_f, "raw_pae_min_BA"),
            "raw_pae_min_BC": rng(rows_f, "raw_pae_min_BC"),
            "raw_pae_min_BD": rng(rows_f, "raw_pae_min_BD"),
            "plddt_C_atom_mean": rng(rows_f, "plddt_C_atom_mean"),
            "plddt_D_atom_mean": rng(rows_f, "plddt_D_atom_mean"),
            "plddt_E_atom_mean": rng(rows_f, "plddt_E_atom_mean"),
            "plddt_B_ca_mean": rng(rows_f, "plddt_B_ca_mean"),
            "plddt_B_atom_mean": rng(rows_f, "plddt_B_atom_mean"),
            "plddt_A_ca_mean": rng(rows_f, "plddt_A_ca_mean"),
            "loop_to_E": rng(rows_f, "loop_to_E"), "loop_to_C": rng(rows_f, "loop_to_C"),
            "loop_to_D": rng(rows_f, "loop_to_D"),
            "cat_D716_to_RNA": rng(rows_f, "cat_D716_to_RNA"), "cat_D714_to_RNA": rng(rows_f, "cat_D714_to_RNA"),
            "cat_D712_to_RNA": rng(rows_f, "cat_D712_to_RNA"), "cat_R677_to_RNA": rng(rows_f, "cat_R677_to_RNA"),
            "min_heavy_AB": rng(rows_f, "min_heavy_AB"), "min_heavy_AE": rng(rows_f, "min_heavy_AE"),
            "min_heavy_BC": rng(rows_f, "min_heavy_BC"), "min_heavy_BD": rng(rows_f, "min_heavy_BD"),
            "clash_lt2_AB": rng(rows_f, "clash_lt2_AB"), "clash_lt2_AE": rng(rows_f, "clash_lt2_AE"),
            "clash_lt2_BC": rng(rows_f, "clash_lt2_BC"), "clash_lt2_BD": rng(rows_f, "clash_lt2_BD"),
            "clash_lt2_AC": rng(rows_f, "clash_lt2_AC"), "clash_lt2_AD": rng(rows_f, "clash_lt2_AD"),
            "clash_lt2_CE": rng(rows_f, "clash_lt2_CE"), "clash_lt2_DE": rng(rows_f, "clash_lt2_DE"),
            "nres_contacts_AB": rng(rows_f, "nres_contacts_AB"), "nres_contacts_AE": rng(rows_f, "nres_contacts_AE"),
            "nres_contacts_BC": rng(rows_f, "nres_contacts_BC"), "nres_contacts_BD": rng(rows_f, "nres_contacts_BD"),
            "nres_contacts_AC": rng(rows_f, "nres_contacts_AC"), "nres_contacts_AD": rng(rows_f, "nres_contacts_AD"),
            "has_clash_all_zero": all(r["has_clash"] == 0.0 for r in rows_f),
            "n_wc_basepairs_CD": rng(rows_f, "n_wc_basepairs_CD"),
            "RNA_residues_contacting_A": rows_f[0]["RNA_residues_contacting_A"],
            "A_residues_contacting_RNA_union": sorted({int(x) for r in rows_f
                                                        for x in json.loads(r["A_residues_contacting_RNA"])}),
            "template_chain_B_pdbs": [h["pdb_id"] for h in tmpl_f.get("chain_B", [])],
        },
        sha256={f: sha256(os.path.join(outdir, f)) for f in (
            "af3_scrambled_table.csv", "af3_scrambled_table.json", "af3_scrambled_summary.json",
            "af3_5body_table.csv", "af3_5body_table.json", "af3_5body_summary.json")},
    )
    with open(os.path.join(outdir, "v11_verified_numbers.json"), "w") as fh:
        json.dump(v11, fh, indent=1, ensure_ascii=False)

    print("wrote", outdir)
    print(json.dumps(v11["scrambled_sigma"], indent=1, ensure_ascii=False))
    print(json.dumps(v11["fivebody"], indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
