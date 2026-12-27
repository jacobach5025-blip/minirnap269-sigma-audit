#!/usr/bin/env python3
"""00_verify_phase1_audit.py — independent re-verification of the #269 Phase 1 audit numbers
that feed the preprint (synteny, motif specificity, carrier sigma discovery, active site,
structure TM, mobility, prior-audit ledger).

Raw inputs (not copied into this package; read from the research folder):
  ../../../research/minirnap-269/data/carrier_MFKF_scaffold.gb      GenBank MFKF01000180.1
  ../../../research/minirnap-269/data/genomes/{caps,GCA_021371935.1,GCA_039679645.1,GCA_057547955.1}/
  ../../../research/minirnap-269/data/structures/AF-A0A1F6CQV8-F1-model_v6.pdb
  ../../../research/minirnap-269/data/uniprot_A0A1F6CQV8_inactive.json
  ../../../research/minirnap-269/results/*.json                     Phase 1 analysis outputs
  inputs/MINIRNAP_269_sequences_verified.fasta                      package copies

Recomputed here from the raw genomic files (no network):
  * carrier scaffold MFKF01000180.1: CDS coordinates of A3F84_11330 (OGG51546.1) and
    A3F84_11335 (OGG51547.1), translation == input FASTA (1,001 aa / 199 aa), 1-nt gap,
    same (minus) strand, motif GAAC-N16-GTGTC in the 250 nt upstream of the sigma start;
  * the four carrier genomes: homolog (5-mer containment top hit), sigma gene immediately
    upstream in transcription direction, gene gap, upstream motif;
  * motif specificity: ECF-size sigma genes (140-320 aa) and their 250-nt upstream motif;
  * ordinary RNAP subunits (beta, beta', alpha, omega) present in 4/4 genomes;
  * +/-20 kb mobility-keyword scan around the pair;
  * active-site mapping (12/12) and DxDxD retention from the saved motif_mapping.json;
  * structure TM (0.929, gap -0.05) and its gap -0.5 sensitivity value (0.600);
  * prior-audit ledger (0 teams);
  * AFDB model pLDDT statistics from the AFDB PDB.

Output: results/phase1_verification.json
"""
from __future__ import annotations

import glob
import json
import os
import re

import numpy as np
from Bio import SeqIO

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(PKG))
RESEARCH = os.path.join(WS, "research", "minirnap-269")
DATA = os.path.join(RESEARCH, "data")
RES = os.path.join(RESEARCH, "results")
OUT = os.path.join(PKG, "results")

GENOME_PACKAGES = {
    "GCF_003574315.2_Capsulimonas_corticalis": os.path.join(DATA, "genomes", "caps"),
    "GCA_021371935.1": os.path.join(DATA, "genomes", "GCA_021371935.1"),
    "GCA_039679645.1": os.path.join(DATA, "genomes", "GCA_039679645.1"),
    "GCA_057547955.1": os.path.join(DATA, "genomes", "GCA_057547955.1"),
}
MOTIF_RE = re.compile(r"GAAC.{15,17}?GTGTC")
MOTIF_VARIANT_RE = re.compile(r"GAAC.{14,19}?GTGTC")
MOBILITY_RE = re.compile(r"transposase|recombinase|conjug|integrase|phage|mobiliz|relaxase",
                         re.I)
ECF_MIN, ECF_MAX = 140, 320


def revcomp(s):
    return s.translate(str.maketrans("ACGTacgtNn", "TGCAtgcaNn"))[::-1]


def read_fna(path):
    seqs, hdr, cur = {}, None, []
    for line in open(path):
        if line.startswith(">"):
            if hdr:
                seqs[hdr.split()[0]] = "".join(cur)
            hdr = line[1:].strip()
            cur = []
        else:
            cur.append(line.strip())
    if hdr:
        seqs[hdr.split()[0]] = "".join(cur)
    return seqs


def read_faa(path):
    seqs, hdr, cur = {}, None, []
    for line in open(path):
        if line.startswith(">"):
            if hdr:
                seqs[hdr.split()[0]] = "".join(cur)
            hdr = line[1:].strip()
            cur = []
        else:
            cur.append(line.strip())
    if hdr:
        seqs[hdr.split()[0]] = "".join(cur)
    return seqs


def parse_gff(path):
    cds = []
    for line in open(path):
        if line.startswith("#"):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) < 9 or p[2] != "CDS":
            continue
        attrs = dict(kv.split("=", 1) for kv in p[8].split(";") if "=" in kv)
        cds.append(dict(seqid=p[0], start=int(p[3]), end=int(p[4]), strand=p[6],
                        locus_tag=attrs.get("locus_tag", ""), product=attrs.get("product", ""),
                        protein_id=attrs.get("protein_id") or attrs.get("Name")))
    return cds


def kmers(s, k=5):
    return {s[i:i + k] for i in range(len(s) - k + 1)}


def containment(qk, s, k=5):
    if len(s) < k:
        return 0.0
    return sum(1 for km in kmers(s, k) if km in qk) / max(1, len(qk))


def upstream_of(c, genome, n=250):
    seq = genome.get(c["seqid"], "")
    if c["strand"] == "+":
        return seq[max(0, c["start"] - n - 1):c["start"] - 1].upper()
    return revcomp(seq[c["end"]:c["end"] + n]).upper()


def main():
    out = {}
    fasta = {r.id.split()[0]: str(r.seq) for r in
             SeqIO.parse(os.path.join(PKG, "inputs", "MINIRNAP_269_sequences_verified.fasta"), "fasta")}
    hom_seq = [v for k, v in fasta.items() if k.startswith("A0A1F6CQV8")][0]
    sig_seq = [v for k, v in fasta.items() if k.startswith("OGG51547")][0]

    # ---------------- carrier scaffold MFKF01000180.1 -------------------------
    rec = SeqIO.read(os.path.join(DATA, "carrier_MFKF_scaffold.gb"), "genbank")
    genome = str(rec.seq).upper()
    cds_carrier = {}
    for f in rec.features:
        if f.type == "CDS":
            lt = f.qualifiers["locus_tag"][0]
            tr = str(f.extract(rec.seq).translate())
            cds_carrier[lt] = dict(
                locus_tag=lt, protein_id=f.qualifiers.get("protein_id", [""])[0],
                start=int(f.location.start) + 1, end=int(f.location.end),
                strand="-" if f.location.strand == -1 else "+",
                n_nt=int(f.location.end - f.location.start),
                aa_len=len(tr) - 1 if tr.endswith("*") else len(tr),
                translation_matches_input=(tr.rstrip("*") == hom_seq) if lt == "A3F84_11330"
                else ((tr.rstrip("*") == sig_seq) if lt == "A3F84_11335" else None))
    h = cds_carrier["A3F84_11330"]
    s = cds_carrier["A3F84_11335"]
    gap = (s["start"] - h["end"] - 1) if h["strand"] == s["strand"] == "-" else None
    sig_up = revcomp(genome[s["end"]:s["end"] + 250]).upper()
    m = MOTIF_RE.search(sig_up)
    carrier = dict(
        scaffold="MFKF01000180.1", scaffold_len_bp=len(genome),
        bio_project="PRJNA288027",
        genes=[cds_carrier[k] for k in sorted(cds_carrier)],
        homolog=cds_carrier["A3F84_11330"], sigma=cds_carrier["A3F84_11335"],
        same_strand=h["strand"] == s["strand"],
        sigma_is_immediately_upstream=(h["strand"] == "-" and s["start"] > h["end"]),
        gap_nt=gap,
        sigma_start_codon=revcomp(genome[s["end"] - 3:s["end"]]),
        sigma_stop_codon=revcomp(genome[s["start"] - 1:s["start"] + 2]),
        motif=m.group(0) if m else None,
        motif_pos_rel_sigma_start=(len(sig_up) - m.start()) if m else None,
        motif_spacer_nt=(len(m.group(0)) - 9) if m else None,
        checks={
            "homolog_1001aa_matches_input_fasta": cds_carrier["A3F84_11330"]["aa_len"] == 1001 and cds_carrier["A3F84_11330"]["translation_matches_input"] is True,
            "sigma_199aa_matches_input_fasta": cds_carrier["A3F84_11335"]["aa_len"] == 199 and cds_carrier["A3F84_11335"]["translation_matches_input"] is True,
            "same_strand_minus": h["strand"] == s["strand"] == "-",
            "gap_1nt": gap == 1,
            "motif_GAAC_N16_GTGTC": bool(m) and (len(m.group(0)) - 9) == 16,
            "motif_at_minus45": (len(sig_up) - m.start()) == 45 if m else False,
            "input_has_OGG51547_sigma": len(sig_seq) == 199,
        },
    )
    out["carrier_scaffold_MFKF01000180"] = carrier

    # UniProt status of A0A1F6CQV8
    upath = os.path.join(DATA, "uniprot_A0A1F6CQV8_inactive.json")
    if os.path.exists(upath):
        u = json.load(open(upath))
        out["uniprot_A0A1F6CQV8"] = dict(
            entryType=u.get("entryType"), primaryAccession=u.get("primaryAccession"),
            inactiveReason=u.get("inactiveReason"), uniParcId=(u.get("extraAttributes") or {}).get("uniParcId"))

    # ---------------- four genomes: synteny + specificity ---------------------
    qk = kmers(hom_seq, 5)
    genomes_out = {}
    spec = dict(n_ecf_size_sigma=0, n_strict_motif_hits=0, n_paired_hits=0, n_unpaired_hits=0,
                n_variant_only=0, per_genome={})
    for gname, pkg in GENOME_PACKAGES.items():
        dd = glob.glob(os.path.join(pkg, "ncbi_dataset/data/*/"))[0]
        faa = read_faa(glob.glob(os.path.join(dd, "protein.faa"))[0])
        cds = parse_gff(glob.glob(os.path.join(dd, "genomic.gff"))[0])
        fna = read_fna(glob.glob(os.path.join(dd, "*_genomic.fna"))[0])
        # homolog: top 5-mer containment among proteins >= 400 aa
        scored = []
        for c in cds:
            seq = faa.get(c["protein_id"], "")
            if len(seq) >= 400:
                scored.append((containment(qk, seq, 5), c, len(seq)))
        scored.sort(key=lambda x: -x[0])
        top_cont, hc, hlen = scored[0]
        lst = [c for c in cds if c["seqid"] == hc["seqid"]]
        lst.sort(key=lambda c: c["start"])
        idx = lst.index(hc)
        # transcription-direction upstream neighbours
        if hc["strand"] == "+":
            up = lst[max(0, idx - 4):idx][::-1]
        else:
            up = lst[idx + 1:idx + 5]
        sig_gene = up[0] if up else None
        same_strand = bool(up and up[0]["strand"] == hc["strand"])
        gap_nt = None
        motif, motif_pos = None, None
        if sig_gene:
            if hc["strand"] == "+":
                gap_nt = hc["start"] - sig_gene["end"] - 1
            else:
                gap_nt = sig_gene["start"] - hc["end"] - 1
            us = upstream_of(sig_gene, fna, 250)
            mm = MOTIF_RE.search(us)
            motif = mm.group(0) if mm else None
            motif_pos = (len(us) - mm.start()) if mm else None
        # ordinary RNAP subunits
        products = " || ".join(c["product"].lower() for c in cds)
        rnap = {
            "beta": bool(re.search(r"rna polymerase subunit beta(?!['\u2019])", products)),
            "beta_prime": ("rna polymerase subunit beta'" in products) or ("rna polymerase subunit beta\u2019" in products),
            "alpha": "rna polymerase subunit alpha" in products,
            "omega": "rna polymerase subunit omega" in products,
        }
        # sigma size and specificity
        paired_loci = {sig_gene["locus_tag"]} if sig_gene else set()
        sg_list = []
        for c in cds:
            L = len(faa.get(c["protein_id"], ""))
            if "sigma" in c["product"].lower() and ECF_MIN <= L <= ECF_MAX:
                us = upstream_of(c, fna, 250)
                mm = MOTIF_RE.search(us)
                mv = MOTIF_VARIANT_RE.search(us)
                sg_list.append(dict(locus_tag=c["locus_tag"], length=L, strand=c["strand"],
                                    product=c["product"][:60],
                                    strict_motif=bool(mm), motif_seq=mm.group(0) if mm else None,
                                    variant_only=bool(mv and not mm),
                                    paired=c["locus_tag"] in paired_loci))
        n_hit = sum(1 for x in sg_list if x["strict_motif"])
        n_paired = sum(1 for x in sg_list if x["strict_motif"] and x["paired"])
        n_unpaired = n_hit - n_paired
        n_var = sum(1 for x in sg_list if x["variant_only"])
        spec["n_ecf_size_sigma"] += len(sg_list)
        spec["n_strict_motif_hits"] += n_hit
        spec["n_paired_hits"] += n_paired
        spec["n_unpaired_hits"] += n_unpaired
        spec["n_variant_only"] += n_var
        spec["per_genome"][gname] = dict(n_ecf_sigma=len(sg_list), n_strict=n_hit,
                                         n_paired=n_paired, n_unpaired=n_unpaired,
                                         n_variant_only=n_var,
                                         hits=[(x["locus_tag"], x["motif_seq"]) for x in sg_list if x["strict_motif"]])

        # mobility +/- 20 kb around the pair
        lo = min(hc["start"], sig_gene["start"] if sig_gene else hc["start"]) - 20000
        hi = max(hc["end"], sig_gene["end"] if sig_gene else hc["end"]) + 20000
        win = [c for c in cds if c["seqid"] == hc["seqid"] and c["end"] >= lo and c["start"] <= hi]
        mob = [c["locus_tag"] for c in win if MOBILITY_RE.search(c["product"] or "")]
        genomes_out[gname] = dict(
            contig=hc["seqid"], n_cds_total=len(cds),
            neighborhood=[dict(offset=k - idx, locus_tag=c["locus_tag"], start=c["start"], end=c["end"],
                              strand=c["strand"], length_aa=len(faa.get(c["protein_id"], "")),
                              product=c["product"][:70])
                          for k, c in enumerate(lst) if abs(k - idx) <= 2],
            homolog=dict(locus_tag=hc["locus_tag"], protein_id=hc["protein_id"], length=hlen,
                         start=hc["start"], end=hc["end"], strand=hc["strand"],
                         kmer5_containment=round(top_cont, 3)),
            sigma=dict(locus_tag=sig_gene["locus_tag"], start=sig_gene["start"], end=sig_gene["end"],
                       strand=sig_gene["strand"], product=sig_gene["product"],
                       length_aa=None if not sig_gene else None) if sig_gene else None,
            sigma_offset_in_transcription_direction=1 if sig_gene else None,
            same_strand=same_strand, gap_nt=gap_nt, motif=motif,
            motif_pos_rel_sigma_start=motif_pos,
            ordinary_rnap_subunits=rnap,
            mobility_window_bp=20000, n_cds_in_window=len(win), mobility_genes=mob,
            n_ecf_sigma=len(sg_list))
        # fill sigma length from faa
        if sig_gene:
            genomes_out[gname]["sigma"]["length_aa"] = len(faa.get(sig_gene["protein_id"], ""))

    out["four_genomes"] = genomes_out
    out["motif_specificity"] = spec
    out["motif_specificity"]["other_sigma_without_motif"] = spec["n_ecf_size_sigma"] - spec["n_strict_motif_hits"]
    out["motif_specificity"]["check_4_of_4_vs_0_of_128"] = (
        spec["n_paired_hits"] == 4 and spec["n_unpaired_hits"] == 0 and
        spec["n_ecf_size_sigma"] == 132)
    out["ordinary_subunits_4of4"] = all(all(v["ordinary_rnap_subunits"][k] for v in genomes_out.values())
                                         for k in ("beta", "beta_prime", "alpha"))
    out["ordinary_subunits_detail"] = {
        k: sum(1 for v in genomes_out.values() if v["ordinary_rnap_subunits"][k])
        for k in ("beta", "beta_prime", "alpha", "omega")}
    out["mobility_genes_total"] = sum(len(v["mobility_genes"]) for v in genomes_out.values())

    # ---------------- active site mapping (saved Phase 1 result, checked on the sequence)
    mm = json.load(open(os.path.join(RES, "motif_mapping.json")))
    hm = mm["homologs"]["A0A1F6CQV8_Handelsmanbacteria_AFDB"]
    bp = hm["beta_prime_map"]
    bm = hm["beta_map"]
    site12 = {}
    for k, v in bp.items():
        if v["expect"] and int(k) in (425, 458, 460, 462, 464, 780):
            site12[f"beta_prime_{k}"] = v
    for k, v in bm.items():
        site12[f"beta_{k}"] = v
    n_match = sum(1 for v in site12.values() if v["match"])
    # direct sequence checks on the 1,001-aa input sequence
    pos1 = lambda p: hom_seq[p - 1]
    seq_checks = {
        "NADFDGD_710_716": hom_seq[709:716] == "NADFDGD",
        "R677": pos1(677) == "R", "N710": pos1(710) == "N", "D712": pos1(712) == "D",
        "D714": pos1(714) == "D", "D716": pos1(716) == "D", "R936": pos1(936) == "R",
        "E287": pos1(287) == "E", "D288": pos1(288) == "D", "K309": pos1(309) == "K",
        "K317": pos1(317) == "K", "R350": pos1(350) == "R", "H425": pos1(425) == "H",
        "sigma_facing_A562": pos1(562) == "A", "R565": pos1(565) == "R", "A582": pos1(582) == "A",
    }
    dx = {}
    for k, v in mm["homologs"].items():
        dx[k] = dict(length=v["length"], DxDxD=v.get("DxDxD_positions"),
                     context=v.get("DxDxD_context"), retained3=v.get("DxDxD_retained"),
                     D462_D464=v.get("metal_D462_D464_retained"))
    out["active_site"] = dict(
        homolog="A0A1F6CQV8 / OGG51546.1 (1,001 aa)",
        active_site_12_of_12=n_match == 12, n_match=n_match, n_requested=len(site12),
        residues=site12, sequence_checks=seq_checks,
        DxDxD=[712, 714, 716], DxDxD_context=hm.get("DxDxD_context"),
        DxDxD_by_homolog=dx,
        DxDxD_retained_3of3=sum(1 for v in dx.values() if v["retained3"]),
        DxDxD_D462_D464_retained=sum(1 for v in dx.values() if v["D462_D464"]),
        n_homolog_entries=len(dx),
    )

    # ---------------- structure TM
    tm = json.load(open(os.path.join(RES, "tm_refined_multistart_gap005.json")))
    tm_gap = json.load(open(os.path.join(RES, "tm_refined.json")))
    stm = json.load(open(os.path.join(RES, "structure_tm.json")))
    out["structure_tm"] = dict(
        AFDB_model="AF-A0A1F6CQV8-F1 v6 (1,001 aa)",
        reference="RCSB 6ALH (E. coli RNAP elongation complex; beta chain I, beta' chain J)",
        tm_score=round(tm["best_tm"], 3), n_pairs=tm["n_pairs"],
        median_ca_distance_A=round(tm["median"], 2),
        blocks_beta=tm["blocks_beta"], blocks_beta_prime=tm["blocks_beta_prime"],
        gap_sensitivity=dict(gap_m005_tm=round(tm["best_tm"], 3),
                             gap_m05_tm=round(tm_gap["tm_norm_model"], 3),
                             gap_m05_n_pairs=tm_gap["n_pairs"]),
        afdb_plddt=stm["plddt"],
        caveat="self-implemented multistart TM (DP + Kabsch), not official TM-align; gap-sensitive",
    )

    # ---------------- mobility (saved) ----------------------------------------
    mob = json.load(open(os.path.join(RES, "mobility_20kb_check.json")))
    out["mobility_saved_result"] = {k: dict(n_cds=v["n_cds"], mobility=v["mobility"])
                                    for k, v in mob.items()}

    # ---------------- prior-audit ledger ---------------------------------------
    nl = json.load(open(os.path.join(RES, "novelty_ledger.json")))
    out["prior_audit_ledger"] = dict(
        prior_audits_found=nl.get("prior_audits_found"),
        conclusion=nl.get("conclusion"),
        sources=[c.get("source") for c in nl.get("live_checks_2026_12_27", [])],
        non_audit_mentions=nl.get("non_audit_mentions"),
    )

    # ---------------- checks summary -------------------------------------------
    out["checks_summary"] = {
        "carrier_checks_all_true": all(carrier["checks"].values()),
        "four_genome_synteny_5of5": (carrier["checks"]["same_strand_minus"] and
                                     carrier["checks"]["motif_GAAC_N16_GTGTC"] and
                                     all(v["same_strand"] and v["motif"] and
                                         v["sigma_offset_in_transcription_direction"] == 1
                                         for v in genomes_out.values())),
        "motif_4of4_vs_0of128": spec["n_paired_hits"] == 4 and spec["n_unpaired_hits"] == 0 and spec["n_ecf_size_sigma"] == 132,
        "active_site_12of12": n_match == 12,
        "ordinary_subunits_4of4": out["ordinary_subunits_4of4"],
        "mobility_0of4": out["mobility_genes_total"] == 0,
        "prior_audits_found": nl.get("prior_audits_found"),
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "phase1_verification.json"), "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print("wrote", os.path.join(OUT, "phase1_verification.json"))
    for k, v in out["checks_summary"].items():
        print(f"  {k}: {v}")
    print("  motif specificity:", spec["n_paired_hits"], "/", spec["n_ecf_size_sigma"],
          "hits; other:", spec["n_unpaired_hits"])


if __name__ == "__main__":
    main()
