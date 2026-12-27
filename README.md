# #269 mini-RNAP + paired ECF σ — independent computational preprint package (v1.1.0: Zenodo Version DOI 10.5281/zenodo.25678426; Concept DOI 10.5281/zenodo.25677121; v1.0.0: 10.5281/zenodo.25677122)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25678426-brightgreen.svg)](https://doi.org/10.5281/zenodo.25678426)
[![v1.0.0 DOI](https://img.shields.io/badge/v1.0.0%20DOI-10.5281%2Fzenodo.25677122-lightgrey.svg)](https://doi.org/10.5281/zenodo.25677122)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25677121-blue.svg)](https://doi.org/10.5281/zenodo.25677121)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-27 15:52 KST** · **Version 1.1.0 — published (Release v1.1.0 · Zenodo record 25678426)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.1.0 (published) Version DOI: [10.5281/zenodo.25678426](https://doi.org/10.5281/zenodo.25678426)** · **v1.0.0 (history) Version DOI: [10.5281/zenodo.25677122](https://doi.org/10.5281/zenodo.25677122)** · **Concept DOI: [10.5281/zenodo.25677121](https://doi.org/10.5281/zenodo.25677121)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** v1.1.0 public preprint — GitHub [jacobach5025-blip/minirnap269-sigma-audit](https://github.com/jacobach5025-blip/minirnap269-sigma-audit) · Release [`v1.1.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.1.0) (id 499261404) · Zenodo record [25678426](https://zenodo.org/records/25678426) (v1.1.0 Version DOI [10.5281/zenodo.25678426](https://doi.org/10.5281/zenodo.25678426), Preprint; adds the scrambled-σ negative control, the five-body holoenzyme attempt and the monomer fold: 20 AF3 models, 4 jobs). **v1.0.0 (history):** GitHub Release [`v1.0.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.0.0) · Zenodo record [25677122](https://zenodo.org/records/25677122) (v1.0.0, Preprint).

**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #269** (*"A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase"*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/269>).

It combines:

1. **Phase 1 re-verification** — carrier locus arithmetic from GenBank `MFKF01000180.1` (11,035 bp), **recovery of the paired σ factor** missing from the conjecture's data list (**OGG51547.1**, 199 aa), 5/5 locus synteny across four carrier genomes, promoter-motif specificity among all 132 annotated ECF-size σ genes (4/4 paired vs 0/128 other), active-site mapping (12/12, `NADFDGD`), an in-house structure alignment to *E. coli* RNAP 6ALH (TM 0.929), and a scoped prior-audit ledger (0 teams).
2. **Phase 2 AF3 complex (v1.0.0)** — **one AlphaFold Server job × 5 models** (seed 269002): mini-RNAP (chain A, 1,001 aa) + paired ECF σ OGG51547.1 (chain B, 199 aa) = **1,200 aa**.
3. **Scoped prior-audit statement** — no prior independent audit of #269 found in the searched public indexes (**0 teams**; GitHub API, Zenodo API, Europe PMC, web search, EvoMeter snapshot; X not searched — [미확인]). This is **not a priority claim**.
4. **v1.1.0 — scrambled-σ negative control (5 models, seed 269009)** — chain B = sequence-scrambled OGG51547.1 (M1 fixed; amino-acid composition 100 % identical; sequence identity 7.0 %).
5. **v1.1.0 — five-body holoenzyme attempt (5 models, seed 269003)** — mini-RNAP + σ + 50-bp promoter duplex (C/D; `GAAC-N16-GTGTC` at C11–35) + 4-nt RNA `CAUA` (E) = 1,304 residues.
6. **v1.1.0 — monomer (5 models, seed 269001)** — mini-RNAP chain A alone (1,001 aa, 7,761 heavy atoms); σ-free fold reference.

**It does NOT claim** that the mini-RNAP is an active polymerase, binds this σ, recognizes the promoter motif or synthesises RNA; that AF3 confidence establishes specificity (a *folded* non-paired ECF σ control was not run — the v1.1.0 scrambled σ is unfolded, and the five-body DNA is undocked and clashes); that the conjecture's large-scale statistics (241 species, 2,072 homologs, dN/dS, contact-rank percentiles) were reproduced ([미확인]); or that 0.929 is an official TM-align value. The monomer pTM (0.92) is a fold confidence, not an interface confidence. See `NOTICE.md` §5 and `MANUSCRIPT.md` §4.

---

## 2. Headline results (all recomputed by `scripts/00_verify_phase1_audit.py`, `scripts/01_analyze_af3_5models.py` and `scripts/06_analyze_af3_v11_scrambled_5body.py`)

### 2.1 Phase 1 — carrier σ recovery, synteny, motif specificity (Figure 3)

- **Paired σ recovered from carrier scaffold `MFKF01000180.1`:** **A3F84_11335 = OGG51547.1, 199 aa** (complement 10,239–10,838), same (−) strand, **1-nt gap** (position 10,238) from the mini-RNAP CDS A3F84_11330 = **OGG51546.1 = A0A1F6CQV8** (1,001 aa; complement 7,232–10,237). Motif `GAACCTTTGTCTCTCCGCCGGTGTC` at **−45..−21** of the σ start codon (10,859–10,883). UniProt A0A1F6CQV8 is **Inactive/DELETED** ("Not part of a reference proteome"; UniParc UPI0008C55A8F).
- **Synteny 5/5:** in all five loci the ECF σ gene is immediately upstream of the mini-RNAP in transcription direction (offset 1), same strand, **4 bp overlap** (*Capsulimonas*), **1 bp** (GCA_021371935.1), **1 bp** (GCA_039679645.1), **4 bp** (GCA_057547955.1), **1-nt gap** (carrier). All five carry `GAAC-N16-GTGTC` (−47, −47, −47, −67, −45).
- **Motif specificity 4/4 vs 0/128:** 132 annotated ECF-size σ genes (140–320 aa) in the four genomes (41/25/26/40); strict motif hits = **4**, all paired σ; **0/128** other σ; variant-only 0.
- **Context:** RNAP β, β′, α annotated in 4/4; ω in 3/4 (not annotated in GCA_057547955.1); mobility genes within ±20 kb: **0/4**.
- **Active site:** **12/12** identical to *E. coli* β/β′ (β′ R677, N710, D712, D714, D716, R936; β E287, D288, K309, K317, R350, H425); **`NADFDGD` 710–716**; σ-facing R275→A562 (absent), R278→R565 (retained), E295→A582 (absent). D462/D464 equivalents 7/7; third Asp 6/7 (Ktedonobacterales Z4_9 `NFDGD`).
- **Fold:** in-house multi-start TM of AlphaFold DB `AF-A0A1F6CQV8-F1` v6 vs PDB 6ALH = **0.929** (987 pairs, median Cα 1.70 Å); **gap-sensitive: 0.600 at gap −0.5**; not official TM-align.

### 2.2 AF3 five-model complex (v1.0.0; Figures 1 and 2; Tables 9–11, Appendix A1)

| Quantity | 5-model range (seed 269002) |
| --- | --- |
| ipTM / pTM | **0.74–0.75** (mean 0.744) / **0.84–0.85** (mean 0.844) |
| has_clash | 0.0 (5/5) |
| chain pTM A / chain pTM B | 0.90 / **0.47–0.48** |
| cross-chain PAE min B→A / A→B | **2.20–2.30 Å** (B49–A578, 5/5) / 2.50–2.70 Å |
| chain pLDDT A / B (Cα) | **91.57–91.84** / **65.17–66.70** |
| interface PAE mean over contact pairs | 14.35–16.78 Å (median 15.5–17.8; median all A→B pairs 15.9–17.1 Å) |
| contact residues A / B (≤4.5 Å heavy atom) | 64–89 / 49–66; **5/5 core 53 (A) + 38 (B), 80 residue pairs** |
| min heavy atom / min backbone | 2.00–2.35 / **2.48–3.12 Å** |
| salt bridges / side-chain polar / backbone H-bonds | 19–38 / 30–38 / 1–3 |
| D712 · D714 · D716 → nearest σ (Å) | 3.54–4.31 · 3.69–5.07 · **2.76–5.60** |
| R677 · R565 → nearest σ (Å) | 2.46–5.61 · **3.09–3.29** (R565–σ D47 salt bridge) |
| 710–716 loop SASA (complex vs unbound AFDB 637.9 Å²) | 617.4–631.0 Å² → **≤3.2 % occluded** |
| cross-model Cα RMSD: complex / A / B / core A / core B / loop | 0.90–6.07 / 0.33–0.48 / 1.89–14.44 / 0.24–0.38 / 0.44–2.10 / 0.03–0.08 Å |
| AF3 templates | chain A: **6WVJ, 7MKN** (RNAP β); chain B: **6IN7** (σ^H), **1OR7** (σ^E), **5WUQ** (SigW), **6JCY** (SigH/SigE; 155–189 of 199 aligned) |

**Figure 1** — `figures/fig1_af3_5model_confidence_and_pae.png` (3960 × 2520 px, 300 dpi): (A) ipTM/pTM/chain pTM, (B) chain pLDDT, (C) cross-chain PAE minimum, (D) A→B PAE distribution, (E) σ pLDDT profile with contact residues, (F) interface size and 5/5 core.
**Figure 2** — `figures/fig2_interface_contacts_and_residue_map.png` (3960 × 2580 px, 300 dpi): (A) chain A contact residues, (B) chain B contact residues, (C) residue-pair contact map, (D) catalytic-site distances, (E) SASA of the NADFDGD loop, (F) cross-model RMSD.
**Figure 3** — `figures/fig3_locus_synteny_and_motif_specificity.png` (4020 × 2760 px, 300 dpi): (A) five-locus synteny to scale, (B) five motif sequences aligned, (C) motif specificity 4/4 vs 0/128, (D) carrier scaffold MFKF01000180.1 σ recovery map.

### 2.3 v1.1.0 scrambled-σ negative control (5 models, seed 269009; Figure 4A–D; Appendix C)

Design: chain B = sequence-scrambled OGG51547.1 (199 aa; M1 fixed; amino-acid composition **100 % identical** to the real σ; sequence identity **7.0 %**).

| Quantity | Real σ (seed 269002) | Scrambled σ (seed 269009) |
| --- | --- | --- |
| ipTM | 0.74–0.75 | **0.21–0.23** |
| pTM | 0.84–0.85 | 0.78 |
| chain pTM A / B | 0.90 / 0.47–0.48 | 0.88 / **0.17–0.18** |
| cross-chain PAE min B→A | 2.20–2.30 Å | **17.50–18.50 Å** (summary 17.46–18.49) |
| cross-chain PAE median A→B | 15.9–17.1 Å | 25.8–26.9 Å |
| interface PAE mean over contact pairs | 14.35–16.78 Å | 24.46–25.77 Å |
| σ pLDDT, Cα mean / all-atom mean | 65.17–66.70 / 60.84–62.31 | **31.07–32.68 / 28.20–29.59** |
| contact residues A / B | 64–89 / 49–66 | **84–108 / 52–74** |
| residue pairs | 117–154 | **127–199** |
| salt bridges (≤4.0 Å) | 19–38 | **30–47** |
| side-chain polar contacts | 30–38 | 24–58 |
| 5/5 core contact residues A / B | 53 / 38 | 31 / 15 |
| contact probability max (pairs ≥ 0.5) | 0.91 (50) | **0.18 (0)** |
| R565 → σ min | 3.09–3.29 Å (salt bridge to σ D47, 5/5) | 2.64 Å in 1/5 (m0: B177 Asp OD2); 11.09–24.21 Å in 4/5 |
| loop 710–716 → σ min | 2.76–3.40 Å | **2.26–2.96 Å** |
| templates, chain B | ECF σ (6IN7, 1OR7, 5WUQ, 6JCY) | none — unrelated folds (5OYH/6SIR/6AOA nucleotide cyclase, 2QIO enoyl-ACP reductase) |

- **No interface:** the disordered scrambled σ (pLDDT 28.2–29.6; 0 % residues ≥ 70) reduces ipTM to 0.21–0.23 and contact probability to 0.18 → the v1.0.0 interface is not explained by amino-acid composition/charge alone.
- **But contact counts deceive:** the same scrambled chain still yields 127–199 residue pairs, 30–47 salt bridges (more than the real σ's 19–38) and comes 2.26–2.96 Å from the NADFDGD loop (closer than the real σ's 2.76–3.40 Å).
- **Honest limitation:** the scrambled σ is unfolded, so it is **not** a *folded* non-paired ECF σ control (one of the 128 other σ genes); that control remains unrun.

### 2.4 v1.1.0 five-body holoenzyme attempt (5 models, seed 269003; Figure 4E–F, Figure 5; Appendix D)

Chains: A mini-RNAP, B σ OGG51547.1, C/D 50-bp promoter duplex (C = `AGAAAAAAATGAACCTTTGTCTCTCCGCCGGTGTCCTGGGGCATAGAGGG`, motif at C11–35), E RNA `CAUA` (1,304 residues).

| Quantity | 5-model range (seed 269003) |
| --- | --- |
| ipTM / pTM / ranking | 0.47–0.68 / 0.77–0.81 / 0.54–0.72 |
| chain pTM A / B / C / D / E | 0.89–0.92 / 0.41–0.45 / 0.16–0.19 / 0.16–0.18 / 0.02–0.03 |
| chain pLDDT Cα: A / B | 92.72–93.56 / 64.57–67.19 |
| chain pLDDT all-atom: C / D / E | **28.86–32.41 / 29.77–32.99** / 53.97–69.31 |
| chain_pair_iptm: A–E / A–B / B–C / B–D / C–D | **0.84–0.89** / 0.31–0.71 / **0.07–0.10** / **0.07–0.10** / 0.24–0.26 |
| raw PAE min E→A / A→E | **2.80–4.80 Å** (summary 2.81–4.76) / 2.40–3.80 Å |
| raw PAE min B→C / B→D | **18.3–21.0 Å** (summary 18.28–21.05) / 18.4–20.8 Å |
| raw PAE min A→B / B→A | 3.6–8.7 Å / 2.6–9.1 Å (v1.0.0: 2.5–2.7 / 2.2–2.3 Å) |
| residue-pair contacts: A–E / A–B / B–C / B–D / A–C / A–D | 19–26 / 43–89 / 13–35 / 13–37 / 0–34 / 5–40 |
| min heavy-atom distance: A–E / A–B / B–C / B–D | **0.73–1.94** / 1.25–2.20 / **0.70–1.93** / **0.52–1.54 Å** |
| heavy-atom pairs < 2.0 Å: A–E / A–B / B–C / B–D / A–C / A–D / C–E | 1–8 / 0–2 / 1–9 / 5–23 / 0–48 / 4–12 / 0–19 |
| loop 710–716 → RNA / D716 → RNA / D714 → RNA / D712 → RNA | **1.39–1.94** / 1.39–1.94 / 1.91–3.20 / 2.56–3.91 Å |
| R677 → RNA / R936 → RNA | 1.21–2.93 / 11.48–14.46 Å |
| loop 710–716 → DNA C / DNA D | 7.44–47.50 / 8.80–49.11 Å |
| has_clash (summary JSON) | 0.0 in 5/5 — **despite** the sub-2 Å overlaps above |
| cross-model RMSD: complex 1,304 / A / B / C+D / E | 7.16–24.17 / 0.48–2.11 / 5.18–20.00 / 4.37–20.17 / 0.06–0.24 Å |

- **RNA at the catalytic loop:** pair_iptm A–E **0.84–0.89**, E→A PAE min **2.80–4.80 Å**, contacts with loop 710–716 and R677/D712/D714/D716 — but loop→RNA **1.39–1.94 Å** (atomic overlap, not a valid geometry).
- **DNA does not dock:** disordered (pLDDT **28.9–33.0**), σ–DNA pair_iptm **0.07–0.10**, B→C PAE min **18.3–21.0 Å**; when DNA comes near the protein (m2–m4) it only clashes (A–C 11–48 atom pairs < 2 Å; B–C/B–D 1–23).
- **σ interface weakens:** pair_iptm A–B 0.31–0.71 (was 0.74–0.75), PAE min A→B 3.6–8.7 Å (was 2.5–2.7 Å), residue-pair contacts 43–89 (was 117–154).
- **AF3 `has_clash` flag misses the overlaps:** 0.0 in all 5 models despite sub-2 Å inter-chain heavy-atom pairs (min 0.52–1.94 Å).

**Figure 4** — `figures/fig4_scrambled_sigma_vs_real_5body.png` (4680 × 3120 px, 300 dpi): (A) ipTM/chain pTM, (B) cross-chain PAE, (C) σ pLDDT, (D) contact counts (real vs scrambled), (E) five-body chain_pair_ipTM, (F) five-body raw PAE minimum.
**Figure 5** — `figures/fig5_fivebody_holoenzyme.png` (4680 × 3120 px, 300 dpi): (A) chain pTM, (B) chain pLDDT, (C) inter-chain minimum heavy-atom distance, (D) clashing atom pairs < 2 Å, (E) catalytic loop → RNA distances, (F) RNA per-nucleotide pLDDT.

### 2.5 v1.1.0 monomer job (5 models, seed 269001; Figure 6; Appendix F)

Chain A alone = mini-RNAP (1,001 aa; 7,761 heavy atoms), job `miniRNAP_269_A0A1F6CQV8_monomer`.

| Quantity | 5-model range (seed 269001) |
| --- | --- |
| pTM (= chain pTM) | **0.92 (5/5)** |
| ipTM / chain_pair_iptm | null (single chain) / 0.92 |
| ranking_score / has_clash / fraction_disordered | 0.92 / **0.0 (5/5)** / 0.0 |
| full-length pLDDT, Cα mean | **93.74–94.11** (≥90: 84.3–86.5 %; <70: 0.9–1.3 %) |
| full-length pLDDT, all-atom mean | **90.52–90.93** |
| NADFDGD loop 710–716 pLDDT | all-atom mean **90.45–91.40** (Cα 93.78–94.45) |
| R565 pLDDT | all-atom mean **78.88–79.20** (Cα 93.17–93.47) |
| R677 / R936 Cα pLDDT | 95.70–96.10 / 83.2–85.3 |
| D712 / D714 / D716 Cα pLDDT | 94.36–94.96 / 92.85–93.85 / 93.44–94.04 |
| PAE median / fraction < 5 Å | 4.40–4.60 Å / 54.1–57.1 % |
| monomer self Cα RMSD (5×5) | 0.35–1.00 Å (mean 0.69) |
| complex chain A self Cα RMSD (5×5) | 0.33–0.48 Å (mean 0.40) |
| monomer ↔ complex chain A Cα RMSD (5×5) | **0.93–1.89 Å** (mean 1.30) |
| monomer ↔ scrambled-complex chain A Cα RMSD (5×5) | 0.70–2.33 Å (mean 1.32) |
| monomer − complex chain A, Cα / all-atom (same convention) | **+1.9 to +2.5 / +2.6 to +3.3** |
| monomer − scrambled-complex chain A, Cα / all-atom | **+3.9 to +4.6 / +4.6 to +5.4** |
| per-residue ΔpLDDT (complex − monomer), Cα | mean −2.26; 149 residues < −5; 6 residues > +5 |

- The monomer is well folded (pTM 0.92; Cα pLDDT 93.74–94.11; all-atom 90.52–90.93) and its fold matches complex chain A at **0.93–1.89 Å** Cα RMSD — σ docks onto a pre-formed fold.
- Same-convention pLDDT comparisons: monomer is 1.9–2.5 (Cα) / 2.6–3.3 (all-atom) higher than complex chain A and 3.9–4.6 (Cα) / 4.6–5.4 (all-atom) higher than the scrambled-σ complex chain A (differences computed as monomer minus complex; Cα mean with Cα mean, all-atom with all-atom).
- **Figure 6** — `figures/fig6_monomer_vs_complex.png` (4680 × 3300 px, 300 dpi): (A) pTM, (B) full-length mean pLDDT, (C) per-residue pLDDT, (D) ΔpLDDT, (E) Cα RMSD sets, (F) catalytic residue Cα pLDDT.

- **Not run:** folded non-paired ECF σ control (one of 128), charge-reversed folded σ, Mg²⁺ model, MD, wet lab. Five models share one seed (not independent replicates).
- **Caveats (v1.0.0):** σ chain pTM 0.47–0.48; σ is 78–95 % templated on ECF σ structures; interface confidence is patchy (PAE min 2.2–2.3 Å vs median cross-chain PAE ~16 Å); σ F110 packs closely on D714/D716 carboxylates (2.76–3.40 Å; unusual; no Mg²⁺); loop stays solvent-exposed.

---

## 3. Package map

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | Full English manuscript (abstract, methods, results §3.1–3.4, limitations, references, Appendices A–E) |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab, Noto Sans/Serif KR; cover, document-info table, version history, header/footer with `업데이트` stamp, figures 1–5 and tables) |
| `README.md` | This file |
| `CITATION.cff` | Citation metadata (author: Gilboda (@gilboda1), Ph.D.; ORCID 0009-0007-7658-6561; v1.1.0 Version DOI 10.5281/zenodo.25678426; v1.0.0 Version DOI 10.5281/zenodo.25677122; Concept DOI 10.5281/zenodo.25677121) |
| `NOTICE.md` | Attribution, AI-collaboration notice, prior-work respect, AF3 terms, what the package does NOT claim |
| `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | MIT (code) · CC BY 4.0 (text, tables, figures) · AlphaFold Server Output Terms of Use (verbatim) |
| `inputs/` | 4 AF3 job-request JSONs (all run: complex 269002, scrambled 269009, five-body 269003, monomer 269001), `MINIRNAP_269_sequences_verified.fasta`, `MINIRNAP_269_sequence_metadata.json`, `README_inputs.md` |
| `scripts/00_verify_phase1_audit.py` | Phase 1 re-verification (carrier GenBank parse, 4-genome synteny + motif specificity, active site, TM, mobility, ledger) → `results/phase1_verification.json` |
| `scripts/01_analyze_af3_5models.py` | Recomputes all v1.0.0 5-model metrics, contacts, SASA, RMSDs, template hits → `results/af3_5model_table.csv/.json`, `af3_summary.json`, `template_hits.json`, `verified_numbers.json` |
| `scripts/02_make_fig1_af3_confidence_pae.py` | Figure 1 |
| `scripts/03_make_fig2_interface_contacts.py` | Figure 2 |
| `scripts/04_make_fig3_locus_motif.py` | Figure 3 |
| `scripts/05_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` (needs Noto KR fonts in `reports/assets/fonts/`) |
| `scripts/06_analyze_af3_v11_scrambled_5body.py` | v1.1.0 scrambled-σ control + five-body job → `results/af3_scrambled_table.csv/.json`, `af3_scrambled_summary.json`, `af3_5body_table.csv/.json`, `af3_5body_summary.json`, `v11_verified_numbers.json` |
| `scripts/07_make_fig4_v11.py` | Figures 4 and 5 |
| `scripts/08_analyze_af3_v11_monomer.py` | v1.1.0 monomer job → `results/af3_monomer_table.csv/.json`, `af3_monomer_summary.json`, `v11_monomer_verified.json` |
| `scripts/09_make_fig6_monomer.py` | Figure 6 |
| `scripts/README.md` | Script execution notes and metric definitions |
| `results/af3_5model_table.csv` / `.json` | 69 columns × 5 models (v1.0.0); nested JSON with contact residue matrices, residue-pair matrix, catalytic geometry, RMSDs, template hits |
| `results/af3_summary.json` · `template_hits.json` · `verified_numbers.json` | v1.0.0 ranges, core, RMSD summary, template hits, headline numbers and table SHA-256 |
| `results/af3_scrambled_table.csv` / `.json` · `af3_scrambled_summary.json` | v1.1.0 scrambled-σ negative control (5 models): per-model table + summary, core, RMSD, template hits |
| `results/af3_5body_table.csv` / `.json` · `af3_5body_summary.json` | v1.1.0 five-body holoenzyme attempt (5 models): pairwise chain metrics, contacts, clashes, catalytic geometry, RMSD |
| `results/v11_verified_numbers.json` | v1.1.0 headline numbers, job-request & sequence checks, SHA-256 of the four new tables |
| `results/af3_monomer_table.csv` / `.json` · `af3_monomer_summary.json` · `v11_monomer_verified.json` | v1.1.0 monomer job (5 models): pTM, pLDDT (Cα and all-atom), loop/R565 pLDDT, PAE stats, RMSD vs complex, profile |
| `results/phase1_verification.json` | Carrier CDS checks, 4-genome synteny and motif specificity, active site, TM, mobility, prior-audit ledger, checks summary |
| `figures/` | fig1–fig6 — each `.png` (300 dpi) and `.pdf` |

Raw AF3 outputs are **not** in this package (AlphaFold Server Output Terms of Use). The analysis scripts default to `../../../research/minirnap-269/af3_miniRNAP_sigma`, `.../af3_sigma_scrambled` and `.../af3_sigma_DNA_RNA4` (`--af3-root`, `--scrambled-root`, `--fivebody-root` to override).

---

## 4. Reproduction

```bash
cd publish/minirnap269-sigma-audit
python3 scripts/00_verify_phase1_audit.py
python3 scripts/01_analyze_af3_5models.py
python3 scripts/02_make_fig1_af3_confidence_pae.py
python3 scripts/03_make_fig2_interface_contacts.py
python3 scripts/04_make_fig3_locus_motif.py
python3 scripts/06_analyze_af3_v11_scrambled_5body.py
python3 scripts/07_make_fig4_v11.py
python3 scripts/08_analyze_af3_v11_monomer.py
python3 scripts/09_make_fig6_monomer.py
python3 scripts/05_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24` (see `requirements.txt`). Scripts 00, 01, 06 and 08 read the raw inputs from `../../../research/minirnap-269/` (data, genomes, Phase 1 results, AF3 output) — not redistributed here.

---

## 5. Limitations in one paragraph

The #269 hypothesis passes a **locus- and motif-level** re-verification (5/5 synteny, GAAC-N16-GTGTC in 4/4 paired σ vs 0/128 other ECF-size σ, 12/12 catalytic residues, in-house TM 0.929 vs 6ALH — gap-sensitive), and the missing paired σ is recovered as OGG51547.1 (199 aa). The v1.0.0 AF3 complex is a **moderate, patchy structural hypothesis**: ipTM 0.74–0.75, a 2.2–2.3 Å PAE minimum at σ-B49–A578, a 5/5 core of 53 A + 38 B residues (80 pairs) dominated by salt bridges, R565–D47, and a σ surface reaching the rim of the `NADFDGD` loop (D716 2.76–5.60 Å; loop occlusion ≤3.2 %) — but σ chain pTM 0.47–0.48 and pLDDT 65–67, a template-driven σ fold, a median cross-chain PAE of ~16 Å and an unusual F110–carboxylate contact. The v1.1.0 **scrambled-σ control** (composition-identical, unfolded; seed 269009) removes the interface (ipTM 0.21–0.23; B→A PAE min 17.5–18.5 Å; contact probability 0.18) yet still makes 127–199 residue pairs, 30–47 salt bridges and 2.26–2.96 Å approach to the NADFDGD loop — showing that composition/charge alone is not the explanation and that contact counts alone cannot be used as evidence, while a *folded* non-paired ECF σ control remains unrun. The v1.1.0 **five-body holoenzyme attempt** (seed 269003; + 50-bp promoter duplex + `CAUA` RNA) places RNA on the catalytic loop (pair_iptm A–E 0.84–0.89; E→A PAE min 2.80–4.80 Å) but with 1.39–1.94 Å overlaps, leaves the DNA disordered and undocked (pLDDT 28.9–33.0; σ–DNA pair_iptm 0.07–0.10; PAE min 18.3–21.0 Å), weakens the σ interface (pair_iptm A–B 0.31–0.71), and carries sub-2 Å inter-chain overlaps that AF3's `has_clash = 0.0` flag does not report. The v1.1.0 **monomer** job (seed 269001) is a well-folded mini-RNAP (pTM 0.92; Cα pLDDT 93.74–94.11; all-atom 90.52–90.93; loop 710–716 all-atom 90.45–91.40; R565 78.88–79.20) whose fold matches complex chain A at 0.93–1.89 Å Cα RMSD; adding the real σ lowers mini-RNAP mean pLDDT by 1.9–2.5 (Cα) / 2.6–3.3 (all-atom) and the scrambled σ by 3.9–4.6 / 4.6–5.4. There are still **no wet-lab data**, no *folded* non-paired ECF σ control, and the conjecture's large-scale statistics remain **[미확인]**.

---

**Suggested citation:** Gilboda (@gilboda1), Ph.D. *An independent computational audit of Claude Conjecture #269: β/β′-fused miniature RNA polymerase paired with an ECF σ factor — five-locus synteny, promoter-motif specificity (4/4 vs 0/128), GenBank recovery of the paired σ OGG51547.1, a five-model AlphaFold Server complex, a scrambled-σ negative control, a five-body holoenzyme attempt and a monomer fold (20 AF3 models, 4 jobs).* Version 1.1.0 (published), 2026-12-27 (업데이트: 2026-12-27 15:52 KST). Zenodo v1.1.0 Version DOI [10.5281/zenodo.25678426](https://doi.org/10.5281/zenodo.25678426) (Concept DOI [10.5281/zenodo.25677121](https://doi.org/10.5281/zenodo.25677121); record <https://zenodo.org/records/25678426>); GitHub Release v1.1.0 (<https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.1.0>). v1.0.0 (history): Zenodo Version DOI [10.5281/zenodo.25677122](https://doi.org/10.5281/zenodo.25677122) (record <https://zenodo.org/records/25677122>); GitHub Release v1.0.0 (<https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.0.0>); ORCID 0009-0007-7658-6561.
