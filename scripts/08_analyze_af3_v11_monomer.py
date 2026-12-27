#!/usr/bin/env python3
# 업데이트: 2026-12-27 15:05 KST · v1.1.0 (local build pending release)
"""08_analyze_af3_v11_monomer.py — v1.1.0 monomer AF3 job for Claude Conjecture #269.

Job "miniRNAP_269_A0A1F6CQV8_monomer" (seed 269001, 5 models; single chain A = mini-RNAP
A0A1F6CQV8 / OGG51546.1, 1,001 aa). This is the long-prepared monomer job (inputs/
af3_miniRNAP_269_monomer.json) whose output now completes the 4-job / 20-model v1.1.0 set.

Recomputed from the raw AF3 output (summary_confidences_*.json, full_data_*.json,
model_*.cif, templates/*_query_to_hit.json):
  * pTM (= chain pTM; AF3 reports ipTM as null for a single chain), ranking_score,
    has_clash, fraction_disordered — verbatim from summary_confidences.
  * pLDDT: Cα B_iso_or_equiv mean, all-atom B_iso_or_equiv mean (== full_data atom_plddts
    mean), min/max, fraction >= 90 / < 70.
  * Residue-level pLDDT of the NADFDGD loop 710-716 (all-atom mean and Cα mean), R565,
    R677, R936, D712/D714/D716 (Cα).
  * PAE matrix statistics (median, fraction < 5 / < 10 Å).
  * Cross-model Kabsch Cα RMSD (monomer vs monomer) and cross-job RMSD against the chain A
    of the v1.0.0 complex (seed 269002) and of the scrambled-σ job (seed 269009).
  * Template hits (query_to_hit JSONs + CIF header).
  * Comparison of the full-length mean pLDDT with chain A of the complex (same conventions).

Outputs (results/):
  af3_monomer_table.csv / .json
  af3_monomer_summary.json
  v11_monomer_verified.json
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(PKG))
RESEARCH = os.path.join(WS, "research", "minirnap-269")
DEFAULT_MONOMER_ROOT = os.path.join(RESEARCH, "af3_monomer")
DEFAULT_REAL_ROOT = os.path.join(RESEARCH, "af3_miniRNAP_sigma")
DEFAULT_SCRAMBLED_ROOT = os.path.join(RESEARCH, "af3_sigma_scrambled")

PREFIX = "fold_minirnap_269_a0a1f6cqv8_monomer"
JOB = "miniRNAP_269_A0A1F6CQV8_monomer"
SEED = "269001"
N_A = 1001
CAT_LOOP = (710, 716)
CAT_ASP = (712, 714, 716)
CAT_ARG = (677, 936)


def parse_cif(path, chain="A"):
    cols, rows = [], []
    with open(path) as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                cols.append(line.split(".", 1)[1].strip())
            elif line.startswith("ATOM"):
                rows.append(line.split())
    idx = {c: k for k, c in enumerate(cols)}
    out = []
    for p in rows:
        if p[idx["label_asym_id"]] != chain:
            continue
        out.append(dict(atom=p[idx["label_atom_id"]].strip('"'), comp=p[idx["label_comp_id"]],
                        chain=p[idx["label_asym_id"]], resseq=int(p[idx["label_seq_id"]]),
                        xyz=np.array([float(p[idx["Cartn_x"]]), float(p[idx["Cartn_y"]]),
                                      float(p[idx["Cartn_z"]])]),
                        b=float(p[idx["B_iso_or_equiv"]]), elem=p[idx["type_symbol"]]))
    return out


def kabsch_rmsd(P, Q):
    Pc, Qc = P.mean(0), Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    U, _S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    Pr = (P - Pc) @ R.T + Qc
    return float(np.sqrt(np.mean(np.sum((Pr - Q) ** 2, axis=1))))


def ca_dict(atoms, chain="A"):
    return {a["resseq"]: a["xyz"] for a in atoms if a["atom"] == "CA" and a["chain"] == chain}


def template_hits(root):
    tdir = os.path.join(root, "templates")
    qh = json.load(open(os.path.join(tdir, f"{PREFIX}_template_hits_chains_a_query_to_hit.json")))
    hits = []
    for k, h in enumerate(qh):
        cif = os.path.join(tdir, h["name"])
        pdb_id = desc = None
        if os.path.exists(cif):
            txt = open(cif).read(400000)
            m = re.search(r"^data_(\w+)", txt, re.M)
            pdb_id = m.group(1) if m else None
            m = re.search(r'_entity\.pdbx_description\s+"?([^"\n]+)', txt)
            desc = m.group(1).strip() if m else None
        q, t = h["queryIndices"], h["templateIndices"]
        hits.append(dict(hit_index=k, pdb_id=pdb_id, description=desc, n_aligned=len(q),
                         query_start=min(q) + 1, query_end=max(q) + 1,
                         template_start=min(t) + 1, template_end=max(t) + 1,
                         query_coverage_fraction=round(len(q) / N_A, 3)))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--monomer-root", default=DEFAULT_MONOMER_ROOT)
    ap.add_argument("--real-root", default=DEFAULT_REAL_ROOT)
    ap.add_argument("--scrambled-root", default=DEFAULT_SCRAMBLED_ROOT)
    ap.add_argument("--outdir", default=os.path.join(PKG, "results"))
    ap.add_argument("--inputs-dir", default=os.path.join(PKG, "inputs"))
    args = ap.parse_args()
    outdir = os.path.abspath(args.outdir)

    # ---- job check
    jr = json.load(open(os.path.join(args.monomer_root, f"{PREFIX}_job_request.json")))[0]
    in_job = json.load(open(os.path.join(args.inputs_dir, "af3_miniRNAP_269_monomer.json")))[0]
    seq_jr = jr["sequences"][0]["proteinChain"]["sequence"]
    seq_in = in_job["sequences"][0]["proteinChain"]["sequence"]
    job_check = dict(seed_match=str(jr["modelSeeds"][0]) == SEED, name_match=jr["name"] == JOB,
                     sequences_match=seq_jr == seq_in, chain_length=len(seq_jr),
                     n_chains=len(jr["sequences"]), input_file="inputs/af3_miniRNAP_269_monomer.json")
    assert all(job_check[k] for k in ("seed_match", "name_match", "sequences_match")), job_check

    rows, details, atoms_all = [], [], []
    for i in range(5):
        conf = json.load(open(os.path.join(args.monomer_root, f"{PREFIX}_summary_confidences_{i}.json")))
        fd = json.load(open(os.path.join(args.monomer_root, f"{PREFIX}_full_data_{i}.json")))
        atoms = parse_cif(os.path.join(args.monomer_root, f"{PREFIX}_model_{i}.cif"))
        assert len({a["resseq"] for a in atoms}) == N_A
        ca = sorted([a for a in atoms if a["atom"] == "CA"], key=lambda a: a["resseq"])
        p_ca = np.array([a["b"] for a in ca])
        p_all = np.array([a["b"] for a in atoms])
        byres = {}
        for a in atoms:
            byres.setdefault(a["resseq"], []).append(a["b"])
        loop_all = np.array([b for r in range(CAT_LOOP[0], CAT_LOOP[1] + 1) for b in byres[r]])
        loop_ca = np.array([a["b"] for a in ca if CAT_LOOP[0] <= a["resseq"] <= CAT_LOOP[1]])
        r565_all = np.array(byres[565]); r565_ca = [a["b"] for a in ca if a["resseq"] == 565][0]
        pae = np.array(fd["pae"], dtype=float)
        row = dict(
            model=i, seed=SEED, job_name=JOB, n_atoms=len(atoms), n_res=N_A,
            ptm=conf["ptm"], chain_ptm=conf["chain_ptm"][0], iptm=conf.get("iptm"),
            ranking_score=conf["ranking_score"], has_clash=conf["has_clash"],
            fraction_disordered=conf["fraction_disordered"],
            plddt_ca_mean=round(float(p_ca.mean()), 2),
            plddt_atom_mean=round(float(p_all.mean()), 2),
            plddt_ca_min=round(float(p_ca.min()), 1), plddt_ca_max=round(float(p_ca.max()), 1),
            plddt_ca_frac_ge90=round(float((p_ca >= 90).mean()), 3),
            plddt_ca_frac_lt70=round(float((p_ca < 70).mean()), 3),
            plddt_loop710_716_atom_mean=round(float(loop_all.mean()), 2),
            plddt_loop710_716_ca_mean=round(float(loop_ca.mean()), 2),
            plddt_R565_atom_mean=round(float(r565_all.mean()), 2),
            plddt_R565_ca=round(float(r565_ca), 2),
            plddt_R677_ca=round(float([a["b"] for a in ca if a["resseq"] == 677][0]), 2),
            plddt_R936_ca=round(float([a["b"] for a in ca if a["resseq"] == 936][0]), 2),
            plddt_D712_ca=round(float([a["b"] for a in ca if a["resseq"] == 712][0]), 2),
            plddt_D714_ca=round(float([a["b"] for a in ca if a["resseq"] == 714][0]), 2),
            plddt_D716_ca=round(float([a["b"] for a in ca if a["resseq"] == 716][0]), 2),
            pae_median=round(float(np.median(pae)), 2),
            pae_frac_lt5=round(float((pae < 5).mean()), 4),
            pae_frac_lt10=round(float((pae < 10).mean()), 4),
        )
        rows.append(row)
        details.append(dict(plddt_ca=[round(float(a["b"]), 1) for a in ca],
                            plddt_loop710_716=[round(float(b), 1) for b in loop_all],
                            plddt_desc={str(r): round(float(np.mean(v)), 1) for r, v in sorted(byres.items())}))
        atoms_all.append(atoms)

    # ---- self RMSD
    ca_m = [ca_dict(a) for a in atoms_all]
    key = list(range(1, N_A + 1))
    Ms = np.zeros((5, 5))
    for i in range(5):
        for j in range(5):
            Ms[i, j] = kabsch_rmsd(np.array([ca_m[i][r] for r in key]),
                                    np.array([ca_m[j][r] for r in key]))
    iu = np.triu_indices(5, 1)
    self_rmsd = dict(min=round(float(Ms[iu].min()), 3), max=round(float(Ms[iu].max()), 3),
                     mean=round(float(Ms[iu].mean()), 3),
                     matrix=[[round(float(v), 3) for v in row] for row in Ms])

    # ---- cross-job RMSD against complex chain A and scrambled-job chain A
    real_ca = [ca_dict(parse_cif(os.path.join(args.real_root, f"fold_minirnap269_sigma_model_{i}.cif"), "A")) for i in range(5)]
    scr_ca = [ca_dict(parse_cif(os.path.join(args.scrambled_root,
                                 f"fold_minirnap269_sigma_scrambled_model_{i}.cif"), "A")) for i in range(5)]
    Mr = np.zeros((5, 5)); Mx = np.zeros((5, 5))
    for i in range(5):
        for j in range(5):
            Mr[i, j] = kabsch_rmsd(np.array([ca_m[i][r] for r in key]), np.array([real_ca[j][r] for r in key]))
            Mx[i, j] = kabsch_rmsd(np.array([ca_m[i][r] for r in key]), np.array([scr_ca[j][r] for r in key]))
    cross = dict(
        monomer_vs_complex_chainA=dict(min=round(float(Mr.min()), 3), max=round(float(Mr.max()), 3),
                                       mean=round(float(Mr.mean()), 3)),
        monomer_vs_scrambled_chainA=dict(min=round(float(Mx.min()), 3), max=round(float(Mx.max()), 3),
                                         mean=round(float(Mx.mean()), 3)),
        matrix_monomer_vs_complex=[[round(float(v), 3) for v in row] for row in Mr],
        matrix_monomer_vs_scrambled=[[round(float(v), 3) for v in row] for row in Mx],
    )

    # ---- compare full-length pLDDT with complex chain A / scrambled-job chain A (same conventions)
    real_tab = json.load(open(os.path.join(outdir, "af3_5model_table.json")))
    real_rows = real_tab["models"]
    scr_rows = list(csv.DictReader(open(os.path.join(outdir, "af3_scrambled_table.csv"))))
    v11 = json.load(open(os.path.join(outdir, "v11_verified_numbers.json")))
    comp = dict(
        monomer_ca_mean=[min(r["plddt_ca_mean"] for r in rows), max(r["plddt_ca_mean"] for r in rows)],
        monomer_atom_mean=[min(r["plddt_atom_mean"] for r in rows), max(r["plddt_atom_mean"] for r in rows)],
        complex_chainA_ca_mean=[min(r["plddt_A_ca_mean"] for r in real_rows), max(r["plddt_A_ca_mean"] for r in real_rows)],
        complex_chainA_atom_mean=v11["real_complex"]["plddt_A_atom_mean"],
        scrambled_chainA_ca_mean=[min(float(r["plddt_A_ca_mean"]) for r in scr_rows),
                                  max(float(r["plddt_A_ca_mean"]) for r in scr_rows)],
        scrambled_chainA_atom_mean=[min(float(r["plddt_A_atom_mean"]) for r in scr_rows),
                                    max(float(r["plddt_A_atom_mean"]) for r in scr_rows)],
    )
    comp["delta_monomer_minus_complex_ca_mean"] = round(comp["monomer_ca_mean"][0] - comp["complex_chainA_ca_mean"][1], 2)
    comp["delta_monomer_minus_complex_atom_mean"] = round(comp["monomer_atom_mean"][0] - comp["complex_chainA_atom_mean"][1], 2)
    comp["delta_monomer_minus_scrambled_ca_mean"] = round(comp["monomer_ca_mean"][0] - comp["scrambled_chainA_ca_mean"][1], 2)
    comp["delta_monomer_minus_scrambled_atom_mean"] = round(comp["monomer_atom_mean"][0] - comp["scrambled_chainA_atom_mean"][1], 2)

    # per-residue pLDDT profiles: monomer (5-model mean) vs complex chain A (5-model mean)
    mono_prof = np.array([d["plddt_ca"] for d in details]).mean(axis=0)
    real_prof = np.array([real_tab["details"][m]["plddt_A"] for m in range(5)]).mean(axis=0)
    delta = real_prof - mono_prof
    profile = dict(residue=list(range(1, N_A + 1)),
                   monomer_mean=[round(float(v), 1) for v in mono_prof],
                   complex_chainA_mean=[round(float(v), 1) for v in real_prof],
                   delta_complex_minus_monomer=[round(float(v), 1) for v in delta],
                   delta_mean=round(float(delta.mean()), 2), delta_min=round(float(delta.min()), 1),
                   delta_max=round(float(delta.max()), 1),
                   n_res_delta_lt_minus5=int((delta < -5).sum()),
                   n_res_delta_gt5=int((delta > 5).sum()))

    th = template_hits(args.monomer_root)
    summary = dict(
        job=dict(name=JOB, seed=SEED, n_models=5, n_chains=1, n_res=N_A,
                 total_residues=N_A, job_request_check=job_check,
                 note="single-chain monomer; ipTM is null by AF3 convention, chain_pair_iptm = 0.92 (= pTM)"),
        per_model_ranges={
            "ptm": [min(r["ptm"] for r in rows), max(r["ptm"] for r in rows)],
            "chain_ptm": [min(r["chain_ptm"] for r in rows), max(r["chain_ptm"] for r in rows)],
            "has_clash": [min(r["has_clash"] for r in rows), max(r["has_clash"] for r in rows)],
            "plddt_ca_mean": [min(r["plddt_ca_mean"] for r in rows), max(r["plddt_ca_mean"] for r in rows)],
            "plddt_atom_mean": [min(r["plddt_atom_mean"] for r in rows), max(r["plddt_atom_mean"] for r in rows)],
            "plddt_ca_frac_ge90": [min(r["plddt_ca_frac_ge90"] for r in rows), max(r["plddt_ca_frac_ge90"] for r in rows)],
            "plddt_loop710_716_atom_mean": [min(r["plddt_loop710_716_atom_mean"] for r in rows),
                                            max(r["plddt_loop710_716_atom_mean"] for r in rows)],
            "plddt_loop710_716_ca_mean": [min(r["plddt_loop710_716_ca_mean"] for r in rows),
                                           max(r["plddt_loop710_716_ca_mean"] for r in rows)],
            "plddt_R565_atom_mean": [min(r["plddt_R565_atom_mean"] for r in rows), max(r["plddt_R565_atom_mean"] for r in rows)],
            "plddt_R565_ca": [min(r["plddt_R565_ca"] for r in rows), max(r["plddt_R565_ca"] for r in rows)],
            "plddt_R677_ca": [min(r["plddt_R677_ca"] for r in rows), max(r["plddt_R677_ca"] for r in rows)],
            "plddt_R936_ca": [min(r["plddt_R936_ca"] for r in rows), max(r["plddt_R936_ca"] for r in rows)],
            "pae_median": [min(r["pae_median"] for r in rows), max(r["pae_median"] for r in rows)],
            "pae_frac_lt5": [min(r["pae_frac_lt5"] for r in rows), max(r["pae_frac_lt5"] for r in rows)],
        },
        self_rmsd=self_rmsd, cross_job_rmsd=cross, plddt_comparison=comp,
        template_hits=th,
        per_model_details=[dict(model=r["model"], plddt_ca=details[r["model"]]["plddt_ca"],
                                plddt_loop710_716=details[r["model"]]["plddt_loop710_716"]) for r in rows],
        profile=profile,
        notes=["Monomer job (seed 269001) — single chain A, mini-RNAP 1,001 aa.",
               "Five models from one seed are not independent replicates.",
               "Monomer vs complex chain A Cα RMSD 0.93–1.89 Å: the fold is essentially unchanged by σ.",
               "pLDDT comparison uses the same convention on both sides (Cα mean, and all-atom mean)."],
    )

    cols = list(rows[0].keys())
    with open(os.path.join(outdir, "af3_monomer_table.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(cols)
        for r in rows:
            wr.writerow([r[c] for c in cols])
    with open(os.path.join(outdir, "af3_monomer_table.json"), "w") as fh:
        json.dump(dict(job=summary["job"], models=rows, details=details, summary=summary), fh, indent=1, ensure_ascii=False)
    with open(os.path.join(outdir, "af3_monomer_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, ensure_ascii=False)

    def sha256(path):
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()

    verified = dict(
        version="1.1.0-local", job_request_check=job_check,
        headline=dict(
            ptm=summary["per_model_ranges"]["ptm"],
            has_clash_all_zero=all(r["has_clash"] == 0.0 for r in rows),
            plddt_ca_mean=summary["per_model_ranges"]["plddt_ca_mean"],
            plddt_atom_mean=summary["per_model_ranges"]["plddt_atom_mean"],
            plddt_loop710_716_atom_mean=summary["per_model_ranges"]["plddt_loop710_716_atom_mean"],
            plddt_R565_atom_mean=summary["per_model_ranges"]["plddt_R565_atom_mean"],
            self_rmsd=summary["self_rmsd"]["min"], self_rmsd_max=summary["self_rmsd"]["max"],
            cross_job_rmsd=summary["cross_job_rmsd"]["monomer_vs_complex_chainA"],
            plddt_comparison=comp,
            template_pdbs=[h["pdb_id"] for h in th],
        ),
        sha256={"af3_monomer_table.csv": sha256(os.path.join(outdir, "af3_monomer_table.csv")),
                "af3_monomer_table.json": sha256(os.path.join(outdir, "af3_monomer_table.json")),
                "af3_monomer_summary.json": sha256(os.path.join(outdir, "af3_monomer_summary.json"))},
    )
    with open(os.path.join(outdir, "v11_monomer_verified.json"), "w") as fh:
        json.dump(verified, fh, indent=1, ensure_ascii=False)

    print("wrote", outdir)
    print(json.dumps(verified["headline"], indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
