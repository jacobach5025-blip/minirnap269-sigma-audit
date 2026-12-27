# #269 mini-RNAP + paired ECF σ — independent computational preprint package (public preprint; Zenodo Version DOI 10.5281/zenodo.25677122; Concept DOI 10.5281/zenodo.25677121)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25677122-brightgreen.svg)](https://doi.org/10.5281/zenodo.25677122)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25677121-blue.svg)](https://doi.org/10.5281/zenodo.25677121)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-27 14:41 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25677122](https://doi.org/10.5281/zenodo.25677122)** · **Concept DOI: [10.5281/zenodo.25677121](https://doi.org/10.5281/zenodo.25677121)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/minirnap269-sigma-audit](https://github.com/jacobach5025-blip/minirnap269-sigma-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.0.0) · Zenodo record [25677122](https://zenodo.org/records/25677122) (v1.0.0, Preprint)

**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #269** (*"A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase"*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/269>).

It combines:

1. **Phase 1 re-verification** — carrier locus arithmetic from GenBank `MFKF01000180.1` (11,035 bp), **recovery of the paired σ factor** missing from the conjecture's data list (**OGG51547.1**, 199 aa), 5/5 locus synteny across four carrier genomes, promoter-motif specificity among all 132 annotated ECF-size σ genes (4/4 paired vs 0/128 other), active-site mapping (12/12, `NADFDGD`), an in-house structure alignment to *E. coli* RNAP 6ALH (TM 0.929), and a scoped prior-audit ledger (0 teams).
2. **Phase 2 AF3 complex** — **one AlphaFold Server job × 5 models** (seed 269002): mini-RNAP (chain A, 1,001 aa) + paired ECF σ OGG51547.1 (chain B, 199 aa) = **1,200 aa**. All metrics were recomputed from the raw AF3 output in Python.
3. **Scoped prior-audit statement** — no prior independent audit of #269 found in the searched public indexes (**0 teams**; GitHub API, Zenodo API, Europe PMC, web search, EvoMeter snapshot; X not searched — [미확인]). This is **not a priority claim**.

**It does NOT claim** that the mini-RNAP is an active polymerase, binds this σ, recognizes the promoter motif or synthesises RNA; that AF3 confidence establishes specificity (no negative-control σ was modelled); that the conjecture's large-scale statistics (241 species, 2,072 homologs, dN/dS, contact-rank percentiles) were reproduced ([미확인]); or that 0.929 is an official TM-align value. See `NOTICE.md` §5 and `MANUSCRIPT.md` §4.

---

## 2. Headline results (all recomputed by `scripts/00_verify_phase1_audit.py` + `scripts/01_analyze_af3_5models.py`)

### 2.1 Phase 1 — carrier σ recovery, synteny, motif specificity (Figure 3)

- **Paired σ recovered from carrier scaffold `MFKF01000180.1`:** **A3F84_11335 = OGG51547.1, 199 aa** (complement 10,239–10,838), same (−) strand, **1-nt gap** (position 10,238) from the mini-RNAP CDS A3F84_11330 = **OGG51546.1 = A0A1F6CQV8** (1,001 aa; complement 7,232–10,237). Motif `GAACCTTTGTCTCTCCGCCGGTGTC` at **−45..−21** of the σ start codon (10,859–10,883). UniProt A0A1F6CQV8 is **Inactive/DELETED** ("Not part of a reference proteome"; UniParc UPI0008C55A8F).
- **Synteny 5/5:** in all five loci the ECF σ gene is immediately upstream of the mini-RNAP in transcription direction (offset 1), same strand, **4 bp overlap** (*Capsulimonas*), **1 bp** (GCA_021371935.1), **1 bp** (GCA_039679645.1), **4 bp** (GCA_057547955.1), **1-nt gap** (carrier). All five carry `GAAC-N16-GTGTC` (−47, −47, −47, −67, −45).
- **Motif specificity 4/4 vs 0/128:** 132 annotated ECF-size σ genes (140–320 aa) in the four genomes (41/25/26/40); strict motif hits = **4**, all paired σ; **0/128** other σ; variant-only 0.
- **Context:** RNAP β, β′, α annotated in 4/4; ω in 3/4 (not annotated in GCA_057547955.1); mobility genes within ±20 kb: **0/4**.
- **Active site:** **12/12** identical to *E. coli* β/β′ (β′ R677, N710, D712, D714, D716, R936; β E287, D288, K309, K317, R350, H425); **`NADFDGD` 710–716**; σ-facing R275→A562 (absent), R278→R565 (retained), E295→A582 (absent). D462/D464 equivalents 7/7; third Asp 6/7 (Ktedonobacterales Z4_9 `NFDGD`).
- **Fold:** in-house multi-start TM of AlphaFold DB `AF-A0A1F6CQV8-F1` v6 vs PDB 6ALH = **0.929** (987 pairs, median Cα 1.70 Å); **gap-sensitive: 0.600 at gap −0.5**; not official TM-align.

### 2.2 AF3 five-model complex (Figures 1 and 2; Tables 9–11, Appendix A1)

| Quantity | 5-model range (seed 269002) |
| --- | --- |
| ipTM / pTM | **0.74–0.75** (mean 0.744) / **0.84–0.85** (mean 0.844) |
| has_clash | 0.0 (5/5) |
| chain pTM A / chain pTM B | 0.90 / **0.47–0.48** |
| cross-chain PAE min B→A / A→B | **2.20–2.30 Å** (B49–A578, 5/5) / 2.50–2.70 Å |
| chain pLDDT A / B | **91.57–91.84** / **65.17–66.70** |
| interface PAE mean over contact pairs | 14.35–16.78 Å (median 15.5–17.8; median all A→B pairs 15.9–17.1 Å) |
| contact residues A / B (≤4.5 Å heavy atom) | 64–89 / 49–66; **5/5 core 53 (A) + 38 (B), 80 residue pairs** |
| min heavy atom / min backbone | 2.00–2.35 / **2.48–3.12 Å** |
| salt bridges / side-chain polar / backbone H-bonds | 19–38 / 30–38 / 1–3 |
| D712 · D714 · D716 → nearest σ (Å) | 3.54–4.31 · 3.69–5.07 · **2.76–5.60** |
| R677 · R565 → nearest σ (Å) | 2.46–5.61 · **3.09–3.29** (R565–σ D47 salt bridge) |
| 710–716 loop SASA (complex vs unbound AFDB 637.9 Å²) | 617.4–631.0 Å² → **≤3.2 % occluded** |
| cross-model Cα RMSD: complex / A / B / core A / core B / loop | 0.90–6.07 / 0.33–0.48 / 1.89–14.44 / 0.24–0.38 / 0.44–2.10 / 0.03–0.08 Å |
| AF3 templates | chain A: **6WVJ, 7MKN** (RNAP β); chain B: **6IN7** (σ^H), **1OR7** (σ^E), **5WUQ** (SigW), **6JCY** (SigH/SigE; 155–189 of 199 aligned) |

- **Not run:** monomer job 269001, promoter-DNA/RNA job 269003, negative-control σ, Mg²⁺ model, MD, wet lab. Five models share one seed (not independent replicates).
- **Caveats:** σ chain pTM 0.47–0.48; σ is 78–95 % templated on ECF σ structures; interface confidence is patchy (PAE min 2.2–2.3 Å vs median cross-chain PAE ~16 Å); σ F110 packs closely on D714/D716 carboxylates (2.76–3.40 Å; unusual; no Mg²⁺); loop stays solvent-exposed.

**Figure 1** — `figures/fig1_af3_5model_confidence_and_pae.png` (3960 × 2520 px, 300 dpi): (A) ipTM/pTM/chain pTM, (B) chain pLDDT, (C) cross-chain PAE minimum, (D) A→B PAE distribution, (E) σ pLDDT profile with contact residues, (F) interface size and 5/5 core.
**Figure 2** — `figures/fig2_interface_contacts_and_residue_map.png` (3960 × 2580 px, 300 dpi): (A) chain A contact residues, (B) chain B contact residues, (C) residue-pair contact map, (D) catalytic-site distances, (E) SASA of the NADFDGD loop, (F) cross-model RMSD.
**Figure 3** — `figures/fig3_locus_synteny_and_motif_specificity.png` (4020 × 2760 px, 300 dpi): (A) five-locus synteny to scale, (B) five motif sequences aligned, (C) motif specificity 4/4 vs 0/128, (D) carrier scaffold MFKF01000180.1 σ recovery map.

---

## 3. Package map

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | Full English manuscript (abstract, methods, results, limitations, references, Appendices A–C) |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab, Noto Sans/Serif KR; 12 pages; cover, document-info table, version history, header/footer with `업데이트` stamp, all three figures and tables) |
| `README.md` | This file |
| `CITATION.cff` | Citation metadata (author: Gilboda (@gilboda1), Ph.D.; ORCID 0009-0007-7658-6561; v1.0.0 Version DOI 10.5281/zenodo.25677122; Concept DOI 10.5281/zenodo.25677121) |
| `NOTICE.md` | Attribution, AI-collaboration notice, prior-work respect, AF3 terms, what the package does NOT claim |
| `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | MIT (code) · CC BY 4.0 (text, tables, figures) · AlphaFold Server Output Terms of Use (verbatim) |
| `inputs/` | 3 AF3 job-request JSONs (only the complex seed 269002 was run), `MINIRNAP_269_sequences_verified.fasta`, `MINIRNAP_269_sequence_metadata.json`, `README_inputs.md` |
| `scripts/00_verify_phase1_audit.py` | Phase 1 re-verification (carrier GenBank parse, 4-genome synteny + motif specificity, active site, TM, mobility, ledger) → `results/phase1_verification.json` |
| `scripts/01_analyze_af3_5models.py` | Recomputes all 5-model metrics, contacts, SASA, RMSDs, template hits → `results/af3_5model_table.csv/.json`, `af3_summary.json`, `template_hits.json`, `verified_numbers.json` |
| `scripts/02_make_fig1_af3_confidence_pae.py` | Figure 1 |
| `scripts/03_make_fig2_interface_contacts.py` | Figure 2 |
| `scripts/04_make_fig3_locus_motif.py` | Figure 3 |
| `scripts/05_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` (needs Noto KR fonts in `reports/assets/fonts/`) |
| `scripts/README.md` | Script execution notes and metric definitions |
| `results/af3_5model_table.csv` / `.json` | 69 columns × 5 models; nested JSON with contact residue matrices, residue-pair matrix, catalytic geometry, RMSDs, template hits |
| `results/af3_summary.json` | Ranges, 5/5 core, residue contact matrices, RMSD summary, template summary, unbound SASA reference |
| `results/template_hits.json` | AF3 template hits for chain A and chain B (PDB id, description, aligned length, ranges) |
| `results/verified_numbers.json` | Headline numbers, job-request check, SHA-256 of the tables |
| `results/phase1_verification.json` | Carrier CDS checks, 4-genome synteny and motif specificity, active site, TM, mobility, prior-audit ledger, checks summary |
| `figures/` | fig1, fig2, fig3 — each `.png` (300 dpi) and `.pdf` |

Raw AF3 outputs are **not** in this package (AlphaFold Server Output Terms of Use). The analysis script defaults to `../../../research/minirnap-269/af3_miniRNAP_sigma` (`--af3-root` to override).

---

## 4. Reproduction

```bash
cd publish/minirnap269-sigma-audit
python3 scripts/00_verify_phase1_audit.py
python3 scripts/01_analyze_af3_5models.py
python3 scripts/02_make_fig1_af3_confidence_pae.py
python3 scripts/03_make_fig2_interface_contacts.py
python3 scripts/04_make_fig3_locus_motif.py
python3 scripts/05_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24` (see `requirements.txt`). Scripts 00 and 01 read the raw inputs from `../../../research/minirnap-269/` (data, genomes, Phase 1 results, AF3 output) — not redistributed here.

---

## 5. Limitations in one paragraph

The #269 hypothesis passes a **locus- and motif-level** re-verification (5/5 synteny, GAAC-N16-GTGTC in 4/4 paired σ vs 0/128 other ECF-size σ, 12/12 catalytic residues, in-house TM 0.929 vs 6ALH — gap-sensitive), and the missing paired σ is recovered as OGG51547.1 (199 aa). The AF3 complex is a **moderate, patchy structural hypothesis**: ipTM 0.74–0.75 and a 2.2–2.3 Å PAE minimum at σ-B49–A578, a 5/5 core of 53 A + 38 B residues (80 pairs) dominated by salt bridges, R565–D47, and a σ surface reaching the rim of the `NADFDGD` loop (D716 2.76–5.60 Å; loop occlusion ≤3.2 %) — but σ chain pTM 0.47–0.48 and pLDDT 65–67, a template-driven σ fold (6IN7/1OR7/5WUQ/6JCY), a median cross-chain PAE of ~16 Å, a close and unusual F110–carboxylate contact, **no negative-control σ, no promoter-DNA/RNA complex, no wet-lab data**, and five models from one seed. The conjecture's large-scale statistics remain **[미확인]**.

---

**Suggested citation:** Gilboda (@gilboda1), Ph.D. *An independent computational audit of Claude Conjecture #269: β/β′-fused miniature RNA polymerase paired with an ECF σ factor — five-locus synteny, promoter-motif specificity (4/4 vs 0/128), GenBank recovery of the paired σ OGG51547.1, and a five-model AlphaFold Server complex.* Version 1.0.0, 2026-12-27 (업데이트: 2026-12-27 14:41 KST). Zenodo v1.0.0 Version DOI [10.5281/zenodo.25677122](https://doi.org/10.5281/zenodo.25677122) (Concept DOI [10.5281/zenodo.25677121](https://doi.org/10.5281/zenodo.25677121); record <https://zenodo.org/records/25677122>); GitHub Release v1.0.0 (<https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.0.0>); ORCID 0009-0007-7658-6561.
