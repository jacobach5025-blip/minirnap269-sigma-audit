# NOTICE — provenance, attribution, terms and scope

**업데이트: 2026-12-27 15:52 KST** · **Version 1.1.0 — published (Release v1.1.0 · Zenodo record 25678426)** · Author: **Gilboda (@gilboda1), Ph.D.** · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** v1.1.0 published preprint — GitHub [jacobach5025-blip/minirnap269-sigma-audit](https://github.com/jacobach5025-blip/minirnap269-sigma-audit) (Release [`v1.1.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.1.0)) · Zenodo record [25678426](https://zenodo.org/records/25678426) (v1.1.0 Version DOI [10.5281/zenodo.25678426](https://doi.org/10.5281/zenodo.25678426); Concept DOI [10.5281/zenodo.25677121](https://doi.org/10.5281/zenodo.25677121); resource type Preprint) · **v1.0.0 (history):** GitHub Release [`v1.0.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.0.0) · Zenodo record [25677122](https://zenodo.org/records/25677122) (v1.0.0 Version DOI [10.5281/zenodo.25677122](https://doi.org/10.5281/zenodo.25677122); Preprint)

## 1. What this package is

A computational preprint package that independently audits **Claude Conjecture #269** (*"A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase"*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/269>) [1]. It re-verifies the conjecture's locus-level, motif-level, active-site and fold claims, recovers the paired σ factor missing from the conjecture's data list, and reports four AlphaFold Server (AF3) jobs (20 models in total): the v1.0.0 five-model complex of the mini-RNAP with that σ; the v1.1.0 **scrambled-σ negative control** (5 models); the v1.1.0 **five-body holoenzyme attempt** (+ 50-bp promoter duplex + 4-nt RNA, 5 models); and the v1.1.0 **monomer** (mini-RNAP alone, 5 models).

It is **not peer reviewed**, contains **no wet-lab data**, and is **not medical advice**.

## 2. Source data and attribution

| Source | Accession / URL | Use here | Terms |
| --- | --- | --- | --- |
| Claude Conjecture #269 v3 | <https://conjectures.claude.com/genome-gazing/269> | statement of claims (paraphrased, with numbers) | cited as ref [1] |
| GenBank scaffold | `MFKF01000180.1` (11,035 bp, PRJNA288027) | carrier locus arithmetic; σ OGG51547.1 recovery | NCBI public data |
| NCBI Datasets genomes | GCF_003574315.2, GCA_021371935.1, GCA_039679645.1, GCA_057547955.1 | synteny and motif specificity | NCBI public data |
| AlphaFold DB | `AF-A0A1F6CQV8-F1` v6 | fold TM vs 6ALH; unbound SASA reference | CC BY 4.0 (AlphaFold DB) |
| RCSB PDB | `6ALH` | *E. coli* RNAP reference for TM | PDB data |
| UniProt / UniParc | `A0A1F6CQV8` (Inactive), `UPI0008C55A8F`, `P0A8V2`, `P0A8T7` | active-site reference; deletion status | UniProt terms |
| AlphaFold Server output (v1.0.0) | job `miniRNAP269_sigma`, seed 269002, 5 models | v1.0.0 Phase 2 metrics and Figures 1–2 | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |
| AlphaFold Server output (v1.1.0) | job `miniRNAP269_sigma_scrambled`, seed 269009, 5 models (sequence-scrambled σ; M1 fixed; amino-acid composition 100 % identical to OGG51547.1; identity 7.0 %) | scrambled-σ negative control (§3.3; Figure 4A–D; Appendix C) | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |
| AlphaFold Server output (v1.1.0) | job `miniRNAP269_sigma_DNA_RNA4`, seed 269003, 5 models (mini-RNAP + σ + 50-bp promoter duplex C/D + `CAUA` RNA E) | five-body holoenzyme attempt (§3.4; Figures 4E–F, 5; Appendix D) | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |
| AlphaFold Server output (v1.1.0) | job `miniRNAP_269_A0A1F6CQV8_monomer`, seed 269001, 5 models (mini-RNAP chain A alone, 1,001 aa) | monomer fold (§3.5; Figure 6; Appendix F) | **AlphaFold Server Output Terms of Use** (`terms_of_use.md`) |

Public database records are **not redistributed** in this package except the small derived tables in `results/` and the input FASTA/JSON files in `inputs/`. No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are included. The raw AF3 output lives only in the local research folders (`../../../research/minirnap-269/af3_miniRNAP_sigma/`, `af3_sigma_scrambled/`, `af3_sigma_DNA_RNA4/`, `af3_monomer/`) and the analysis scripts read it from there (`--af3-root`, `--scrambled-root`, `--fivebody-root`, `--monomer-root` to override).

## 3. AI-collaboration notice

The analysis scripts, tables, figures and manuscript were prepared by an AI research assistant (Pickle) working for and under the direction of Gilboda (@gilboda1), Ph.D., who set the scope, approved the build and its public preprint release, and is the author of record. All numbers were recomputed from raw public data and raw AF3 output by the scripts in `scripts/`, not copied from the conjecture page.

## 4. Prior-work respect

- Claude Conjecture #269 (Anthropic, Version 3, 2026-12-17) is the origin of the hypothesis and of the candidate promoter motif, the synteny observation and the active-site hypothesis. This audit does not claim priority.
- The scoped prior-audit ledger (`results/phase1_verification.json → prior_audit_ledger`) found **0 teams** in the searched public indexes (GitHub repository API, Zenodo API, Europe PMC, general web search, EvoMeter snapshot, scouting snapshot; X not searched). This is **not a priority claim**.
- References to *E. coli* RNAP 6ALH [4], *E. coli* β/β′ UniProt entries [5], the conjecture [1] and the AlphaFold 3 paper [9] are given in `MANUSCRIPT.md` §References.

## 5. What this package does NOT claim

1. It does **not** claim that the mini-RNAP is an active RNA polymerase, that it binds this σ, that it recognizes the `GAAC-N16-GTGTC` site, or that it synthesises RNA. No wet-lab experiment was done.
2. It does **not** claim a specific interface. In v1.0.0 no negative-control σ was modelled; v1.1.0 adds a **sequence-scrambled σ control** but that σ is unfolded, so a *folded* non-paired ECF σ control (and a charge-reversed folded σ) remains unrun. The five-body DNA/RNA model is a static attempt that failed to dock the promoter DNA and contains sub-2 Å overlaps. AF3 confidence alone is not specificity evidence.
3. It does **not** claim to have reproduced the conjecture's large-scale statistics: 241 species / 257 homologs / 199,923 GTDB r232 representatives; 161/167 and 207/212 σ frequencies; 2,054/2,072 D462·D464; dN/dS 0.12–0.23; contact-rank percentiles; 53/53 single-contig subunits; IMG/VR 0/255; synteny percentile 36 / P = 0.022; 191/191 R275·E295 absence; "two natural sigma–homolog fusions". These are marked **[미확인]**.
4. It does **not** claim a validated TM-score: 0.929 is an in-house multi-start implementation (Kabsch + DP, gap −0.05), gap-sensitive (0.600 at gap −0.5), not official TM-align.
5. It does **not** claim the σ fold is independently predicted: AF3 templated chain B on ECF σ structures (6IN7, 1OR7, 5WUQ, 6JCY; 155–189 of 199 residues) and chain A on bacterial RNAP β subunits (6WVJ, 7MKN).
6. It does **not** claim that five models of one seed (269002, 269003, 269009 or 269001) are independent replicates. A single-chain monomer pTM (0.92) is a fold confidence, not an interface confidence.
7. It does **not** claim priority or "world first". The prior-audit statement is limited to the searched public indexes; X was not searched.

## 6. Licences

- Code (`scripts/`): MIT — `LICENSE`
- Manuscript, tables, figures, input JSON/FASTA authored here: CC BY 4.0 — `LICENSE-DATA`
- AF3-derived data: AlphaFold Server Output Terms of Use — `terms_of_use.md` (verbatim copy of the terms distributed with the AF3 output)
- Public database records: terms of their original providers.
