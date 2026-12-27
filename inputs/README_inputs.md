# #269 β/β′ 융합 mini-RNAP 입력 파일 (검증된 서열 · AF3 JSON)

> **업데이트: 2026-12-27 14:22 KST** · Version 1.0.0
> 이 폴더의 서열과 AF3 JSON은 공개 데이터(NCBI GenBank `MFKF01000180.1` · AlphaFold DB · UniProt)에서 검증해 만든 것입니다.
> **상태:** `af3_miniRNAP_269_ECFsigma_complex.json`(seed 269002)은 **실행 완료(5모델, 2026-12-27)** — 이 패키지의 Phase 2 결과가 그 출력입니다.
> `af3_miniRNAP_269_monomer.json`(seed 269001)과 `af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json`(seed 269003)은 **준비만 되었고 미실행**입니다.

## 1. 파일 목록

| 파일 | 내용 | 상태 |
| --- | --- | --- |
| `MINIRNAP_269_sequences_verified.fasta` | 검증 서열 6종 — mini-RNAP 1,001 aa · ECF σ 199 aa · promoter NTS 50 nt · promoter TS 50 nt · RNA 4-mer · YonO 대조 839 aa | — |
| `MINIRNAP_269_sequence_metadata.json` | 길이·SHA-256·검증 체크·모티프 좌표·설계 메모 | — |
| `af3_miniRNAP_269_monomer.json` | AF3 ① mini-RNAP 단독 (A0A1F6CQV8 = OGG51546.1, 1,001 aa), seed 269001 | **미실행** |
| `af3_miniRNAP_269_ECFsigma_complex.json` | AF3 ② mini-RNAP (A) + 짝 ECF σ (B: OGG51547.1, 199 aa), 1,200 aa, seed 269002 | **실행 완료 · 5모델** (`results/af3_5model_table.*`) |
| `af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json` | AF3 ③ mini-RNAP + ECF σ + promoter dsDNA (50 bp ×2) + 4-nt RNA, 5개 체인 1,304 잔기/nt, seed 269003 | **미실행** |

AF3 JSON은 AlphaFold Server(alphafoldserver.com) 업로드 형식(`dialect: "alphafoldserver"`, `version: 3`)입니다. 각 파일은 작업 1건짜리 리스트입니다. DNA는 단일가닥 타입 `dnaSequence` 2개(비주형 + 역상보 주형)로 넣었고, RNA는 `rnaSequence` 1개입니다.

## 2. 서열 출처 (모두 실측 검증)

| 항목 | 값 | 출처 |
| --- | --- | --- |
| mini-RNAP | **A0A1F6CQV8 / OGG51546.1 / A3F84_11330**, 1,001 aa | GenBank `MFKF01000180.1` (Candidatus Handelsmanbacteria bacterium RIFCSPLOWO2_12_FULL_64_10, scaffold MFKF01000180, 11,035 bp) CDS 7,232–10,237 (−). AlphaFold DB 모델 `AF-A0A1F6CQV8-F1` (v6) 서열과 **100% 동일**. UniProt A0A1F6CQV8은 DELETED. |
| 짝 ECF σ | **OGG51547.1 / A3F84_11335**, 199 aa | 같은 scaffold, CDS 10,239–10,838 (−), mini-RNAP 바로 위(전사 방향), 사이 간격 1 nt(10,238). |
| promoter 모티프 | `GAAC-N16-GTGTC` = **GAACCTTTGTCTCTCCGCCGGTGTC**, σ 시작코돈 기준 **−45 ~ −21** | 같은 scaffold 상류 서열(비주형/코딩 가닥 5′→3′). |
| promoter dsDNA (NTS) | 50 bp: `AGAAAAAAATGAACCTTTGTCTCTCCGCCGGTGTCCTGGGGCATAGAGGG` (−55 ~ −6) | 10 nt 5′ flank + 25 nt 모티프 + 15 nt 3′ flank |
| promoter dsDNA (TS) | NTS의 역상보 `CCCTCTATGCCCCAGGACACCGGCGGAGAGACAAAGGTTCATTTTTTTCT` | 직접 계산 |
| RNA 4-mer | **`CAUA`** — σ ATG 기준 −14..−11 | 예측 TSS = −10 헥사머(GTGTC) 끝(−21) + 7 nt 관례(σ70 기준). **TSS는 예측값** |
| 대조 YonO | O31945, 839 aa | UniProt (원문·Forrest 2017) |

검증 체크(모두 True): homolog == AFDB 서열, 길이(1001/199), 모티프 존재, 50 bp 창, TS=역상보, RNA가 창 안에 포함. 상세는 `MINIRNAP_269_sequence_metadata.json`.

## 3. 설계 근거 · 주의점

- **왜 이 σ인가**: 원문 Data 목록의 UniProt 13종에는 모델링된 미배양 carrier(A0A1F6CQV8)의 σ가 없었다. 그 대신 carrier MAG scaffold `MFKF01000180.1`에서 mini-RNAP 바로 위 유전자(A3F84_11335 → **OGG51547.1**)를 찾아 짝 σ로 썼다 — 실측 synteny 5/5 loci 중 하나이며, 이 패키지의 핵심 복구 결과다.
- **DNA 창**: 모티프(−45..−21) 양옆 10/15 bp를 넣어 50 bp 이중가닥으로 만들었다. 시작코돈 ATG는 창 밖(−1)이므로 모티프·TSS만 포함한다.
- **RNA**: "비주형 RNA 합성"인지 "primer 공급"인지 아직 모르므로(원문 follow-up 1) **TSS에서 시작하는 4-nt RNA**를 가정으로 넣었다. RNA 위치는 가정임을 명시해야 한다. 대안: (a) RNA 없는 3자 복합체, (b) 3-nt nanoRNA.
- **provenance**: 이 scaffold는 PRJNA288027(Anantharaman et al. 2016 Nat Commun, aquifer MAG).
- **음성 대조**: 준비되지 않았다(v1.1.0 대상).

## 4. 미실행 작업 재개 안내

1. https://alphafoldserver.com 로그인 → JSON 파일 업로드(또는 Paste JSON).
2. 우선순위 권장: ① `af3_miniRNAP_269_monomer` ② `af3_miniRNAP_269_ECFsigma_promoterDNA_RNA` ③ 음성 대조 σ(비짝 ECF σ / 스크램블 σ).
3. 결과 ZIP을 받으면 `research/minirnap-269/af3/<job_name>/`에 풀고, `scripts/01_analyze_af3_5models.py`의 경로·상수(`PREFIX`, `SEED`, `N_A`, `N_B`)를 맞춰 재실행.
4. 총 크기: 1,001 / 1,200 / 1,304 — AlphaFold Server 한도 이내. 리간드·이온 없음.
