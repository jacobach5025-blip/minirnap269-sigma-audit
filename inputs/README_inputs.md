# #269 β/β′ 융합 mini-RNAP 입력 파일 (검증된 서열 · AF3 JSON)

> **업데이트: 2026-12-27 15:05 KST** · Version 1.1.0 (local build pending release)
> 이 폴더의 서열과 AF3 JSON은 공개 데이터(NCBI GenBank `MFKF01000180.1` · AlphaFold DB · UniProt)에서 검증해 만든 것입니다.
> **상태 (v1.1.0): 4개 작업 모두 실행 완료 (작업당 5모델, 총 20모델)** — ① monomer seed 269001 (`research/minirnap-269/af3_monomer/`) ② complex seed 269002 (`af3_miniRNAP_sigma/`) ③ promoterDNA_RNA seed 269003 (`af3_sigma_DNA_RNA4/`, 제출 이름 `miniRNAP269_sigma_DNA_RNA4`) ④ scrambled σ seed 269009 (`af3_sigma_scrambled/`).

## 1. 파일 목록

| 파일 | 내용 | 상태 |
| --- | --- | --- |
| `MINIRNAP_269_sequences_verified.fasta` | 검증 서열 6종 — mini-RNAP 1,001 aa · ECF σ 199 aa · promoter NTS 50 nt · promoter TS 50 nt · RNA 4-mer · YonO 대조 839 aa | — |
| `MINIRNAP_269_sequence_metadata.json` | 길이·SHA-256·검증 체크·모티프 좌표·설계 메모 | — |
| `af3_miniRNAP_269_monomer.json` | AF3 ① mini-RNAP 단독 (A0A1F6CQV8 = OGG51546.1, 1,001 aa), seed 269001 | **실행 완료 · 5모델** (`results/af3_monomer_table.*`) |
| `af3_miniRNAP_269_ECFsigma_complex.json` | AF3 ② mini-RNAP (A) + 짝 ECF σ (B: OGG51547.1, 199 aa), 1,200 aa, seed 269002 | **실행 완료 · 5모델** (`results/af3_5model_table.*`) |
| `af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json` | AF3 ③ mini-RNAP + ECF σ + promoter dsDNA (50 bp ×2) + 4-nt RNA, 5개 체인 1,304 잔기/nt, seed 269003 | **실행 완료 · 5모델** (`results/af3_5body_table.*`). 제출 이름 `miniRNAP269_sigma_DNA_RNA4` (준비 이름 `miniRNAP_269_A0A1F6CQV8_sigma_promoterDNA_RNA4`; 서열 동일) |
| `af3_miniRNAP_269_ECFsigma_scrambled.json` | AF3 ④ 음성 대조: mini-RNAP + **서열 스크램블 σ** (199 aa; M1 고정; 아미노산 조성 100 % 동일; 서열 동일성 7.0 %), seed 269009 | **실행 완료 · 5모델** (`results/af3_scrambled_table.*`) |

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
- **음성 대조**: `af3_miniRNAP_269_ECFsigma_scrambled.json` (seed 269009; 서열 스크램블 σ, M1 고정, 조성 100 % 동일, 동일성 7.0 %)을 v1.1.0에서 실행. **접힌 비짝 ECF σ 대조는 아직 미실행** (v1.2.0 대상).

## 4. 실행 현황 · 남은 작업

1. 실행 완료: ① monomer 269001 ② complex 269002 ③ promoterDNA_RNA 269003 ④ scrambled σ 269009 — 결과는 `research/minirnap-269/{af3_monomer,af3_miniRNAP_sigma,af3_sigma_DNA_RNA4,af3_sigma_scrambled}/`에 있고, 분석 스크립트 `01`, `06`, `08`이 읽는다.
2. 남은 대조(미실행): 접힌 비짝 ECF σ (같은 게놈의 다른 ECF σ 128개 중 하나), 전하 역전 접힌 σ. https://alphafoldserver.com 로그인 → JSON 업로드.
3. 결과 ZIP을 받으면 `research/minirnap-269/af3_<job>/`에 풀고, 새 job용 분석 스크립트를 만든다(기존 `06`/`08` 패턴).
4. 크기: 1,001 / 1,200 / 1,304 잔기 — AlphaFold Server 한도 이내. 리간드·이온 없음.
