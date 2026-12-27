# scripts/ — execution notes

**업데이트: 2026-12-27 15:05 KST** · Version 1.1.0 (local build pending release) · Author Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561

## Phase 1 re-verification (this paper, §3.1)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `00_verify_phase1_audit.py` | `../../../research/minirnap-269/data/carrier_MFKF_scaffold.gb` (GenBank MFKF01000180.1), `data/genomes/{caps,GCA_021371935.1,GCA_039679645.1,GCA_057547955.1}/` (NCBI Datasets packages), `data/structures/AF-A0A1F6CQV8-F1-model_v6.pdb`, `data/uniprot_A0A1F6CQV8_inactive.json`, `results/*.json` (Phase 1 analysis), `inputs/MINIRNAP_269_sequences_verified.fasta` | `phase1_verification.json` — carrier CDS coordinates/translations/gap/motif, 4-genome synteny, ECF-size σ (132) motif specificity (4 paired vs 0/128), ordinary RNAP subunits, ±20 kb mobility, active site 12/12, TM 0.929 / gap −0.5 → 0.600, prior-audit ledger, `checks_summary` |

Recomputed from raw genomic files (no network): the carrier CDS translations equal the input FASTA (1,001 / 199 aa), 1-nt gap at 10,238, motif `GAACCTTTGTCTCTCCGCCGGTGTC` at −45; four genomes: σ immediately upstream in transcription direction, same strand, gap −4 / −1 / −1 / −4 (negative = bp overlap), motif −47 / −47 / −47 / −67; specificity 4 / 132 = paired 4, other 0 / 128; ordinary subunits β, β′, α 4/4, ω 3/4; mobility 0; active site 12/12; TM 0.929 (987 pairs) vs 0.600 (652 pairs) at gap −0.5.

## AF3 five-model complex (this paper, §3.2)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `01_analyze_af3_5models.py` | AF3 output folder (`--af3-root`, default `../../../research/minirnap-269/af3_miniRNAP_sigma`): `fold_minirnap269_sigma_summary_confidences_{0..4}.json`, `fold_minirnap269_sigma_full_data_{0..4}.json`, `fold_minirnap269_sigma_model_{0..4}.cif`, `templates/*_query_to_hit.json` + template CIFs, `fold_minirnap269_sigma_job_request.json`; `inputs/af3_miniRNAP_269_ECFsigma_complex.json`; `data/structures/AF-A0A1F6CQV8-F1-model_v6.pdb` (unbound SASA reference) | `af3_5model_table.csv` (69 columns × 5 models), `af3_5model_table.json` (nested: per-model details, contact lists, residue contact matrices, residue-pair contact matrix, catalytic geometry, per-residue pLDDT and min-PAE profiles, RMSD matrices), `af3_summary.json`, `template_hits.json`, `verified_numbers.json` (headline numbers + SHA-256 of tables + job-request check) |
| `02_make_fig1_af3_confidence_pae.py` | `results/af3_5model_table.csv`, `af3_5model_table.json`, `af3_summary.json` | `figures/fig1_af3_5model_confidence_and_pae.png` (3960 × 2520 px, 300 dpi) + `.pdf` |
| `03_make_fig2_interface_contacts.py` | same | `figures/fig2_interface_contacts_and_residue_map.png` (3960 × 2580 px, 300 dpi) + `.pdf` |
| `04_make_fig3_locus_motif.py` | `results/phase1_verification.json` | `figures/fig3_locus_synteny_and_motif_specificity.png` (4020 × 2760 px, 300 dpi) + `.pdf` |
| `05_build_ko_pdf.py` | `figures/*.png`, Noto Sans/Serif KR fonts under `reports/assets/fonts/` (numbers embedded in the builder from `results/`) | `MANUSCRIPT_KO.pdf` (Korean PDF; cover, doc info, version history, header/footer with `업데이트` stamp, figures 1–6) |

Raw AF3 outputs are **not redistributed** (AlphaFold Server Output Terms of Use). `01_analyze_af3_5models.py` verifies job name, seed, both chain sequences and lengths against the job request and against `inputs/af3_miniRNAP_269_ECFsigma_complex.json` (all match; `results/verified_numbers.json → job_request_check`).

## v1.1.0 – scrambled-σ control, five-body holoenzyme and monomer (§3.3–3.5)

| Script | Reads | Writes (`results/`, `figures/`) |
| --- | --- | --- |
| `06_analyze_af3_v11_scrambled_5body.py` | `--scrambled-root` (default `../../../research/minirnap-269/af3_sigma_scrambled`; `fold_minirnap269_sigma_scrambled_*`), `--fivebody-root` (`af3_sigma_DNA_RNA4`; `fold_minirnap269_sigma_dna_rna4_*`), `--real-root` (`af3_miniRNAP_sigma`; used for the real loop→σ distance and atom-mean pLDDT), `inputs/af3_miniRNAP_269_ECFsigma_scrambled.json`, `inputs/af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json`, `results/af3_5model_table.json`, `af3_summary.json` | `af3_scrambled_table.csv/.json`, `af3_scrambled_summary.json`, `af3_5body_table.csv/.json`, `af3_5body_summary.json`, `v11_verified_numbers.json` |
| `07_make_fig4_v11.py` | `results/af3_5model_table.csv`, `af3_scrambled_table.csv`, `af3_5body_table.csv`, `af3_5body_summary.json`, `v11_verified_numbers.json` | `figures/fig4_scrambled_sigma_vs_real_5body.png/.pdf` (4680 × 3120 px, 300 dpi), `figures/fig5_fivebody_holoenzyme.png/.pdf` (4680 × 3120 px, 300 dpi) |
| `08_analyze_af3_v11_monomer.py` | `--monomer-root` (`af3_monomer`; `fold_minirnap_269_a0a1f6cqv8_monomer_*`), `inputs/af3_miniRNAP_269_monomer.json`, `results/af3_5model_table.json`, `af3_scrambled_table.csv`, `v11_verified_numbers.json` | `af3_monomer_table.csv/.json`, `af3_monomer_summary.json`, `v11_monomer_verified.json` |
| `09_make_fig6_monomer.py` | `results/af3_monomer_table.csv`, `af3_monomer_summary.json`, `af3_5model_table.csv/.json`, `af3_scrambled_table.csv`, `v11_verified_numbers.json` | `figures/fig6_monomer_vs_complex.png/.pdf` (4680 × 3300 px, 300 dpi) |

v1.1.0 metric additions (same definitions as `01_analyze_af3_5models.py` plus):

- **all-atom mean pLDDT** per chain: mean of mmCIF `B_iso_or_equiv` over all heavy atoms (= `full_data.atom_plddts` per chain). Protein chains report both Cα mean and all-atom mean; v1.0.0 reported Cα mean only.
- **severe overlap**: inter-chain heavy-atom pairs < 2.0 Å (and < 1.0 Å). Note AF3 `has_clash` is 0.0 even when such overlaps exist (five-body job).
- **five-body pairwise metrics** for every unordered chain pair: minimum heavy-atom distance, heavy-atom pairs ≤ 4.5 Å, residue-pair contacts, contact residues, PAE minima in both directions (raw PAE matrix), summary chain_pair_iptm / chain_pair_pae_min; chain pTM/pLDDT per chain; sequence read-back (C/D/E) and C–D WC-like base pairs (≥2 N/O contacts ≤ 3.5 Å); catalytic geometry (loop 710–716 and D712/D714/D716/R677/R936 to RNA/DNA); cross-model RMSD (1,304 Cα/C1′, A, B, C+D duplex, E).
- **monomer**: pTM = chain pTM (ipTM is null for one chain), Cα and all-atom pLDDT, loop 710–716 and R565 pLDDT (all-atom and Cα), PAE median / fraction < 5 Å, per-residue Cα pLDDT profile, self-RMSD and cross-job Kabsch Cα RMSD vs complex chain A and scrambled-chain A.
- **same-convention pLDDT comparisons** between jobs (Cα mean vs Cα mean; all-atom vs all-atom).

### Metric definitions (as implemented in `01_analyze_af3_5models.py`)

- ipTM / pTM / ranking_score / has_clash / fraction_disordered / chain_ptm / chain_iptm / chain_pair_iptm / chain_pair_pae_min: verbatim from `summary_confidences_*.json`.
- Cross-chain PAE minimum: min of the full 1,200 × 1,200 PAE matrix in each direction (A→B, B→A); location recorded. Interface PAE: mean/median/min/max of the PAE sub-matrix over residue pairs in heavy-atom contact (≤4.5 Å) in that model. Cross-chain distribution: fractions of all 199 × 1,001 A→B pairs with PAE <5 / <10 / <20 Å and the median (derived statistics only — the PAE matrix is not redistributed).
- pLDDT: Cα `B_iso_or_equiv` of the mmCIF (chain A and chain B label_seq_id both start at 1; parsed separately).
- Contact residue (primary): ≥1 heavy atom ≤4.5 Å from any heavy atom of the other chain (same convention as #306). Residue-pair contact: min heavy-atom distance ≤4.5 Å. Side-chain polar contact: side-chain N/O atom pair ≤3.5 Å. Salt bridge: oppositely charged side-chain groups (Asp/Glu O vs Arg/Lys/His N) with any atom pair ≤4.0 Å. Backbone H-bond: inter-chain backbone N/O ≤3.5 Å.
- SASA: Shrake–Rupley, 128 sphere points, radii C 1.70 / N 1.55 / O 1.52 / S 1.80 Å; computed on all 9,429 heavy atoms of the complex, and on the unbound AlphaFold DB model `AF-A0A1F6CQV8-F1` v6 (chain A alone, 7,761 heavy atoms).
- Catalytic-site geometry: nearest σ heavy-atom distance from D712/D714/D716 carboxylate atoms (CG/OD1/OD2), R677 guanidinium (NH1/NH2/NE/CZ), R936, and R565 (R278-equivalent) side chain; number of σ heavy atoms within 4.5 Å of the loop 710–716 and the σ residue numbers involved.
- Cross-model reproducibility: Kabsch Cα RMSD (SVD fit, no reflection) over all 5×5 model pairs for complex (1,200 Cα), chain A, chain B, 5/5 core interface A (53), core interface B (38), catalytic loop 710–716 (7).
- AF3 template hits: `templates/*_query_to_hit.json` (aligned length, query/template ranges); PDB id and description parsed from the template CIF header.

## Reproduction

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

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24`.
