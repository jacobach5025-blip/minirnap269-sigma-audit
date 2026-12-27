# An independent computational audit of Claude Conjecture #269: β/β′-fused miniature RNA polymerase paired with an ECF σ factor — five-locus synteny, promoter-motif specificity (4/4 vs 0/128), GenBank recovery of the paired σ OGG51547.1, a five-model AlphaFold Server complex, a scrambled-σ negative control, a five-body holoenzyme attempt and a monomer fold (20 AF3 models, 4 jobs)

**업데이트: 2026-12-27 15:52 KST** · **Version 1.1.0 — published (Release v1.1.0 · Zenodo record 25678426)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.1.0 (published): GitHub [jacobach5025-blip/minirnap269-sigma-audit](https://github.com/jacobach5025-blip/minirnap269-sigma-audit), Release [`v1.1.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.1.0); Zenodo record [25678426](https://zenodo.org/records/25678426) (v1.1.0 Version DOI [10.5281/zenodo.25678426](https://doi.org/10.5281/zenodo.25678426), Preprint)** · **v1.0.0 (history): Release [`v1.0.0`](https://github.com/jacobach5025-blip/minirnap269-sigma-audit/releases/tag/v1.0.0); Zenodo record [25677122](https://zenodo.org/records/25677122) (v1.0.0, Preprint)**

**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**DOI (v1.1.0, published):** [10.5281/zenodo.25678426](https://doi.org/10.5281/zenodo.25678426) (v1.1.0 Version DOI; Concept DOI [10.5281/zenodo.25677121](https://doi.org/10.5281/zenodo.25677121) — the Concept DOI resolves to the latest Zenodo version; Zenodo record <https://zenodo.org/records/25678426>). **v1.0.0 (history):** [10.5281/zenodo.25677122](https://doi.org/10.5281/zenodo.25677122) (Zenodo record <https://zenodo.org/records/25677122>).

**Conjecture audited:** Claude Conjecture #269, *"A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase"*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/269> (status `conjecture`, Open; page `content_sha256 1018a30d…9400e00`).

**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`).

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed in this package. Only derived statistics (scores, distances, contact lists, SASA, RMSDs) are reported.

---

## Abstract

**Background.** Claude Conjecture #269 (Version 3, 2026-12-17) proposes that diverse bacteria carry a ~1,000-residue **β/β′-fused miniature RNA polymerase (mini-RNAP)** encoded immediately beside an **ECF σ factor**, and that the pair is a transcription-related system rather than a conventional RNA polymerase. The conjecture reports genome-wide statistics (241 species, 257 homologs, 2,072 homologs in a contact analysis), a candidate promoter motif `GAAC-N15–17-GTGTC`, and an AlphaFold DB model with TM-score 0.94 to *E. coli* β+β′. Its Data list (13 UniProt entries) does **not** include the σ factor of the modelled, uncultured carrier genome.

**Methods.** Two phases, both local and computational. *Phase 1 (re-verification):* (i) re-derivation of the carrier locus from GenBank `MFKF01000180.1` (11,035 bp; Candidatus Handelsmanbacteria bacterium RIFCSPLOWO2_12_FULL_64_10, PRJNA288027); (ii) synthetic and motif analysis of four carrier genomes (NCBI Datasets packages: GCF_003574315.2, GCA_021371935.1, GCA_039679645.1, GCA_057547955.1); (iii) motif specificity scan of all ECF-size σ genes (annotated sigma product, 140–320 aa) in those four genomes; (iv) active-site mapping, an in-house multi-start structure alignment to *E. coli* RNAP (PDB 6ALH), a ±20 kb mobility-gene scan, and a scoped prior-audit ledger. *Phase 2 (AlphaFold Server, AF3):* one job × five models — `miniRNAP269_sigma`, seed `269002`, chain A = mini-RNAP (A0A1F6CQV8 / OGG51546.1, 1,001 aa) + chain B = the paired ECF σ recovered here (OGG51547.1, 199 aa) = **1,200 aa**. All metrics (ipTM, pTM, chain pTM, cross-chain PAE, pLDDT, interface contacts, catalytic-site geometry, SASA, cross-model Kabsch Cα RMSD, AF3 template hits) were recomputed from the raw AF3 output in Python. *v1.1.0 adds three further AF3 jobs* (Phase 2 total: **4 jobs, 20 models**): (ii) a **scrambled-σ negative control** (`miniRNAP269_sigma_scrambled`, seed `269009`; chain B = sequence-scrambled OGG51547.1, M1 fixed, amino-acid composition 100 % identical, sequence identity 7.0 %); (iii) a **five-body holoenzyme attempt** (`miniRNAP269_sigma_DNA_RNA4`, seed `269003`; + 50-bp promoter duplex chains C/D with `GAAC-N16-GTGTC` at C11–35 + 4-nt RNA `CAUA`, chain E); (iv) a **monomer** job (`miniRNAP_269_A0A1F6CQV8_monomer`, seed `269001`; chain A only, 1,001 aa). The same definitions were recomputed for every model, plus inter-chain heavy-atom overlap counts (<2.0 Å) and same-convention pLDDT comparisons (Cα mean and all-atom mean).

**Results.** (1) **Carrier σ recovery.** The paired σ of the modelled carrier is present in the same scaffold `MFKF01000180.1`: **A3F84_11335 = OGG51547.1, 199 aa**, on the same (minus) strand, separated from the mini-RNAP CDS (A3F84_11330 = OGG51546.1 = A0A1F6CQV8, 1,001 aa) by a **1-nt gap** (position 10,238), with the motif `GAACCTTTGTCTCTCCGCCGGTGTC` at −45..−21 of its start codon. UniProt A0A1F6CQV8 itself is **deleted** ("Not part of a reference proteome"; UniParc UPI0008C55A8F) and is recovered through GenBank OGG51546.1. (2) **Synteny 5/5.** In all five loci the ECF σ gene is immediately upstream of the mini-RNAP in the transcription direction, on the same strand, with a 1–4 bp overlap (4/5) or 1-nt gap (carrier); all five carry the `GAAC-N16-GTGTC` motif (−47, −47, −47, −67, −45). (3) **Motif specificity 4/4 vs 0/128.** Among **132** ECF-size σ genes annotated in the four genomes, the strict motif occurs in exactly **4** — all four paired σ genes — and in **0/128** other σ genes (no spacer-variant-only hits). Ordinary RNAP β, β′ and α subunits are present in 4/4 genomes (ω annotated in 3/4); no mobility gene within ±20 kb (0/4). (4) **Active site 12/12.** The A0A1F6CQV8 sequence carries all 12 catalytic residues of *E. coli* β/β′ identical (β′ R677, N710, D712, D714, D716, R936; β E287, D288, K309, K317, R350, H425), the `NADFDGD` loop at 710–716, and the σ-facing pattern R275→A562 (absent), R278→R565 (retained), E295→A582 (absent). (5) **Structure.** In-house multi-start TM-score of the AlphaFold DB model `AF-A0A1F6CQV8-F1` v6 versus 6ALH is **0.929** (987 pairs, median Cα distance 1.70 Å; gap-sensitive: 0.600 at gap −0.5). (6) **AF3 complex (5 models).** ipTM **0.74–0.75**, pTM **0.84–0.85**, has_clash 0.0 (5/5); cross-chain PAE minimum **2.20–2.30 Å** (σ→mini-RNAP, at σ-B49–A578 in 5/5) and 2.50–2.70 Å (A→B); mini-RNAP pLDDT **91.57–91.84**; **σ pLDDT 65.17–66.70, σ chain pTM 0.47–0.48**. Interface (≤4.5 Å heavy atom): 64–89 residues on A and 49–66 on B per model (5/5 core: **53 A, 38 B**; 80 residue pairs in 5/5); min backbone distance 2.48–3.12 Å; 19–38 salt bridges and 30–38 side-chain polar contacts per model; only 1–3 backbone H-bonds. The σ docks at the **rim of the NADFDGD loop**: D712/D714/D716 carboxylates are 2.76–5.60 Å from σ atoms (D712 3.54–4.31, D714 3.69–5.07, D716 2.76–5.60 Å; σ F110 packs against D714/D716), R677 is 2.46–5.61 Å away, and the retained R565 forms a salt bridge with σ D47 (3.09–3.29 Å); the loop stays solvent-exposed (SASA 617.4–631.0 Å² vs 637.9 Å² unbound; ≤3.2 % occluded). However, the interface PAE over all contact pairs averages **14.4–16.8 Å** (median 15.5–17.8 Å), the cross-chain PAE distribution has a median of 15.9–17.1 Å, and σ's C-terminal half re-orients across models (chain B RMSD up to 14.4 Å; chain A 0.33–0.48 Å; core interface A 0.24–0.38 Å). (7) **AF3 template hits.** Chain A was templated on bacterial RNAP β subunits (6WVJ, 7MKN); chain B on ECF σ structures (6IN7 σ^H, 1OR7 σ^E, 5WUQ SigW, 6JCY SigH/SigE; 155–189 of 199 residues aligned). (8) **Prior-audit ledger.** No prior independent audit of #269 was found in the searched public indexes (**0 teams**; GitHub API, Zenodo API, Europe PMC, web search, EvoMeter snapshot; X not searched — **[미확인]**). This is not a priority claim. (9) **Scrambled-σ negative control (5 models, seed 269009).** ipTM **0.21–0.23**, pTM 0.78, σ chain pTM **0.17–0.18**, cross-chain PAE minimum **17.50–18.50 Å**, interface PAE mean 24.46–25.77 Å, σ pLDDT **28.20–29.59** (all-atom mean; Cα mean 31.07–32.68; 0 % ≥70), contact probability max 0.18 (0 pairs ≥0.5); template hits fall on non-σ folds (5OYH/6SIR/6AOA nucleotide cyclase, 2QIO enoyl-ACP reductase). Yet the disordered σ chain still yields 84–108 A / 52–74 B contact residues, **127–199 residue pairs** and **30–47 salt bridges** (more than the real σ's 19–38) and approaches 2.26–2.96 Å from the NADFDGD loop (closer than the real σ's 2.76–3.40 Å); R565 contacts it in 1/5 models only (m0: B177 Asp OD2, 2.64 Å — not the real σ D47). The control rejects "composition/charge random sticking" as the explanation of the v1.0.0 interface (identical composition and charge gave ipTM 0.21–0.23), but, because the scrambled σ is unfolded, it is **not** a folded non-paired ECF σ control; contact counts alone would mislead. (10) **Five-body holoenzyme attempt (5 models, seed 269003).** ipTM 0.47–0.68, pTM 0.77–0.81; RNA↔mini-RNAP **pair_iptm A–E 0.84–0.89**, E→A PAE min **2.80–4.80 Å** (summary 2.81–4.76), RNA contacting the catalytic loop (710–716), R677 and D712/D714/D716 — but with impossible geometry (loop→RNA **1.39–1.94 Å**; 1–8 heavy-atom pairs <2 Å). The 50-bp promoter DNA is disordered (pLDDT **28.9–33.0**), does not dock on σ (pair_iptm **B–C/B–D 0.07–0.10**; raw PAE min **18.3–21.0 Å**), and the σ–mini-RNAP interface weakens (pair_iptm A–B 0.31–0.71 vs 0.74–0.75; raw PAE min A→B 3.6–8.7 Å); `has_clash` is 0.0 in all 5 yet inter-chain heavy-atom pairs <2.0 Å occur (B–D 5–23, A–C 0–48, B–C 1–9, A–E 1–8). (11) **Monomer job (5 models, seed 269001).** pTM **0.92 (5/5)**, has_clash 0.0 (5/5); full-length mean pLDDT **90.52–90.93 (all-atom) / 93.74–94.11 (Cα)**; NADFDGD loop 710–716 all-atom mean **90.45–91.40**, R565 all-atom mean **78.88–79.20** (Cα 93.17–93.47). The monomer fold matches complex chain A (Cα RMSD **0.93–1.89 Å** over 1,001 Cα; monomer self-RMSD 0.35–1.00 Å); adding the real σ lowers mini-RNAP mean pLDDT by **1.9–2.5 (Cα) / 2.6–3.3 (all-atom)** and adding the scrambled σ by **3.9–4.6 (Cα) / 4.6–5.4 (all-atom)** (same-convention comparisons; monomer minus complex).

**Conclusions.** The independently testable core of #269 is reproducible: 5/5 locus pairing, a tightly specific promoter-like motif (4/4 paired vs 0/128 other σ), a 12/12 catalytic site, and a β/β′-like fold (TM 0.93). The new AF3 complex places the paired σ against a basic, charged surface patch that reaches the rim of the `NADFDGD` loop and the retained R278-equivalent (R565), but the σ fold itself is low-confidence (chain pTM 0.47–0.48, pLDDT 65–67), the interface is confident only at one patch (PAE minimum 2.2–2.3 Å vs median cross-chain PAE ~16 Å), the σ chain is template-driven, and, in v1.0.0, no negative control, no promoter-DNA/RNA complex and no wet-lab test were available. v1.1.0 adds a sequence-scrambled σ control (identical composition, disordered; ipTM 0.21–0.23) that removes the interface — showing the v1.0.0 signal is not pure composition/charge sticking, while a *folded* non-paired ECF σ control remains unrun — a five-body DNA/RNA attempt that places RNA at the active loop but with sub-2 Å overlaps, fails to dock the promoter DNA (σ–DNA pair_iptm 0.07–0.10; DNA pLDDT 28.9–33.0) and weakens the σ interface, and a monomer fold (pTM 0.92; Cα pLDDT 93.74–94.11) that matches complex chain A (Cα RMSD 0.93–1.89 Å) with a small pLDDT shift on σ addition. The complex is therefore a **hypothesis-generating structural observation**, not evidence of transcription, σ binding or catalysis. Large-scale statistics of the conjecture (241 species, 2,072 homologs, dN/dS, contact-rank percentiles) were **not reproduced [미확인]**.

**Keywords:** Claude Conjecture #269 · mini-RNAP · β/β′ fusion · ECF sigma factor · OGG51547.1 · OGG51546.1 · A0A1F6CQV8 · GAAC-N16-GTGTC · synteny · AlphaFold Server · AF3 · interface · PAE · NADFDGD · active site · Ktedonobacterales · Handelsmanbacteria · scrambled-σ negative control · five-body holoenzyme · RNA · promoter DNA

---

## 1. Introduction

### 1.1 What Conjecture #269 claims

Claude Conjecture #269 (Version 3, released 2026-12-17T16:21:39Z; status `conjecture`, Open — no "Being tested" / "Grant in review" label at the time of audit) is titled *"A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase"* [1]. Its load-bearing claims, re-stated from the page text, are:

| # | Claim of #269 (Version 3) | Numbers quoted |
| --- | --- | --- |
| C1 | A GTDB r232 scan finds β/β′-fused miniature homologs (~1,040 aa) in **241 species** (257 homologs of 199,923 representative genomes); they do not replace the ordinary β/β′ (53/53 single-contig genomes keep ordinary subunits). | 241 · 257 · ~1,040 vs 2,749 aa · 53/53 |
| C2 | In 8 phyla, an ECF σ gene lies within 3 genes upstream of the miniature homolog (161/167; upstream σ in 207/212 species). Candidate promoter motif `GAAC-N15–17-GTGTC` is present upstream of **21/22 paired σ** and **0/57 unpaired σ**. | 161/167 · 207/212 · 21/22 · 0/57 |
| C3 | The metal-binding aspartates D462/D464 are retained in 2,054/2,072 (99.1 %); 12 active-site residues are conserved; dN/dS 0.12–0.23 (18 genera); RNA-contacting residues >100th percentile, template-contacting 23 % (YonO 99.8 %); β flap, lobe 2 and trigger loop are missing while the bridge helix and both DPBB domains are retained. | 2054/2072 · 12 residues · dN/dS 0.12–0.23 |
| C4 | The AlphaFold DB model has **TM-score 0.94** to *E. coli* β+β′; the coiled-coil residues R275 and E295 are absent in 191/191 homologs while R278 is usually retained; OpenDDE docking of σ is nonspecific (3 of 9 negative controls also dock). | 0.94 · 191/191 · 8.3–15.7 vs 3.5–4.8 Å |
| C5 | In 53 single-contig genomes no recombinase/conjugation gene lies within 20 kb; no viral homolog in IMG/VR (0/255; YonO 428/500); synteny 36th percentile (P = 0.022). | 0/255 · 36th percentile |
| F1/F2 | Follow-ups: does the mini-RNAP synthesise a primer for the σ-dependent promoter, or do its amino acids specify an RNA sequence? | — |

The conjecture page also lists explicit limitations (e.g., *"Pairing does not establish polymerase function, because the homolog's position also fits an anti-sigma-like protein"*; *"Conservation does not establish RNA synthesis"*; *"The match to E. coli is not independent evidence, because AlphaFold may have based its model on related polymerase subunits"*; *"The predicted sigma docking was nonspecific"*) [1].

### 1.2 What this audit adds

This package is a **local, independent computational audit** of #269. It does four things the conjecture page did not or could not supply from its own data list:

1. **Re-derivation, not just re-reading.** The carrier locus (`MFKF01000180.1`) is re-parsed from the GenBank record and re-translated; the four carrier genomes are re-scanned for synteny and for motif specificity of all ECF-size σ genes; the active site is checked on the sequence; the TM-score is recomputed with an independent implementation and reported with its gap-sensitivity.
2. **Recovery of the missing paired σ.** The 13 UniProt entries in the conjecture's Data list omit the σ of the modelled carrier (A0A1F6CQV8). We show it is present in the same scaffold as **OGG51547.1** (A3F84_11335, 199 aa) and use it — not a homolog from another species — as the pairing partner in Phase 2.
3. **The first AF3 complex model of this system in the searched public record** (one job, five models, seed 269002): a 1,200-aa mini-RNAP:σ complex, with every reported metric recomputed from raw AF3 output.
4. **A scoped prior-audit ledger** and an explicit self-falsification section.

**v1.1.0 adds three AF3 jobs** (15 more models): (5) a **scrambled-σ negative control** (seed 269009; chain B = sequence-scrambled OGG51547.1, M1 fixed, identical amino-acid composition, 7.0 % identity); (6) a **five-body holoenzyme attempt** (seed 269003; mini-RNAP + σ + 50-bp promoter duplex C/D + 4-nt RNA `CAUA`, chain E); and (7) a **monomer** (seed 269001; mini-RNAP chain A alone, 1,001 aa). All are recomputed with the same metric definitions, plus inter-chain heavy-atom overlap counts (<2.0 Å) and same-convention pLDDT comparisons.

**What this audit does not do:** it does not reproduce the conjecture's large-scale statistics (GTDB r232 scan, 2,072 homologs, dN/dS, contact-rank percentiles, IMG/VR viral scan, synteny-percentile statistics) — all marked **[미확인]** below; it does not run a *folded* non-paired ECF σ control; the v1.1.0 five-body job is a static AF3 attempt, not a validated DNA/RNA complex (see §3.4, §4); and it performs no wet-lab experiment.

### 1.3 Scoped prior-audit ledger (0 teams)

Searches were run on 2026-12-27 (snapshot 11:39 KST; live re-checks 12:00–12:30 KST) and stored in `research/minirnap-269/results/novelty_ledger.json`; the summary is reproduced in `results/phase1_verification.json → prior_audit_ledger`.

| Source (2026-12-27) | Query | Result |
| --- | --- | --- |
| GitHub repository search API | `"miniature RNA polymerase"`, `"mini-RNAP"`, `"conjecture 269"`, `"genome-gazing 269"`, `"fused beta" "RNA polymerase" sigma`, `genome-gazing` | 0 relevant (1 unrelated WOWII graph repo; 8 genome-gazing repos on other conjectures) |
| Zenodo API | `Claude Conjectures` (36 records, top 25 inspected), `miniature RNA polymerase`, `ECF sigma RNA polymerase` | no #269 audit; Hubbs record 25456726 = 44 genetic-code + C25 + C26; leaderboard snapshot has no 269 entry |
| Europe PMC | `"Claude Conjecture"` (0), `"miniature RNA polymerase"` (0), `ECF sigma factor fused RNA polymerase` (426, none on #269) | none |
| General web search | #269-specific queries | aggregators/guides only (atomgrants grant listing, note.com guide, bbuchfink wiki, mirrors, Anthropic pages) |
| EvoMeter snapshot | grep `269` | 0 |
| Scouting snapshot (11:39 KST) | hubs, Zenodo, GitHub, Europe PMC, PostPrint, web | 0 teams |

**Verdict:** no prior independent audit found in the searched public indexes (**0 teams**). This is **not a priority claim**; X was not searched **[미확인]**.

---

## 2. Methods

### 2.1 Phase 1 — re-verification (script `scripts/00_verify_phase1_audit.py`)

*Inputs (not redistributed; read from the research folder):* GenBank `MFKF01000180.1` (`carrier_MFKF_scaffold.gb`, 11,035 bp); NCBI Datasets genome packages for GCF_003574315.2 (*Capsulimonas corticalis*, complete), GCA_021371935.1 (bacterium, PRJNA743546), GCA_039679645.1 (Armatimonadota, PRJNA743546), GCA_057547955.1 (Ktedonobacterales Z4_9, RIKEN); AlphaFold DB model `AF-A0A1F6CQV8-F1` v6 PDB; UniProt deletion record `uniprot_A0A1F6CQV8_inactive.json`; the Phase 1 analysis JSONs.

*Recomputed here:*

- **Carrier locus arithmetic.** Parse the GenBank record; extract CDS coordinates, strands and translations of A3F84_11330 and A3F84_11335; compare translations with the package FASTA (`inputs/MINIRNAP_269_sequences_verified.fasta`); compute the intergenic gap; take the 250 nt upstream of the σ start codon (own strand) and search `GAAC.{15,17}?GTGTC`; report the motif position relative to the σ start codon.
- **Synteny in four genomes.** For each genome package, find the mini-RNAP homolog as the top 5-mer-containment hit among proteins ≥400 aa; take the gene immediately upstream in the transcription direction (same or opposite strand); record strand, gap/overlap, and the 250-nt upstream motif of that σ gene.
- **Motif specificity.** For every CDS with a sigma product annotation and a protein length 140–320 aa (ECF-size), extract the 250 nt upstream on its own strand and test the strict motif (`GAAC.{15,17}?GTGTC`) and a relaxed variant (`GAAC.{14,19}?GTGTC`). Count hits among paired σ genes versus all other σ genes.
- **Ordinary RNAP subunits.** Search CDS product names for RNA polymerase subunit beta (not beta′), beta′, alpha, omega.
- **Mobility scan.** Within ±20 kb of the mini-RNAP:σ pair, search CDS product names for `transposase|recombinase|conjug|integrase|phage|mobiliz|relaxase`.
- **Active site.** Check the 12 catalytic positions and the σ-facing pattern directly on the 1,001-aa sequence; read the per-homolog DxDxD retention from the saved Phase 1 motif-mapping result.
- **Structure TM.** Report the saved in-house multi-start TM (Kabsch + DP, gap −0.05) of `AF-A0A1F6CQV8-F1` v6 versus 6ALH, its pair count and median Cα distance, the gap −0.5 sensitivity value, and AFDB model pLDDT statistics.
- **Prior-audit ledger.** Read the saved ledger and list its sources.

### 2.2 Phase 2 — AlphaFold Server complex (job `miniRNAP269_sigma`, seed 269002)

*Inputs:* `inputs/af3_miniRNAP_269_ECFsigma_complex.json` — one job, `dialect: alphafoldserver`, `version: 3`, `modelSeeds: ["269002"]`, chain A = mini-RNAP (A0A1F6CQV8 / OGG51546.1, 1,001 aa), chain B = ECF σ (OGG51547.1, 199 aa), both `useStructureTemplate: true`. The submitted job request (`*_job_request.json`) was verified to match the input JSON (seed, name, both sequences, lengths 1,001 + 199 = 1,200 aa).

*AF3 output:* five models (`model_0`…`model_4`), each with `summary_confidences_*.json`, `full_data_*.json` (1,200 × 1,200 PAE and contact-probability arrays, token-level pLDDT) and `model_*.cif` (9,429 heavy atoms: 7,761 chain A, 1,668 chain B); four template hits per chain (`templates/*_query_to_hit.json` + CIFs).

*Recomputed by `scripts/01_analyze_af3_5models.py` (definitions):*

| Quantity | Definition |
| --- | --- |
| ipTM, pTM, ranking_score, has_clash, fraction_disordered, chain_ptm, chain_iptm, chain_pair_iptm, chain_pair_pae_min | read verbatim from `summary_confidences_*.json` |
| cross-chain PAE minimum | min of the full PAE matrix in each direction (rows A × cols B; rows B × cols A); location recorded |
| interface PAE | mean/median/min/max of the PAE sub-matrix over residue pairs in heavy-atom contact (≤4.5 Å) in that model |
| cross-chain PAE distribution | fractions of all 199 × 1,001 A→B token pairs with PAE <5, <10, <20 Å; median |
| pLDDT (Cα) | `B_iso_or_equiv` of Cα atoms; chain means, min/max, fraction ≥90 / ≥70, interface vs non-interface mean |
| contact residue (primary definition) | residue with ≥1 heavy atom ≤4.5 Å from any heavy atom of the other chain (same convention as the #306 package) |
| residue-pair contact | (resA, resB) with minimum heavy-atom distance ≤4.5 Å |
| side-chain polar contact | side-chain N/O atom pair (one per chain) ≤3.5 Å |
| salt bridge | oppositely charged side-chain groups (Asp/Glu O vs Arg/Lys/His N) with any atom pair ≤4.0 Å |
| backbone H-bond | inter-chain backbone N/O pair ≤3.5 Å |
| active-site accessibility | Shrake–Rupley SASA (128 sphere points; radii C 1.70, N 1.55, O 1.52, S 1.80 Å) of loop 710–716 and of the D712/D714/D716 side chains (CG/OD1/OD2); the same calculation on the unbound AFDB model (chain A alone, 7,761 heavy atoms) |
| catalytic-site distance | nearest σ heavy-atom distance from the carboxylate atoms of D712/D714/D716, the guanidinium of R677 and R936, and the side chain of R565 (R278-equivalent) |
| cross-model reproducibility | Kabsch Cα RMSD over all 5×5 model pairs for: complex (1,200 Cα), chain A, chain B, 5/5 core interface A (53), core interface B (38), catalytic loop 710–716 (7) |
| AF3 template hits | `templates/*_query_to_hit.json`: aligned residue count, query range, template range; PDB id and description parsed from the template CIF |

**Not run in v1.0.0:** the monomer job (seed 269001) and the promoter-DNA/RNA job (seed 269003) prepared in `inputs/`; no negative-control σ; no Mg²⁺-containing model; no molecular dynamics; no wet-lab work.

### 2.3 v1.1.0 — three additional AF3 jobs (scrambled-σ control, five-body holoenzyme, monomer)

| Job name (seed) | Chains | Models | Purpose |
| --- | --- | ---: | --- |
| `miniRNAP269_sigma` (269002) — v1.0.0 | A mini-RNAP 1,001 aa + B σ OGG51547.1 199 aa (1,200 aa) | 5 | main complex |
| `miniRNAP269_sigma_scrambled` (269009) — new | A mini-RNAP + B **sequence-scrambled σ** 199 aa (1,200 aa) | 5 | negative control |
| `miniRNAP269_sigma_DNA_RNA4` (269003) — new | A mini-RNAP + B σ + **C/D 50-nt promoter duplex** (C = `AGAAAAAAATGAACCTTTGTCTCTCCGCCGGTGTCCTGGGGCATAGAGGG`, `GAAC-N16-GTGTC` at C11–35; D = complement) + **E RNA `CAUA`** (1,304 residues) | 5 | five-body holoenzyme attempt |
| `miniRNAP_269_A0A1F6CQV8_monomer` (269001) — new | A mini-RNAP alone (1,001 aa; 7,761 heavy atoms) | 5 | monomer fold (σ-free reference) |

- *Inputs:* `inputs/af3_miniRNAP_269_ECFsigma_scrambled.json`, `inputs/af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json` (the latter was prepared under the name `miniRNAP_269_A0A1F6CQV8_sigma_promoterDNA_RNA4` and submitted to AlphaFold Server as `miniRNAP269_sigma_DNA_RNA4`; sequences identical) and `inputs/af3_miniRNAP_269_monomer.json`. `scripts/06_analyze_af3_v11_scrambled_5body.py` and `scripts/08_analyze_af3_v11_monomer.py` verified job name, seed and all chain sequences against the submitted `*_job_request.json` files (all match).
- *Scrambled σ design:* the 199-aa sequence of OGG51547.1 was scrambled with its first residue (M1) fixed; the amino-acid composition is **100 % identical** to the real σ (Counter equality) and the sequence identity is **7.0 %** (14/199). It is a sequence-level control, not a fold-level one (see §4.1).
- *Definitions:* identical to §2.2 (contact ≤ 4.5 Å heavy atom; residue-pair contact ≤ 4.5 Å; side-chain polar ≤ 3.5 Å; salt bridge ≤ 4.0 Å; backbone H-bond ≤ 3.5 Å; Shrake–Rupley SASA). Added for v1.1.0: (i) **all-atom mean pLDDT** per chain (mean of mmCIF `B_iso_or_equiv` over all heavy atoms, equal to `full_data.atom_plddts` per chain) — for protein chains both Cα mean and all-atom mean are reported (for the v1.0.0 job only Cα mean was reported); (ii) **severe-overlap count** — inter-chain heavy-atom pairs < 2.0 Å (and < 1.0 Å); (iii) for the five-body job, every unordered chain pair X–Y (minimum heavy-atom distance, heavy-atom pairs ≤ 4.5 Å, residue-pair contacts, contact residues, PAE minimum in both directions from the raw PAE matrix, summary `chain_pair_iptm` / `chain_pair_pae_min`), chain pTM/pLDDT per chain, sequence read-back of C/D/E from the mmCIF, Watson–Crick-like C–D base-pair counts (≥2 N/O contacts ≤ 3.5 Å), and catalytic geometry — loop 710–716 and D712/D714/D716/R677/R936 to the RNA (E) and DNA (C, D) chains; (iv) cross-model Kabsch RMSD for the scrambled job (complex, A, B, core A/B) and the five-body job (1,304 Cα/C1′, A, B, C+D duplex, E).
- *Monomer job:* single chain A (1,001 aa); `ipTM` is `null` in the AF3 summary by convention (one chain only), `chain_pair_iptm = 0.92` (= pTM), `has_clash = 0.0`; PAE matrix 1,001 × 1,001 (only statistics reported). Full-length pLDDT is reported both as **Cα mean** and **all-atom mean**, and compared with chain A of the complex (seed 269002) and of the scrambled-σ job (seed 269009) **using the same convention on both sides**; per-residue Cα pLDDT profile and cross-job Kabsch Cα RMSD (monomer vs complex chain A; monomer vs monomer) are also reported (`scripts/08_analyze_af3_v11_monomer.py`).
- *Still not run:* a **folded non-paired ECF σ** control (one of the 128 other σ genes); a charge-reversed folded σ; Mg²⁺-containing models; molecular dynamics; wet-lab work.

---

## 3. Results

### 3.1 Phase 1 re-verification

#### 3.1.1 The carrier σ is recovered from scaffold MFKF01000180.1 (OGG51547.1, 199 aa)

The modelled carrier is *Candidatus* Handelsmanbacteria bacterium RIFCSPLOWO2_12_FULL_64_10 (MAG, PRJNA288027; scaffold `MFKF01000180.1`, 11,035 bp). Re-parsing the GenBank record gives six CDS (A3F84_11310–A3F84_11335). The two relevant ones:

| Feature | Coordinates (1-based, GenBank) | Strand | Protein | Length | Check |
| --- | --- | --- | --- | ---: | --- |
| A3F84_11330 | complement(7,232..10,237), 3,006 nt | − | **OGG51546.1** = A0A1F6CQV8 | **1,001 aa** | translation == input FASTA, true |
| A3F84_11335 | complement(10,239..10,838), 600 nt | − | **OGG51547.1** | **199 aa** | translation == input FASTA, true |

- The two CDS are on the same (minus) strand, Σ immediately upstream: the σ start codon (ATG, coordinates 10,836–10,838) is at the high-coordinate end of the scaffold, and the intergenic gap between the σ stop (10,239) and the mini-RNAP stop (10,237) is **exactly 1 nt** (position 10,238).
- 250 nt upstream of the σ start codon (own strand) contains **`GAACCTTTGTCTCTCCGCCGGTGTC`** = GAAC + 16 nt + GTGTC, at **−45..−21** relative to the σ start codon (genomic 10,859–10,883).
- **UniProt status:** the UniProt record **A0A1F6CQV8 is Inactive/DELETED** ("Not part of a reference proteome"; UniParc `UPI0008C55A8F`, annotation score 0). The protein is recovered here via the GenBank translation OGG51546.1, which equals the AlphaFold DB sequence (`AF-A0A1F6CQV8-F1` v6) exactly.
- **Why this matters:** the conjecture's Data list (13 UniProt entries) does not contain the σ of this carrier. Using another species' σ (e.g. *Capsulimonas* A0A402D305) as the partner for the carrier mini-RNAP would be a chimeric pairing; the true genomic partner is OGG51547.1 (chosen for the AF3 job, seed 269002).

#### 3.1.2 Synteny is 5/5: the ECF σ gene is immediately upstream, same strand

| Locus | Homolog (protein_id; aa) | Paired σ (locus; aa) | Gap / overlap | Motif (own strand, 5′→3′) | Motif position |
| --- | --- | --- | --- | --- | --- |
| *Capsulimonas corticalis* GCF_003574315.2 (NZ_AP025739.1 508,327–511,494, −) | D5261_RS02290 / WP_165864517.1; **1,055** | D5261_RS02295; 198 | **4 bp overlap** | `GAACCCGCACTCGTCCGCCGGTGTC` | −47 |
| bacterium GCA_021371935.1 (JAJFVF010000005.1 37,741–40,764, +) | LLG46_04150 / MCE5322492.1; **1,007** | LLG46_04145; 198 | **1 bp overlap** | `GAACCTTTGCCTGGTGTGCGGTGTC` | −47 |
| Armatimonadota GCA_039679645.1 (JBDKUO010000001.1 14,380–17,394, −) | ABFD83_00080 / MEN6355459.1; **1,004** | ABFD83_00085; 198 | **1 bp overlap** | `GAACCTTTATCAAGTGCGCGGTGTC` | −47 |
| Ktedonobacterales Z4_9 GCA_057547955.1 (BAAJPD010000002.1 3,991,749–3,994,817, −) | Z4ZAO_50890 / GAC1207673.1; **1,022** | Z4ZAO_50900; 200 | **4 bp overlap** | `GAACTTTCCTTCCATGGTCGGTGTC` | −67 |
| Handelsmanbacteria MAG MFKF01000180.1 (7,232–10,237, −) | A3F84_11330 / **OGG51546.1**; **1,001** | A3F84_11335 / **OGG51547.1**; 199 | **1 nt gap** | `GAACCTTTGTCTCTCCGCCGGTGTC` | −45 |

In **5/5 loci**: same strand; σ is the nearest upstream gene in the transcription direction (gene offset 1); the motif is `GAAC` + 16 nt + `GTGTC`; 4/5 pairs overlap by 1–4 bp (translational coupling possible), and the carrier pair is separated by 1 nt. The four motifs and the carrier motif are aligned in **Figure 3B**.

#### 3.1.3 Promoter-motif specificity: 4/4 paired σ versus 0/128 other σ

Scanning 250 nt upstream of every annotated ECF-size σ gene (140–320 aa) in the four genomes:

| Genome | ECF-size σ genes | Strict motif hits | Paired hits | Other σ with motif | Variant-only |
| --- | ---: | ---: | ---: | ---: | ---: |
| *Capsulimonas* GCF_003574315.2 | 41 | 1 | 1 | 0 | 0 |
| GCA_021371935.1 | 25 | 1 | 1 | 0 | 0 |
| GCA_039679645.1 | 26 | 1 | 1 | 0 | 0 |
| GCA_057547955.1 | 40 | 1 | 1 | 0 | 0 |
| **Total** | **132** | **4** | **4** | **0 / 128** | **0** |

The four motif-positive σ genes are exactly the four paired σ genes; the relaxed variant regex (`GAAC.{14,19}?GTGTC`) adds no further hits. This is a larger negative set than the conjecture's own 0/57 and reproduces its direction (21/22 paired vs 0/57 unpaired). It uses only *annotated* σ genes and a 250-nt window; unannotated σ genes and σ genes without a sigma product name would be missed **[미확인]**.

#### 3.1.4 Context: ordinary RNAP subunits present, no mobility genes

- **Ordinary RNAP subunits:** RNA polymerase subunit **β, β′ and α** are annotated in **4/4** genomes; **ω** is annotated in **3/4** (not annotated in GCA_057547955.1). This matches the conjecture's statement that the miniature homolog does not replace the ordinary subunits (its 53/53 single-contig statistic is **[미확인]**; our smaller 4-genome check is consistent).
- **Mobility genes within ±20 kb** of the pair: **0** in 4/4 genomes (window CDS counts 29, 38, 32, 34).
- The ones without annotation for ω (GCA_057547955.1) should not be read as lacking the gene: small ω ORFs (rpoZ) are frequently unannotated. We report only the annotation.

#### 3.1.5 Active site: 12/12 identical; DxDxD `NADFDGD` at 710–716; RTX-type σ-facing pattern

On the 1,001-aa A0A1F6CQV8 / OGG51546.1 sequence (checked directly):

- β′ equivalents: **R677, N710, D712, D714, D716, R936** — 6/6 identical to *E. coli* β′ R425, N458, D460, D462, D464, R780.
- β equivalents: **E287, D288, K309, K317, R350, H425** — 6/6 identical to *E. coli* β E813, D814, K1065, K1073, R1106, H1237.
- The **DxDxD loop is `NADFDGD` at 710–716** (`QNADFDGDQAA`, 708–718).
- σ-facing coiled-coil pattern: **R275→A562** (R absent), **R278→R565** (R retained), **E295→A582** (E absent). Across the seven unique full homologs, the R275-equivalent is never Arg (7/7), the E295-equivalent is never Glu (4 mapped), and the R278-equivalent is Arg in 5/7 — direction consistent with the conjecture's 191/191 and "usually retained" statements (their full counts are **[미확인]**).
- D462/D464 equivalents are retained in 7/7 full homologs; the third Asp is present in 6/7 (Ktedonobacterales Z4_9 GAC1207673.1 has `NFDGD`).

#### 3.1.6 Fold: TM-score 0.929 versus *E. coli* RNAP 6ALH (in-house, gap-sensitive)

- Reference: RCSB **6ALH** (*E. coli* RNAP elongation complex; β chain I, β′ chain J) [4].
- Model: AlphaFold DB `AF-A0A1F6CQV8-F1` v6, 1,001 aa; Cα pLDDT mean **91.5**, median 93.75, ≥90 **72.0 %**, <70 **2.7 %**, min 39.7.
- In-house multi-start TM (Kabsch superposition + DP, gap −0.05): **TM = 0.929**, 987 pairs, median Cα distance **1.70 Å**; model 2–515 → β, 525–1,001 → β′.
- **Self-counterevidence:** the same DP at gap −0.5 stops at **0.600** (652 pairs). The value 0.929 is an in-house approximation (not official TM-align) and depends on alignment parameters; it shows that an obvious structural correspondence exists, not that 0.94 is an exact independent measurement.
- Regions of *E. coli* β/β′ not covered by the model correspond to the β flap, β′ trigger loop, lobe 2 and βi4 (per the saved alignment); the bridge helix (β′ 769–804) and both DPBB domains are covered — direction consistent with the conjecture.

#### 3.1.7 Claims not reproduced [미확인]

The conjecture's large-scale numbers are **not** verified here and should not be cited from this package: 241 species / 257 homologs / 199,923 GTDB r232 reps; 161/167 and 207/212 σ frequencies; 2,054/2,072 D462/D464; dN/dS 0.12–0.23; contact-rank percentiles; 53/53 single-contig ordinary subunits; IMG/VR 0/255; synteny percentile 36 / P = 0.022; 191/191 R275/E295 absence; "two natural sigma–homolog fusions".

### 3.2 Phase 2 — the AF3 complex (job `miniRNAP269_sigma`, seed 269002, 5 models)

#### 3.2.1 Global confidence (Figure 1A–D)

| Model | ipTM | pTM | ranking | chain pTM A | chain pTM B | PAE min B→A (Å) | PAE min A→B (Å) | pLDDT A | pLDDT B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| m0 | 0.75 | 0.85 | 0.78 | 0.90 | 0.48 | 2.3 (B49–A578) | 2.5 (A562–B50) | 91.84 | 66.27 |
| m1 | 0.75 | 0.84 | 0.78 | 0.90 | 0.47 | 2.3 (B49–A578) | 2.7 (A110–B40) | 91.65 | 66.18 |
| m2 | 0.74 | 0.85 | 0.78 | 0.90 | 0.48 | 2.3 (B49–A578) | 2.6 (A562–B50) | 91.73 | 66.70 |
| m3 | 0.74 | 0.84 | 0.78 | 0.90 | 0.47 | 2.2 (B49–A578) | 2.6 (A562–B50) | 91.57 | 65.84 |
| m4 | 0.74 | 0.84 | 0.77 | 0.90 | 0.47 | 2.3 (B49–A578) | 2.7 (A110–B40) | 91.62 | 65.17 |

- **5/5 `has_clash = 0.0`**; fraction disordered 0.02–0.03; chain_iptm 0.74–0.75 for both chains.
- **ipTM 0.74–0.75**, pTM 0.84–0.85, driven by the rigid mini-RNAP (chain A pTM 0.90, pLDDT 91.6–91.8, 74–75 % of residues ≥90).
- **The σ chain is low-confidence on its own:** chain pTM **0.47–0.48**, pLDDT **65.17–66.70** (44.7 % of residues ≥70), with a C-terminal half (residues ~95–199) falling to pLDDT 30–55 (Figure 1E). Interface σ residues average pLDDT 60.7–66.5 — not higher than the rest of σ.
- **Cross-chain PAE:** the minimum is **2.20–2.30 Å** in the B→A direction, at **σ-B49–A578 in 5/5 models**; the A→B minimum is 2.50–2.70 Å at A562–B50 (3/5) or A110–B40 (2/5). However the **median PAE over all 199 × 1,001 A→B pairs is 15.9–17.1 Å**, only 1.35–1.71 % of pairs are <5 Å and 23.4–25.7 % <10 Å (Figure 1D); the mean PAE over contacting residue pairs is **14.4–16.8 Å** (median 15.5–17.8 Å; range 2.6–29.3 Å). 82–84 of the 199 σ residues (roughly σ 1–94) have a minimum PAE to A below 8 Å; σ 95–199 is largely unconstrained relative to A.
- **Reading:** AF3 is confident about one contact patch (the B49–A578 / B40–A110 region) and about the mini-RNAP fold, but **not** about the σ fold or the σ orientation as a whole. ipTM 0.74–0.75 should not be read as a high-confidence complex.

#### 3.2.2 Interface: 5/5 core of 53 (A) + 38 (B) residues, 80 residue pairs (Figure 2A–C)

- Contact residues (≤4.5 Å heavy atom) per model: **chain A 64–89** (mean 74.6), **chain B 49–66** (mean 56.6); 117–154 residue pairs per model (231 in ≥1 model).
- **5/5 core (contact in all five models): 53 residues on chain A, 38 on chain B; 80 residue pairs.** Chain A core clusters: 29; 109–135; 186–238; 349–351; 561–589; 710–750; 893–952 (Figure 2A). Chain B core: 15–58; 78–127 (Figure 2B).
- Minimum heavy-atom distance 2.00–2.35 Å; **minimum backbone distance 2.48–3.12 Å**; the interface is side-chain dominated: **19–38 salt bridges** (≤4.0 Å) and **30–38 side-chain polar contacts** (≤3.5 Å) per model, but only **1–3 backbone H-bonds** (≤3.5 Å).
- Representative 5/5 contacts (model 0 distances): A948(E)–B134(R) 2.35 Å; A952(D)–B138(R) 2.46 Å; A561(E)–B91(R) 2.48 Å; A430(K)–B106(E) 2.57 Å; **A425(H)–B106(E) 2.58 Å**; A568(R)–B51(E) 2.58 Å; A235(R)–B117(D) 2.73 Å; A585(Q)–B47(D) 2.37 Å; A234(N)–B119(S) 2.75 Å. The interface is strongly electrostatic: basic mini-RNAP residues (R235, K430, R565, R568, R677, H425…) against acidic σ residues (D47, E50, E51, E106, D117, D119, D134, D138…).
- **The retained R278-equivalent R565 is at the interface:** R565–σ D47 = **3.09–3.29 Å** in 5/5; the absent E295-equivalent A582 faces σ Q50 (3.17–3.39 Å for its side chain; not charged); the absent R275-equivalent A562 is 6.3–6.7 Å from σ D47.
- **Contact probability (AF3):** max 0.91; 50 residue pairs with contact probability ≥0.5 in every model.

#### 3.2.3 The σ contacts the rim of the NADFDGD catalytic loop (Figure 2D–E)

- All five models carry the loop sequence **`NADFDGD` at 710–716** (identical to the input).
- **Nearest σ distances:** D712 carboxylate **3.54–4.31 Å** (nearest σ A113 CB in 4/5, σ F110 in m3); D714 **3.69–5.07 Å** (σ F110 in 3/5, σ A113 in 2/5); **D716 2.76–5.60 Å** (nearest σ F110 in 4/5, σ G109 O in m1); R677 guanidinium **2.46–5.61 Å** (to σ F110); R936 is 10.79–11.07 Å from σ (outside the interface). 7–14 σ heavy atoms lie within 4.5 Å of the loop; the σ residues involved are **110, 112, 113, 114** (and 191 in m2).
- **Close aromatic–carboxylate contact:** σ **F110** packs its ring against the D714/D716 carboxylates (CZ–OD1 2.76–3.40 Å in several models). This is closer than a typical van der Waals contact (O + C ≈ 3.2 Å); no Mg²⁺ or substrate is present in the model. This contact is chemically unusual and should be treated as a prediction to test, not as a validated binding mode.
- **Accessibility:** SASA of residues 710–716 is **617.4–631.0 Å²** in the complex versus **637.9 Å²** in the unbound AFDB model — at most **3.2 % occlusion**. D712/D714/D716 side-chain SASA is 38.1–42.1 / 39.0–40.6 / 35.0–40.2 Å² (unbound 43.3 / 38.9 / 42.3 Å²). **The σ does not cover the catalytic aspartates; the active-site loop remains solvent-exposed.**

#### 3.2.4 Cross-model reproducibility (Figure 2F)

| Cα set | n Cα | pairs min–max RMSD (Å) | mean (Å) | worst pair |
| --- | ---: | --- | ---: | --- |
| complex | 1,200 | 0.90–6.07 | 3.32 | m2–m4 (6.07) |
| chain A (mini-RNAP) | 1,001 | 0.33–0.48 | 0.40 | m2–m3 (0.48) |
| chain B (σ) | 199 | 1.89–14.44 | 7.58 | m2–m4 (14.44) |
| core interface A (5/5 core, 53) | 53 | 0.24–0.38 | 0.32 | m3–m2 (0.38) |
| core interface B (5/5 core, 38) | 38 | 0.44–2.10 | 1.12 | m2–m4 (2.10) |
| catalytic loop 710–716 | 7 | 0.03–0.08 | 0.05 | m4–m0 (0.08) |

The mini-RNAP and the **core interface patch are rigid** across models; the σ chain as a whole re-orients (m2 is the outlier, 14.4 Å), while its interface residues remain in place (≤2.10 Å). This is consistent with a well-defined σ N-terminal interface patch and an unconstrained σ C-terminal half.

#### 3.2.5 AF3 template hits (what AF3 actually based the fold on)

| Chain | Hit | Template PDB | Description | Aligned | Query range | Template range |
| --- | ---: | --- | --- | ---: | --- | --- |
| A | 0 | 6WVJ | DNA-directed RNA polymerase subunit beta | 147 | 86–233 | 409–569 |
| A | 1 | 6WVJ | DNA-directed RNA polymerase subunit beta | 246 | 278–523 | 893–1,156 |
| A | 2 | 7MKN | DNA-directed RNA polymerase subunit beta | 144 | 84–229 | 449–605 |
| A | 3 | 7MKN | DNA-directed RNA polymerase subunit beta | 111 | 282–392 | 1,036–1,146 |
| B | 0 | 6IN7 | RNA polymerase σ-H factor | 189 | 2–196 | 4–192 |
| B | 1 | 1OR7 | RNA polymerase σ-E factor | 185 | 3–194 | 8–192 |
| B | 2 | 5WUQ | ECF RNA polymerase σ factor SigW | 178 | 9–192 | 9–186 |
| B | 3 | 6JCY | ECF σ SigH/SigE | 155 | 29–196 | 40–194 |

- **The σ chain is almost completely templated on ECF σ structures** (155–189 of 199 residues aligned in each of 4 hits). This is the structural analogue of the conjecture's own caveat that *"AlphaFold may have based its model on related polymerase subunits"*: the σ fold, including its interface helices, is template-driven, so agreement with an ECF σ fold is **not** independent evidence for the complex.
- Chain A is templated on bacterial RNAP β subunits (6WVJ, 7MKN; 11–25 % coverage per hit).
- No template for a σ–RNAP complex on the mini-RNAP side (chain A hits are β subunit structures; the templates do not define a σ-docking pose on the mini-RNAP). The interface pose is therefore model-generated, not directly templated — but in v1.0.0 it was also not tested by any negative control (see §3.3 and §4.1).

### 3.3 v1.1.0 — scrambled-σ negative control (job `miniRNAP269_sigma_scrambled`, seed 269009, 5 models; Figure 4A–D)

Design: chain A = the same mini-RNAP (1,001 aa), chain B = a **sequence-scrambled OGG51547.1** (199 aa; M1 fixed; amino-acid composition 100 % identical to the real σ; sequence identity 7.0 %, 14/199). All five models are recomputed from the raw AF3 output (`scripts/06_analyze_af3_v11_scrambled_5body.py`).

| Quantity | Real σ (seed 269002) | Scrambled σ (seed 269009) |
| --- | --- | --- |
| ipTM | 0.74–0.75 | **0.21–0.23** |
| pTM | 0.84–0.85 | 0.78 |
| chain pTM A / B | 0.90 / 0.47–0.48 | 0.88 / **0.17–0.18** |
| chain_pair_iptm A–B | 0.74–0.75 | 0.21–0.23 |
| cross-chain PAE min B→A (Å) | 2.20–2.30 | **17.50–18.50** (summary 17.46–18.49) |
| cross-chain PAE min A→B (Å) | 2.50–2.70 | 16.8–19.5 |
| cross-chain PAE median A→B (Å) | 15.9–17.1 | 25.8–26.9 |
| interface PAE mean over contact pairs (Å) | 14.35–16.78 | 24.46–25.77 |
| σ pLDDT, Cα mean | 65.17–66.70 | **31.07–32.68** |
| σ pLDDT, all-atom mean | 60.84–62.31 | **28.20–29.59** |
| σ residues with pLDDT ≥ 70 (Cα) | 44.7 % | 0 % |
| contact residues A / B (≤ 4.5 Å) | 64–89 / 49–66 | **84–108 / 52–74** |
| residue pairs | 117–154 | **127–199** |
| salt bridges (≤ 4.0 Å) | 19–38 | **30–47** |
| side-chain polar contacts (≤ 3.5 Å) | 30–38 | 24–58 |
| backbone H-bonds | 1–3 | 1–3 |
| min heavy-atom / backbone distance (Å) | 2.00–2.35 / 2.48–3.12 | 1.70–2.00 / 2.52–3.33 |
| 5/5 core contact residues A / B | 53 / 38 | 31 / 15 |
| contact probability max (pairs ≥ 0.5) | 0.91 (50) | **0.18 (0)** |
| R565 → σ min (Å) | 3.09–3.29 (salt bridge to σ D47, 5/5) | 2.64 in 1/5 (m0: B177 Asp OD2); 11.09–24.21 in 4/5 |
| loop 710–716 → σ min (Å) | 2.76–3.40 | **2.26–2.96** |
| loop SASA 710–716 (Å²; unbound 637.9) | 617.4–631.0 | 623.4–636.0 |
| AF3 templates, chain B | ECF σ (6IN7, 1OR7, 5WUQ, 6JCY; 155–189 aa) | none — unrelated folds (5OYH/6SIR/6AOA nucleotide cyclase, 2QIO enoyl-ACP reductase; 91–106 aa) |
| cross-model Cα RMSD: complex / A / B (Å) | 0.90–6.07 / 0.33–0.48 / 1.89–14.44 | 5.75–12.60 / 0.37–1.29 / 12.96–23.20 |

- **The scrambled σ does not fold.** All-atom mean pLDDT 28.20–29.59 (Cα mean 31.07–32.68; 0 % of residues ≥ 70); no σ template is used (AF3 template hits fall on unrelated folds: nucleotide cyclase, bacterio-rhodopsin/guanylyl cyclase fusion, enoyl-ACP reductase).
- **No interface.** ipTM 0.21–0.23 (vs 0.74–0.75), σ chain pTM 0.17–0.18 (vs 0.47–0.48), B→A PAE minimum 17.50–18.50 Å (vs 2.20–2.30 Å), cross-chain PAE median 25.8–26.9 Å, interface PAE mean 24.46–25.77 Å, contact probability max 0.18 with **0** residue pairs ≥ 0.5 (real σ: 50 pairs). The 5/5 core shrinks to 31 (A) + 15 (B) residues (real: 53 + 38), and its overlap with the real 5/5 core is partial (15–29 of 53 A residues per model).
- **Distance and contact counts alone would give a false positive.** Because the disordered σ chain drapes over the protein surface, the raw contact summaries look “positive”: 84–108 A and 52–74 B contact residues, 127–199 residue pairs, **30–47 salt bridges** and 24–58 side-chain polar contacts — i.e. **more** contacts and salt bridges than the real σ (117–154 pairs; 19–38 salt bridges) — and the scrambled chain comes **2.26–2.96 Å** from the NADFDGD loop, closer than the real σ (2.76–3.40 Å; loop SASA 623.4–636.0 Å²). Its single R565 contact (m0, a random Asp at σ position 177 rather than the real D47) further shows that a salt bridge to R565 by itself is not specific evidence.
- **What the control does and does not reject.** With an identical amino-acid composition (and therefore identical net charge), AF3 no longer builds the interface (ipTM 0.21–0.23 vs 0.74–0.75; contact probability max 0.18 vs 0.91). This rejects “composition/charge random sticking” as the explanation of the v1.0.0 interface. However, the scrambled σ is unfolded, so it is **not** the control the conjecture's own docking used (a *folded* non-paired ECF σ, one of the 128 other σ genes); that control and a charge-reversed folded σ were not run (see §4.1).

### 3.4 v1.1.0 — five-body holoenzyme attempt (job `miniRNAP269_sigma_DNA_RNA4`, seed 269003, 5 models; Figure 4E–F, Figure 5)

Design: chain A = mini-RNAP (1,001 aa), B = paired σ OGG51547.1 (199 aa), **C/D = 50-bp promoter duplex** (C = `AGAAAAAAATGAACCTTTGTCTCTCCGCCGGTGTCCTGGGGCATAGAGGG`, motif `GAAC-N16-GTGTC` at C11–35; D = complement), **E = 4-nt RNA `CAUA`** (3′ end A4 at a σ70-convention position) = **1,304 residues**. Job request verified against `inputs/af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json` (sequences identical; submitted under the name `miniRNAP269_sigma_DNA_RNA4`, seed 269003).

| Quantity (5 models, seed 269003) | Value |
| --- | --- |
| ipTM / pTM / ranking_score | 0.47–0.68 / 0.77–0.81 / 0.54–0.72 |
| chain pTM A / B / C / D / E | 0.89–0.92 / 0.41–0.45 / 0.16–0.19 / 0.16–0.18 / 0.02–0.03 |
| chain pLDDT Cα: A / B | 92.72–93.56 / 64.57–67.19 |
| chain pLDDT all-atom: C / D / E | **28.86–32.41 / 29.77–32.99** / 53.97–69.31 |
| chain_pair_iptm: A–E / A–B / B–C / B–D / C–D | **0.84–0.89** / 0.31–0.71 / **0.07–0.10** / **0.07–0.10** / 0.24–0.26 |
| raw PAE min E→A / A→E (Å) | **2.80–4.80** (summary 2.81–4.76) / 2.40–3.80 |
| raw PAE min B→C / B→D (Å) | **18.3–21.0** (summary 18.28–21.05) / 18.4–20.8 |
| raw PAE min A→B / B→A (Å) | 3.6–8.7 / 2.6–9.1 (v1.0.0: 2.5–2.7 / 2.2–2.3) |
| residue-pair contacts: A–E / A–B / B–C / B–D / A–C / A–D | 19–26 / 43–89 / 13–35 / 13–37 / 0–34 / 5–40 |
| min heavy-atom distance: A–E / A–B / B–C / B–D (Å) | **0.73–1.94** / 1.25–2.20 / **0.70–1.93** / **0.52–1.54** |
| heavy-atom pairs < 2.0 Å: A–E / A–B / B–C / B–D / A–C / A–D / C–E | 1–8 / 0–2 / 1–9 / 5–23 / 0–48 / 4–12 / 0–19 |
| loop 710–716 → RNA E (Å) | **1.39–1.94** |
| D716 / D714 / D712 → RNA (Å) | 1.39–1.94 / 1.91–3.20 / 2.56–3.91 |
| R677 → RNA / R936 → RNA (Å) | 1.21–2.93 / 11.48–14.46 |
| loop 710–716 → DNA C / DNA D (Å) | 7.44–47.50 / 8.80–49.11 |
| RNA pLDDT per nucleotide (m0 → m4, atom mean) | 69.3 → 54.0 (E1–E4 vary 49.3–70.6) |
| duplex C–D WC-like residue pairs | 52–56 (of 50) |
| has_clash (summary JSON) | 0.0 in 5/5 — **despite** the sub-2 Å overlaps above |
| cross-model RMSD: complex 1,304 / A / B / C+D / E (Å) | 7.16–24.17 / 0.48–2.11 / 5.18–20.00 / 4.37–20.17 / 0.06–0.24 |

- **RNA sits on the catalytic loop (high AF3 confidence, impossible geometry).** RNA ↔ mini-RNAP pair_iptm **0.84–0.89** and E→A PAE minimum **2.80–4.80 Å**. The RNA contacts the NADFDGD loop (710–716) and the catalytic residues R677, D712, D714, D716 (A residues contacting RNA across models: 148, 161, 185, 187–190, 193, 241, 242, 245, 309, 317, 425, 430, 677–679, 710, 712, 714–717, 946). However the closest loop→RNA distance is **1.39–1.94 Å** (D716–RNA 1.39–1.94 Å; R677–RNA 1.21–2.93 Å), i.e. atomic overlap, not a chemically valid placement.
- **Promoter DNA does not dock.** The 50-bp duplex is base-paired but disordered (all-atom pLDDT **28.86–32.99**; chain pTM 0.16–0.19; C–D pair_iptm 0.24–0.26). σ–DNA is absent in AF3: pair_iptm **B–C/B–D 0.07–0.10**, B→C raw PAE minimum **18.3–21.0 Å** (B→D 18.4–20.8 Å). In m0–m1 the DNA sits 44.8–49.1 Å from the loop; in m2–m4 it is pulled toward the protein but only with clashes (A–C 26–34 residue pairs and 11–48 atom pairs < 2 Å; B–C 13–35 pairs, B–D 13–37 pairs with min 0.70–1.54 Å).
- **The σ–mini-RNAP interface weakens when DNA/RNA are present.** pair_iptm A–B falls to 0.31–0.71 (from 0.74–0.75), raw PAE min A→B rises to 3.6–8.7 Å (from 2.5–2.7 Å), and residue-pair contacts fall to 43–89 (from 117–154); loop→σ is 29.5–36.3 Å.
- **AF3's `has_clash` flag misses the overlaps.** Summary `has_clash = 0.0` in all five models, yet inter-chain heavy-atom pairs < 2.0 Å occur (A–E 1–8; B–C 1–9; B–D 5–23; A–C up to 48; A–D 4–12; C–E up to 19), including 0.73 Å A189 Asn ND2–E1 C P, 0.70 Å B90 Arg NH2–C32 DT OP1, 0.93 Å B66 Gln CB–D27 DA O5′, and 1.66 Å D716 OD1–E4 A O3′ (m0). The five-body geometry is therefore not a valid holoenzyme model, and its RNA/DNA placement must not be used as binding evidence.

### 3.5 v1.1.0 — monomer job (job `miniRNAP_269_A0A1F6CQV8_monomer`, seed 269001, 5 models; Figure 6)

Design: chain A only = mini-RNAP (A0A1F6CQV8 / OGG51546.1, 1,001 aa; 7,761 heavy atoms), no σ. Job request verified against `inputs/af3_miniRNAP_269_monomer.json` (name, seed 269001, sequence identical).

| Quantity (5 models, seed 269001) | Value |
| --- | --- |
| pTM (= chain pTM) | **0.92 (5/5)** |
| ipTM | `null` (single chain, AF3 convention); chain_pair_iptm 0.92 |
| ranking_score / has_clash / fraction_disordered | 0.92 / **0.0 (5/5)** / 0.0 (5/5) |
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
| monomer pLDDT − complex chain A, Cα / all-atom | **+1.9 to +2.5 / +2.6 to +3.3** (same convention) |
| monomer pLDDT − scrambled-complex chain A, Cα / all-atom | **+3.9 to +4.6 / +4.6 to +5.4** (same convention) |
| per-residue ΔpLDDT (complex − monomer), Cα | mean −2.26; 149 residues < −5; 6 residues > +5 |
| AF3 templates, chain A | 6WVJ ×2, 7MKN ×2 (RNAP β; identical to the complex's chain A hits) |

- **The monomer is well folded:** pTM 0.92 (5/5), has_clash 0.0 (5/5), Cα pLDDT 93.74–94.11 (84–87 % of residues ≥ 90), all-atom mean 90.52–90.93; PAE median 4.4–4.6 Å (54–57 % of all pairs < 5 Å). The NADFDGD loop (710–716) and R565 are locally confident (loop all-atom mean pLDDT 90.45–91.40; R565 all-atom mean 78.88–79.20, Cα 93.17–93.47).
- **The fold is unchanged by σ:** the monomer's Cα trace matches complex chain A at **0.93–1.89 Å** (mean 1.30 over 5×5 model pairs; monomer self 0.35–1.00 Å, complex-A self 0.33–0.48 Å) and the scrambled-σ complex chain A at 0.70–2.33 Å. The σ therefore docks onto a pre-formed mini-RNAP fold rather than remodelling it.
- **Small pLDDT shift on complex formation (same-convention):** the monomer is 1.9–2.5 (Cα) / 2.6–3.3 (all-atom) pLDDT units higher than complex chain A, and 3.9–4.6 (Cα) / 4.6–5.4 (all-atom) higher than the scrambled-σ complex chain A. Per-residue ΔpLDDT (complex − monomer) averages −2.26 (149 residues < −5; 6 residues > +5). This is consistent with a moderate interface and with the scrambled chain's surface contacts, not with a large fold change.
- **Caveats:** a single-chain pTM is not an interface confidence and says nothing about σ binding; the monomer job uses the same templates as the complex (6WVJ, 7MKN); the priming/σ-free state is still a prediction, not a measured structure.

---

## 4. Limitations and self-falsification

1. **The negative control is a scrambled sequence, not a folded non-paired ECF σ.** In v1.1.0 the sequence-scrambled σ (identical composition, unfolded; seed 269009) removes the interface (ipTM 0.21–0.23; B→A PAE min 17.50–18.50 Å; contact probability 0.18 vs 0.91), which rejects “composition/charge random sticking” as the explanation of the v1.0.0 result. But because the scrambled σ is disordered (pLDDT 28.2–29.6), it does **not** substitute for a *folded* non-paired ECF σ (one of the 128 other ECF-size σ genes), nor for a charge-reversed folded σ; both were not run. Raw contact counts would mislead: the scrambled chain still yields 127–199 residue pairs, 30–47 salt bridges and reaches 2.26–2.96 Å from the NADFDGD loop (real σ: 117–154 pairs, 19–38 salt bridges, 2.76–3.40 Å). **ipTM 0.74–0.75, 19–38 salt bridges and the PAE minimum 2.2 Å show a plausible, composition-dependent electrostatic interface; they do not by themselves prove a folded-σ-specific partner.**
2. **The five-body promoter-DNA/RNA model is a failed static attempt, not a DNA/RNA complex.** The job `miniRNAP269_sigma_DNA_RNA4` (seed 269003; σ + 50-bp promoter duplex C/D + 4-nt RNA `CAUA`) placed the RNA at the catalytic loop (pair_iptm A–E 0.84–0.89; E→A PAE min 2.80–4.80 Å) but with loop→RNA 1.39–1.94 Å overlaps; the DNA is disordered (pLDDT 28.9–33.0), has no σ–DNA interface (pair_iptm 0.07–0.10; PAE min 18.3–21.0 Å), and every nucleic-acid contact is < 2 Å. The monomer job (seed 269001) was run in v1.1.0 (§3.5) and is well folded (pTM 0.92; Cα pLDDT 93.74–94.11; fold matches complex chain A at 0.93–1.89 Å) — this does not change any of the five-body caveats. Nothing here tests whether the mini-RNAP binds the GAAC-N16-GTGTC promoter or where a transcript would start; the RNA 3′ end is a σ70-convention guess, not evidence.
3. **No wet-lab data.** In vitro transcription activity, σ-binding affinity, and the oligomeric state are untested. AF3 output is a structural-compatibility prediction, not binding or catalysis evidence.
4. **One seed, five models per job.** Five models of a single seed (269002, 269003, 269009 or 269001) are **not independent biological or statistical replicates**; all ranges here describe model-to-model spread at one seed.
5. **The σ chain is low-confidence and template-driven.** σ chain pTM 0.47–0.48, pLDDT 65.2–66.7; σ is 78–95 % covered by ECF σ templates (6IN7, 1OR7, 5WUQ, 6JCY). The σ C-terminal half re-orients across models (RMSD up to 14.4 Å) and is essentially unconstrained relative to the mini-RNAP (median cross-chain PAE ~16 Å).
6. **Interface confidence is patchy.** PAE min 2.2–2.3 Å at σ-B49–A578 only; mean PAE over contact pairs is 14.4–16.8 Å; ~82–84 σ residues have min PAE <8 Å (σ 1–94). The interface pose beyond the core patch (53 A + 38 B residues) is uncertain.
7. **Unusual catalytic-loop contact.** σ F110 packs onto the D714/D716 carboxylates (2.76–3.40 Å), closer than a canonical van der Waals contact. AF3 does not model Mg²⁺ here. This contact may be a modeling artefact; a two-metal-ion active-site model with substrate and Mg²⁺ is needed before reading it as biology.
8. **The active site is not occluded.** SASA of 710–716 changes by ≤3.2 %; the complex does not bury the catalytic aspartates, so AF3 does not offer a structural mechanism for how the σ would control catalysis.
9. **In-house TM-score.** TM 0.929 is an approximate multi-start implementation (Kabsch + DP), not official TM-align; it drops to 0.600 at gap −0.5. No direct coordinate overlay against any experimental mini-RNAP structure exists (none is known).
10. **Phase 1 scope.** Motif specificity used 132 *annotated* ECF-size σ genes in 4 genomes and a 250-nt window; unannotated σ genes (e.g. ω-like small ORFs) and non-signature σ families would be missed. The carrier σ (OGG51547.1) is itself from one MAG scaffold.
11. **Conjecture's large-scale statistics not reproduced [미확인]:** 241 species / 257 homologs / 199,923 GTDB reps; 161/167, 207/212; 2,054/2,072; dN/dS; contact-rank percentiles; 53/53; IMG/VR 0/255; synteny percentile P = 0.022; 191/191 R275/E295 absence; two natural fusions. None of these numbers should be attributed to this package.
12. **Prior-audit ledger is scoped.** 0 teams in GitHub API, Zenodo API, Europe PMC, web search, EvoMeter snapshot; X not searched **[미확인]**. Not a priority claim.
13. **`has_clash` = 0.0 does not mean clash-free.** In the five-body job all five summary JSONs report `has_clash = 0.0`, yet inter-chain heavy-atom pairs < 2.0 Å exist (A–E 1–8; B–C 1–9; B–D 5–23; A–C up to 48; A–D 4–12; C–E up to 19; min heavy-atom 0.52–1.94 Å). Even the scrambled control has 1–4 atom pairs < 2.0 Å (min 1.70–2.00 Å), whereas the real v1.0.0 complex has min heavy-atom 2.00–2.35 Å. AF3's built-in flag must not be used alone as a clash filter.
14. **Five-body and scrambled ranges are single-seed ranges.** Seeds 269003 (five-body) and 269009 (scrambled) provide five models each and are not independent replicates; the five-body ipTM spans 0.47–0.68 across its five models.
15. **The scrambled σ uses no σ template** (template hits are unrelated folds: 5OYH/6SIR/6AOA nucleotide cyclase, 2QIO enoyl-ACP reductase), as expected for a scrambled sequence, whereas the real σ is 78–95 % templated on ECF σ structures — so the comparison confounds fold and template.
16. **Monomer caveats.** The monomer job (seed 269001) is a single chain: AF3 reports `ipTM = null` and only pTM (0.92); it uses the same RNAP β templates (6WVJ, 7MKN) as the complex; and a monomer pTM says nothing about σ binding. pLDDT comparisons between jobs must use the same convention (Cα mean vs Cα mean; all-atom vs all-atom) — mixing them shifts the difference by ~0.7 pLDDT units.

---

## 5. What would strengthen the case (v1.2.0 targets)

1. **Folded non-paired ECF σ control:** AF3 complex with one of the 128 non-paired ECF σ genes from the same genomes (folded; e.g. a same-genome σ), and a charge-reversed folded σ — the scrambled-σ control (unfolded) cannot test fold-dependent specificity.
2. **Template-free / MSA-ablated reruns** of the monomer and the complex (single-sequence or no-template mode) — the monomer already shows that the fold persists without σ, but both jobs use the same RNAP β templates (6WVJ, 7MKN).
3. **Promoter DNA/RNA with physically valid geometry:** the v1.1.0 five-body attempt gave sub-2 Å RNA–loop overlaps and undocked DNA (pLDDT 28.9–33.0); a constrained model (template-based nucleic-acid placement; Mg²⁺ + substrate analog at NADFDGD; clash-free duplex) is needed before any binding claim.
4. **Mg²⁺ + substrate/analog** in the `NADFDGD` site; test whether the F110–D716 contact relaxes.
5. **Ionizable/H-bond analysis** of the 5/5 core with a validated interface predictor; interface PAE-based scoring (e.g. ipSAE) and contact-probability calibration.
6. **Wet lab:** co-expression/pull-down of mini-RNAP + OGG51547.1; in vitro transcription on the promoter duplex; primer-extension/MS to test whether mini-RNAP makes a primer (conjecture follow-up F1).

---

## 6. Conclusion

The independent, testable core of Claude Conjecture #269 survives re-verification: five of five loci place an ECF σ immediately upstream of the β/β′-fused mini-RNAP on the same strand (1–4 bp overlap or 1-nt gap), the GAAC-N16-GTGTC motif is present in 5/5 paired σ promoters and in **0 of 128** other ECF-size σ genes, the 12 catalytic residues and the `NADFDGD` loop are intact, and the AlphaFold DB fold aligns to *E. coli* RNAP at TM 0.929 (in-house; gap-sensitive). The paired σ of the modelled carrier, missing from the conjecture's own data list, is recovered here from GenBank `MFKF01000180.1` as **OGG51547.1** (199 aa).

The new AF3 complex (seed 269002, five models) is a **moderate-confidence, patchy** interface: ipTM 0.74–0.75 and a 2.2–2.3 Å PAE minimum at σ-B49–A578, a 5/5 core of 53 + 38 residues (80 residue pairs) dominated by salt bridges, the retained R278-equivalent R565 salt-bridged to σ D47, and a σ surface that reaches the rim of the `NADFDGD` loop (D716 2.76–5.60 Å; loop SASA barely changed, ≤3.2 % occluded) — but σ chain pTM 0.47–0.48, pLDDT 65–67, template-driven σ folding, a median cross-chain PAE of ~16 Å, an unusual F110–carboxylate contact, and **no negative control, no DNA/RNA complex and no wet-lab data** in v1.0.0. This is a hypothesis to test, not a demonstration that the mini-RNAP recognizes this σ or synthesizes RNA.

**v1.1.0 controls.** A sequence-scrambled σ control (composition-identical, disordered; seed 269009) removes the interface (ipTM **0.21–0.23**, B→A PAE min **17.50–18.50 Å**, contact probability 0.18 vs 0.91; σ pLDDT 28.2–29.6) while still producing 127–199 residue pairs, 30–47 salt bridges and 2.26–2.96 Å proximity to the NADFDGD loop — showing both that the v1.0.0 signal is not explained by amino-acid composition/charge alone and that raw contact counts cannot be used as evidence. A five-body holoenzyme attempt (±50-bp promoter duplex, `CAUA` RNA; seed 269003) places the RNA at the catalytic loop (pair_iptm A–E **0.84–0.89**; E→A PAE min **2.80–4.80 Å**) but with **1.39–1.94 Å** steric overlaps, fails to dock the promoter DNA (DNA pLDDT **28.9–33.0**; σ–DNA pair_iptm **0.07–0.10**; PAE min **18.3–21.0 Å**), and weakens the σ interface (pair_iptm A–B 0.31–0.71). The v1.1.0 **monomer** job (seed 269001) is a well-folded mini-RNAP (pTM 0.92; Cα pLDDT 93.74–94.11; all-atom 90.52–90.93; loop 710–716 all-atom pLDDT 90.45–91.40; R565 78.88–79.20) whose fold matches complex chain A (Cα RMSD 0.93–1.89 Å); adding the real σ lowers mini-RNAP mean pLDDT by 1.9–2.5 (Cα) / 2.6–3.3 (all-atom) and the scrambled σ by 3.9–4.6 / 4.6–5.4. None of this demonstrates promoter recognition, σ binding specificity or catalysis: a *folded* non-paired ECF σ control, a physically valid DNA/RNA complex and wet-lab data remain outstanding.

---

## References

1. Claude Conjecture #269, *A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase*, Version 3, 2026-12-17. <https://conjectures.claude.com/genome-gazing/269> (page `content_sha256 1018a30d…9400e00`).
2. GenBank `MFKF01000180.1` — *Candidatus* Handelsmanbacteria bacterium RIFCSPLOWO2_12_FULL_64_10 scaffold MFKF01000180, 11,035 bp (BioProject PRJNA288027). <https://www.ncbi.nlm.nih.gov/nuccore/MFKF01000180.1>
3. AlphaFold DB `AF-A0A1F6CQV8-F1` v6 (A0A1F6CQV8 = OGG51546.1). <https://alphafold.ebi.ac.uk/entry/A0A1F6CQV8>
4. RCSB PDB 6ALH — *CryoEM structure of E. coli RNA polymerase elongation complex*; Kang JY et al., eLife 2017. <https://www.rcsb.org/structure/6ALH>
5. UniProt P0A8V2 (rpoB, β) and P0A8T7 (rpoC, β′), *E. coli* K-12. <https://www.uniprot.org/uniprotkb/P0A8V2> · <https://www.uniprot.org/uniprotkb/P0A8T7>
6. UniProt A0A1F6CQV8 (Inactive/DELETED; UniParc UPI0008C55A8F). <https://www.uniprot.org/uniparc/UPI0008C55A8F>
7. NCBI Datasets genomes: GCF_003574315.2 (*Capsulimonas corticalis*), GCA_021371935.1, GCA_039679645.1 (PRJNA743546), GCA_057547955.1 (Ktedonobacterales Z4_9).
8. AlphaFold Server output terms of use. <https://alphafoldserver.com/output-terms>
9. Abramson J et al., *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 2024. doi:10.1038/s41586-024-07487-w
10. Iyer LM, Aravind L., *Insights from the architecture of the RNA polymerase β′ subunit*, J Struct Biol 2012. doi:10.1016/j.jsb.2011.12.013
11. Forrest D et al., *Structural and functional analysis of YonO*, Nat Commun 2017. doi:10.1038/ncomms15774

---

## Appendix A — Full five-model AF3 table (selected columns)

See `results/af3_5model_table.csv` for all 69 columns.

| model | ipTM | pTM | chain_ptm_A | chain_ptm_B | PAE B→A min (Å) | PAE A→B min (Å) | PAE interface mean (Å) | pLDDT A | pLDDT B | contacts A/B (≤4.5 Å) | pairs | salt br. | polar | bb H-bond | min heavy (Å) | min backbone (Å) | loop SASA (Å²) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.75 | 0.85 | 0.90 | 0.48 | 2.3 | 2.5 | 14.90 | 91.84 | 66.27 | 78 / 57 | 132 | 35 | 36 | 1 | 2.35 | 3.12 | 631.0 |
| 1 | 0.75 | 0.84 | 0.90 | 0.47 | 2.3 | 2.7 | 14.35 | 91.65 | 66.18 | 64 / 49 | 117 | 27 | 30 | 1 | 2.28 | 3.12 | 626.8 |
| 2 | 0.74 | 0.85 | 0.90 | 0.48 | 2.3 | 2.6 | 16.78 | 91.73 | 66.70 | 89 / 66 | 154 | 38 | 38 | 3 | 2.20 | 2.48 | 626.4 |
| 3 | 0.74 | 0.84 | 0.90 | 0.47 | 2.2 | 2.6 | 15.66 | 91.57 | 65.84 | 73 / 56 | 124 | 19 | 31 | 1 | 2.20 | 2.94 | 628.0 |
| 4 | 0.74 | 0.84 | 0.90 | 0.47 | 2.3 | 2.7 | 15.49 | 91.62 | 65.17 | 69 / 55 | 126 | 34 | 30 | 1 | 2.00 | 3.10 | 617.4 |

## Appendix B — Claim-by-claim verdict table

| # | Claim of #269 | Our test | Result | Verdict |
| --- | --- | --- | --- | --- |
| F1 | 241 species, 257 homologs, 199,923 reps | not recomputed (GTDB r232 not downloaded) | — | **[미확인]** |
| F2 | σ within 3 genes upstream (161/167; 207/212) | 4 genomes + carrier = **5/5** σ immediately upstream (offset 1), same strand, 1–4 bp overlap / 1-nt gap | supports | **supported (n = 5)** |
| F3 | motif GAAC-N15–17-GTGTC, paired 21/22 · unpaired 0/57 | **5/5** paired have GAAC-N16-GTGTC; **4/132** ECF-size σ = 4 paired, **0/128** other | supports, larger negative set | **supported** |
| F4 | D462·D464 2,054/2,072 (99.1 %) | 7/7 full homologs retain D462/D464 equivalents; 3rd Asp 6/7 | direction supports (n = 7) | **partially supported** |
| F5 | 12 active-site residues conserved | **12/12** identical in A0A1F6CQV8; `NADFDGD` 710–716 | supports | **supported** |
| F6 | dN/dS 0.12–0.23 | not recomputed | — | **[미확인]** |
| F7 | contact-rank percentiles, YonO 99.8 % | not recomputed | — | **[미확인]** |
| F8 | flap/lobe 2/trigger loop missing; bridge helix + DPBB retained | saved structural alignment: uncovered β 830–1057 / β′ 807–1316; bridge helix and DPBB covered | direction supports | **supported** |
| F9 | AFDB model TM 0.94 vs β+β′ | in-house multi-start **TM 0.929** (987 pairs, median 1.70 Å); gap −0.5 → 0.600 | supports (approx., gap-sensitive) | **supported (approx.)** |
| F10 | R275·E295 absent 191/191; R278 usually retained | R275→A562 (A), E295→A582 (A), R278→R565 (R); 7 homolog scan: R275-equiv never R (7/7), R278-equiv R 5/7 | direction supports (n = 7) | **supported** |
| F11 | OpenDDE docking nonspecific (3/9 controls dock) | not rerun; v1.1.0 scrambled-σ AF3 control removes the interface (ipTM 0.21–0.23); folded non-paired ECF σ control not run | — | **[미확인]** / open |
| F12 | 53/53 single-contig keep ordinary subunits | β, β′ , α in 4/4; ω annotated 3/4 | direction supports (n = 4) | **partially supported** |
| F13 | no mobility gene within 20 kb | 0/4 genomes | supports | **supported (n = 4)** |
| F14 | IMG/VR 0/255 viral; synteny percentile 36; P = 0.022 | not recomputed | — | **[미확인]** |
| F15 | "pairing also fits an anti-sigma-like protein" (original caveat) | mini-RNAP is a 1,000-aa RNAP fold, not a small anti-sigma; AF3 σ interface is moderate/patchy; scrambled-σ control removes it, folded non-paired σ control not run | original caveat remains | **open** |
| N1 | carrier's paired σ absent from Data list | recovered **OGG51547.1** (A3F84_11335, 199 aa) in MFKF01000180.1 | new | **this audit** |
| N2 | AF3 complex model of the pair | 5 models, seed 269002: ipTM 0.74–0.75, PAE min 2.2–2.3 Å, core 53+38 residues, loop rim contact, ≤3.2 % loop occlusion | new | **this audit** |
| N3 | v1.1.0 scrambled-σ negative control | 5 models, seed 269009: ipTM 0.21–0.23, B→A PAE min 17.50–18.50 Å, σ pLDDT 28.2–29.6, contact prob 0.18; yet 127–199 pairs, 30–47 salt bridges (more than the real σ) | new | **this audit** |
| N4 | v1.1.0 five-body holoenzyme attempt | 5 models, seed 269003: pair_iptm A–E 0.84–0.89, E→A PAE min 2.80–4.80 Å, loop→RNA 1.39–1.94 Å (overlap); DNA pLDDT 28.9–33.0; σ–DNA pair_iptm 0.07–0.10, PAE min 18.3–21.0 Å; has_clash 0.0 but sub-2 Å overlaps | new | **this audit** |
| N5 | v1.1.0 monomer fold | 5 models, seed 269001: pTM 0.92 (5/5), has_clash 0.0; Cα pLDDT 93.74–94.11, all-atom 90.52–90.93; loop 710–716 all-atom 90.45–91.40; R565 all-atom 78.88–79.20; Cα RMSD vs complex chain A 0.93–1.89 Å; ΔpLDDT monomer − complex +1.9 to +2.5 (Cα) | new | **this audit** |

## Appendix C — Scrambled-σ negative control (5 models, seed 269009; full table in `results/af3_scrambled_table.csv`)

| model | ipTM | pTM | chain pTM A/B | PAE min B→A (Å) | PAE min A→B (Å) | interface PAE mean (Å) | σ pLDDT Cα / atom mean | contact A/B | pairs | salt br. | polar | bb H | min heavy (Å) | loop→σ (Å) | contact prob max (≥0.5 pairs) |
| ---: | ---: | ---: | --- | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 0 | 0.23 | 0.78 | 0.88 / 0.17 | 17.50 | 16.80 | 25.58 | 31.07 / 28.20 | 98 / 65 | 160 | 47 | 41 | 3 | 1.87 | 2.89 | 0.18 (0) |
| 1 | 0.23 | 0.78 | 0.88 / 0.17 | 18.40 | 18.00 | 25.09 | 32.05 / 29.05 | 108 / 73 | 199 | 43 | 58 | 3 | 1.70 | 2.26 | 0.18 (0) |
| 2 | 0.23 | 0.78 | 0.88 / 0.18 | 17.90 | 17.10 | 25.07 | 32.26 / 29.18 | 93 / 68 | 164 | 30 | 24 | 3 | 2.00 | 2.70 | 0.18 (0) |
| 3 | 0.22 | 0.78 | 0.88 / 0.18 | 18.50 | 19.20 | 24.46 | 32.68 / 29.59 | 84 / 52 | 127 | 32 | 25 | 1 | 1.91 | 2.96 | 0.18 (0) |
| 4 | 0.21 | 0.78 | 0.88 / 0.17 | 18.40 | 19.50 | 25.77 | 31.59 / 28.58 | 105 / 74 | 194 | 40 | 56 | 2 | 1.78 | 2.47 | 0.18 (0) |

## Appendix D — Five-body holoenzyme attempt (5 models, seed 269003; full table in `results/af3_5body_table.csv`)

| model | ipTM | pTM | chain pTM A/B/C/D/E | pair_iptm A–E | pair_iptm A–B | pair_iptm B–C | pair_iptm B–D | raw PAE min E→A (Å) | raw PAE min B→C (Å) | pLDDT C/D/E (atom) | loop→RNA (Å) | D716→RNA (Å) | min heavy A–E / B–C / B–D (Å) | <2 Å pairs A–E / B–C / B–D |
| ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| 0 | 0.68 | 0.80 | 0.92/0.44/0.18/0.18/0.03 | 0.89 | 0.67 | 0.09 | 0.09 | 3.00 | 19.10 | 31.43/32.22/69.31 | 1.66 | 1.66 | 0.73 / 0.70 / 0.93 | 8 / 9 / 23 |
| 1 | 0.67 | 0.81 | 0.92/0.45/0.19/0.18/0.03 | 0.88 | 0.71 | 0.09 | 0.09 | 3.30 | 21.00 | 32.41/32.99/65.28 | 1.84 | 1.84 | 0.75 / 1.54 / 1.54 | 7 / 4 / 6 |
| 2 | 0.59 | 0.77 | 0.90/0.43/0.17/0.17/0.02 | 0.87 | 0.31 | 0.10 | 0.10 | 2.80 | 18.30 | 29.68/31.59/58.28 | 1.94 | 1.94 | 1.94 / 1.54 / 0.90 | 1 / 7 / 10 |
| 3 | 0.55 | 0.78 | 0.90/0.41/0.17/0.16/0.02 | 0.84 | 0.53 | 0.07 | 0.07 | 3.60 | 20.20 | 28.86/31.40/58.98 | 1.39 | 1.39 | 0.93 / 1.93 / 0.52 | 7 / 2 / 21 |
| 4 | 0.47 | 0.77 | 0.89/0.43/0.18/0.17/0.02 | 0.84 | 0.44 | 0.08 | 0.09 | 4.80 | 18.90 | 28.86/29.77/53.97 | 1.57 | 1.57 | 1.50 / 0.99 / 0.57 | 4 / 1 / 5 |

## Appendix E — Files

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | this English manuscript |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab) |
| `README.md` | package overview and reproduction |
| `NOTICE.md` | attribution, AI collaboration, AF3 terms, what is not claimed |
| `CITATION.cff` | citation metadata |
| `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | MIT (code), CC BY 4.0 (text/data), AF3 output terms |
| `inputs/` | 4 AF3 job JSONs (all run: complex 269002, scrambled 269009, five-body 269003, monomer 269001), verified FASTA, sequence metadata, README |
| `scripts/00_verify_phase1_audit.py` | Phase 1 re-verification → `results/phase1_verification.json` |
| `scripts/01_analyze_af3_5models.py` | v1.0.0 real complex → `results/af3_5model_table.csv/.json`, `af3_summary.json`, `template_hits.json`, `verified_numbers.json` |
| `scripts/02_make_fig1_af3_confidence_pae.py` | Figure 1 |
| `scripts/03_make_fig2_interface_contacts.py` | Figure 2 |
| `scripts/04_make_fig3_locus_motif.py` | Figure 3 |
| `scripts/05_build_ko_pdf.py` | builds `MANUSCRIPT_KO.pdf` |
| `scripts/06_analyze_af3_v11_scrambled_5body.py` | v1.1.0 scrambled-σ control + five-body job → `results/af3_scrambled_table.csv/.json`, `af3_scrambled_summary.json`, `af3_5body_table.csv/.json`, `af3_5body_summary.json`, `v11_verified_numbers.json` |
| `scripts/07_make_fig4_v11.py` | Figures 4 and 5 |
| `scripts/08_analyze_af3_v11_monomer.py` | v1.1.0 monomer job → `results/af3_monomer_table.csv/.json`, `af3_monomer_summary.json`, `v11_monomer_verified.json` |
| `scripts/09_make_fig6_monomer.py` | Figure 6 |
| `results/` | all result JSON/CSV (incl. `v11_verified_numbers.json`, `v11_monomer_verified.json`) |
| `figures/` | six figures, PNG (300 dpi) + PDF (fig1–fig6) |

## Appendix F — Monomer job (5 models, seed 269001; full table in `results/af3_monomer_table.csv`)

| model | pTM | has_clash | Cα pLDDT mean | all-atom pLDDT mean | loop 710–716 all-atom pLDDT | R565 all-atom pLDDT | R565 Cα pLDDT | R677 Cα | R936 Cα | D712 Cα | D714 Cα | D716 Cα | PAE median (Å) | PAE <5 Å |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.92 | 0.0 | 94.11 | 90.93 | 90.87 | 79.20 | 93.47 | 95.90 | 85.30 | 94.66 | 93.55 | 93.64 | 4.40 | 0.571 |
| 1 | 0.92 | 0.0 | 94.01 | 90.82 | 91.40 | 79.03 | 93.37 | 96.10 | 84.70 | 94.96 | 93.85 | 94.04 | 4.50 | 0.562 |
| 2 | 0.92 | 0.0 | 94.06 | 90.86 | 91.01 | 78.88 | 93.17 | 95.80 | 85.30 | 94.76 | 93.45 | 93.74 | 4.50 | 0.561 |
| 3 | 0.92 | 0.0 | 93.74 | 90.52 | 90.45 | 78.94 | 93.17 | 95.80 | 83.20 | 94.56 | 92.85 | 93.44 | 4.60 | 0.541 |
| 4 | 0.92 | 0.0 | 93.81 | 90.58 | 90.51 | 79.14 | 93.37 | 95.70 | 84.30 | 94.36 | 93.15 | 93.44 | 4.60 | 0.542 |
