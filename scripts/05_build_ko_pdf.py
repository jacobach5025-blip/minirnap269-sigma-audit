#!/usr/bin/env python3
"""2026 #269 mini-RNAP + ECF σ 독립 감사 국문 프리프린트 PDF 빌더 (ReportLab).

산출물:
  publish/minirnap269-sigma-audit/MANUSCRIPT_KO.pdf
"""
import os
import shutil

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("MINIRNAP269_UPDATE_TS") or "2026-12-27 14:22 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-27"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
FIG_DIR = os.path.join(PKG, "figures")
PKG_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#2B6F6E")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.1, leading=12.6,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.4, leading=11.1,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.3, leading=8.6,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.6)
S["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.2, leading=10.7,
                            textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.45, leading=12.8,
                         textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=4.0, spaceAfter=1.6, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                            textColor=MUTED, alignment=TA_LEFT)
S["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.6, leading=12.6,
                            textColor=NAVY, alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(FIG_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption}', S["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), S["callout_t"])], [Paragraph(text, S["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


TITLE_KO = "Claude Conjecture #269 독립 컴퓨테이션 감사 — β/β′ 융합 mini-RNAP + ECF σ"
SUBTITLE_KO = ("β/β′ 융합 소형 RNA 중합효소 × ECF σ OGG51547.1 · 5/5 locus synteny · GAAC-N16-GTGTC 4/4 vs 0/128 · "
               "AF3 복합체 5모델(1,200 aa) · 선행 감사 0팀(검색된 공개 인덱스 범위)")


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.9)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #269  ·  β/β′ FUSED mini-RNAP + ECF σ  ·  5/5 LOCI  ·  4/4 vs 0/128 MOTIF  ·  AF3 5 MODELS")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.8)
    c.drawString(LM + 2, H - 190, "Claude Conjecture #269")
    c.setFont("NotoSerifKR-Black", 20.4)
    c.drawString(LM + 2, H - 228, "β/β′ 융합 mini-RNAP + 짝 ECF σ")
    c.drawString(LM + 2, H - 262, "독립 컴퓨테이션 감사 프리프린트")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, H - 286,
                 "5/5 locus synteny · GAAC-N16-GTGTC 4/4 vs 0/128 · 활성부위 12/12 NADFDGD · TM 0.929 · AF3 복합체 5모델(seed 269002, 1,200 aa)")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, H - 303,
                 "— “AF3는 짝 σ를 NADFDGD 촉매 루프 가장자리와 R565(R278 등가)에 붙였지만, σ 사슬 pTM 0.47–0.48 · 음성 대조 없음 · 습식 검증 없음”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM + 4, H - 320,
                 "AF3 1잡(5모델, seed 269002) · GenBank MFKF01000180.1(11,035 bp) · 게놈 4종(NCBI Datasets) · AlphaFold DB AF-A0A1F6CQV8-F1 v6 · PDB 6ALH · UniProt/UniParc")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 338, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 360, "핵심 수치 — #269 mini-RNAP × ECF σ OGG51547.1", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 118
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("σ 복구 OGG51547.1", "199 aa", "MFKF01000180.1 10,239–10,838(−)\nmini-RNAP와 1 nt 간격 · motif −45", NAVY),
        ("synteny · motif", "5/5 · 4/4", "132 ECF σ 중 strict motif 4개 = 짝 σ\n다른 σ 0/128 · variant 0", GREEN),
        ("AF3 복합체 (5모델)", "ipTM 0.74–0.75", "PAE min 2.2–2.3 Å (B49–A578)\n코어 53+38 잔기 · 80 쌍 · 염교 19–38", TEAL),
        ("자기반증", "σ pTM 0.47–0.48", "σ pLDDT 65.2–66.7 · 접촉쌍 PAE 평균 14–17 Å\n음성 대조·DNA/RNA·습식 미실행", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.5)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 14.4 if len(val) < 10 else 12.0)
        c.drawString(cx + 6, py + ph - 50, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 5.2)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 68 - k * 9, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 578, 2.2, 42, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.7)
    c.drawString(LM + 18, H - 550,
                 "“원문 Data 목록에서 빠진 carrier의 짝 σ를 같은 scaffold MFKF01000180.1에서 OGG51547.1(199 aa)로 직접 발굴했다.”")
    c.drawString(LM + 18, H - 565, "“AF3는 그 σ를 NADFDGD 루프 가장자리(R565–σ D47 염교)에 붙였지만, σ 자체 신뢰도는 낮다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM + 18, H - 580, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 668, W - 2 * LM - 8, 54
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("5/5 synteny · motif", "지지", "σ 바로 위 · GAAC-N16-GTGTC 4/4 vs 0/128", GREEN),
        ("활성부위 · fold", "재현", "12/12 NADFDGD · TM 0.929(근사, gap 민감)", GOLD_DARK),
        ("AF3 복합체", "부분적 지지", "ipTM 0.74–0.75 · 루프 가림 ≤3.2 %", TEAL),
        ("기능(전사·결합)", "미검증", "음성 대조·DNA/RNA·in vitro 없음", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 7.2)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.6)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.7)
        c.drawString(cx + 8, vy + 9, verdict)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-27 (KST)", LM + 4),
        ("작성일", "2026-12-27", LM + 118),
        ("업데이트", UPDATE_TS, LM + 192),
        ("버전", VERSION, LM + 382),
        ("작성", "길보다 (@gilboda1), Ph.D.", LM + 432),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 7.0 if lab != "작성" else 6.4)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI 미할당) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: 길보다(@gilboda1), Ph.D. · 의료 조언 아님")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스 범위) · 로컬 패키지(미투고)")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/00_verify_phase1_audit.py · scripts/01_analyze_af3_5models.py로 재현 · AF3 출력은 Output Terms 적용 (좌표·PAE 행렬 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © 길보다")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM, H - 46, "Claude Conjecture #269 독립 감사 — β/β′ 융합 mini-RNAP + ECF σ OGG51547.1 · AF3 복합체 5모델")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI 미할당)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="길보다 (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #269 독립 감사 — β/β′ 융합 mini-RNAP + ECF σ OGG51547.1 · 5/5 synteny · motif 4/4 vs 0/128 · AF3 5모델",
                                 keywords="Claude Conjecture 269; mini-RNAP; ECF sigma; OGG51547.1; OGG51546.1; A0A1F6CQV8; GAAC-N16-GTGTC; AlphaFold Server; AF3; NADFDGD",
                                 creator="길보다 (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #269(버전 3, 2026-12-17)는 여러 세균이 <b>β/β′ 융합 소형 RNA 중합효소(mini-RNAP, ~1,000 aa)</b>를 <b>ECF σ 인자</b> 바로 옆에 암호화하며, "
        "이 짝이 통상적 RNAP와 다른 전사 관련 계라고 제안한다. 원문은 241종·257 homolog·2,072개 접촉 분석, 후보 프로모터 모티프 <code>GAAC-N15–17-GTGTC</code>, "
        "그리고 <i>E. coli</i> β+β′ 대비 AlphaFold DB 모델 TM-score 0.94를 보고한다. 원문 Data 목록(UniProt 13종)에는 모델링된 미배양 carrier의 σ가 <b>없다</b>.", "abstract"))
    st.append(P(
        "<b>방법.</b> <i>Phase 1(재검증):</i> GenBank <code>MFKF01000180.1</code>(11,035 bp, Candidatus Handelsmanbacteria MAG, PRJNA288027)의 carrier 좌석 재파싱·재번역; "
        "게놈 4종(NCBI Datasets: GCF_003574315.2 · GCA_021371935.1 · GCA_039679645.1 · GCA_057547955.1)의 synteny 및 ECF 크기 σ(140–320 aa) 전체의 모티프 특이성 스캔; "
        "활성부위 매핑; PDB 6ALH 대비 자체 multi-start 구조정렬; ±20 kb 이동성 유전자 스캔; 선행 감사 원장. "
        "<i>Phase 2(AlphaFold Server, AF3):</i> 작업 1건 × 모델 5개 — <code>miniRNAP269_sigma</code>, seed <code>269002</code>, 사슬 A = mini-RNAP(A0A1F6CQV8 / OGG51546.1, 1,001 aa) + "
        "사슬 B = 이 감사에서 복구한 짝 ECF σ(OGG51547.1, 199 aa) = <b>1,200 aa</b>. ipTM·pTM·사슬 pTM·교차 PAE·pLDDT·계면 접촉·촉매 부위 기하·SASA·모델 간 Kabsch Cα RMSD·AF3 템플릿을 원시 출력에서 Python으로 재계산했다.", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>carrier σ 복구</b> — 같은 scaffold에서 <b>OGG51547.1</b>(A3F84_11335, 199 aa, 같은 − 가닥), mini-RNAP CDS(A3F84_11330 = OGG51546.1 = A0A1F6CQV8, 1,001 aa)와 <b>1 nt 간격</b>(10,238), "
        "σ 시작코돈 기준 <b>−45..−21</b>에 <code>GAACCTTTGTCTCTCCGCCGGTGTC</code>. UniProt A0A1F6CQV8은 <b>DELETED</b>(UniParc UPI0008C55A8F)이며 GenBank OGG51546.1로 복구된다. "
        "(2) <b>synteny 5/5</b> — 모든 5 locus에서 ECF σ가 mini-RNAP 바로 위(전사 방향 offset 1), 같은 가닥, 1–4 bp 겹침(4/5) 또는 1-nt 간격(carrier); 모티프 5/5(−47, −47, −47, −67, −45). "
        "(3) <b>모티프 특이성 4/4 vs 0/128</b> — 4개 게놈의 ECF 크기 σ 132개 중 strict 모티프는 4개(모두 짝 σ), 다른 σ 0/128, variant-only 0. β·β′·α는 4/4, ω는 3/4 주석; ±20 kb 이동성 유전자 0/4. "
        "(4) <b>활성부위 12/12</b> — β′ R677·N710·D712·D714·D716·R936 및 β E287·D288·K309·K317·R350·H425 동일; DxDxD <code>NADFDGD</code> 710–716; σ-facing R275→A562(부재), R278→R565(보존), E295→A582(부재). "
        "(5) <b>구조</b> — AFDB <code>AF-A0A1F6CQV8-F1</code> v6 vs 6ALH 자체 TM <b>0.929</b>(987쌍, Cα 중앙 1.70 Å; gap −0.5에서 0.600, gap 민감). "
        "(6) <b>AF3 복합체(5모델)</b> — ipTM <b>0.74–0.75</b>, pTM <b>0.84–0.85</b>, has_clash 0.0 (5/5); 교차 PAE 최소 <b>2.20–2.30 Å</b>(σ→mini-RNAP, σ-B49–A578 5/5) 및 2.50–2.70 Å(A→B); "
        "mini-RNAP pLDDT <b>91.57–91.84</b>; <b>σ pLDDT 65.17–66.70, σ 사슬 pTM 0.47–0.48</b>. 계면(≤4.5 Å 중원자): 모델별 A 64–89 · B 49–66 잔기, <b>5/5 코어 53(A) + 38(B), 80 잔기 쌍</b>; "
        "최소 골격 거리 2.48–3.12 Å; 모델별 염교 19–38 · 측쇄 극성 접촉 30–38 · 골격 H-bond 1–3. σ는 <b>NADFDGD 루프 가장자리</b>에 붙는다 — D712/D714/D716 카복실기가 σ 원자에서 2.76–5.60 Å"
        "(D712 3.54–4.31 · D714 3.69–5.07 · D716 2.76–5.60 Å; σ F110이 D714/D716에 밀착), R677 2.46–5.61 Å, 보존된 R565는 σ D47과 염교(3.09–3.29 Å). "
        "루프는 용매에 노출된 채다(SASA 617.4–631.0 Å² vs 비결합 AFDB 637.9 Å², 가림 ≤3.2 %). 그러나 접촉 잔기 쌍의 계면 PAE 평균 14.4–16.8 Å(중앙 15.5–17.8), A→B 전체 쌍 PAE 중앙 15.9–17.1 Å, "
        "σ C-말단 절반은 모델 간 재배향(사슬 B RMSD 최대 14.4 Å; 사슬 A 0.33–0.48 Å; 코어 계면 A 0.24–0.38 Å). "
        "(7) <b>AF3 템플릿</b> — 사슬 A는 세균 RNAP β(6WVJ, 7MKN), 사슬 B는 ECF σ 구조(6IN7 σH, 1OR7 σE, 5WUQ SigW, 6JCY SigH/SigE; 199잔기 중 155–189 정렬)에 기반. "
        "(8) <b>선행 감사 원장</b> — 검색된 공개 인덱스(GitHub API·Zenodo API·Europe PMC·웹 검색·EvoMeter 스냅샷)에서 #269 선행 감사 <b>0팀</b>; X 미검색 <b>[미확인]</b>; 우선권 주장 아님.", "abstract"))
    st.append(P(
        "<b>결론.</b> #269의 독립 검증 가능한 핵심은 재현된다: 5/5 좌석 짝, 강하게 특이적인 모티프(4/4 vs 0/128), 12/12 촉매 부위, β/β′-유사 fold(TM 0.93). "
        "새 AF3 복합체는 짝 σ를 양전하·염기성 표면 패치에 얹어 <code>NADFDGD</code> 루프 가장자리와 보존된 R278 등가 R565에 닿게 하지만, "
        "σ fold 자체의 신뢰도가 낮고(사슬 pTM 0.47–0.48, pLDDT 65–67) σ 사슬은 템플릿 기반이며, 계면은 한 패치(PAE 최소 2.2–2.3 Å)만 확실하고(전체 교차 PAE 중앙 ~16 Å), "
        "<b>음성 대조(비짝·스크램블 σ), 프로모터 DNA/RNA 복합체, 습식 실험은 하지 않았다</b>. 따라서 이 복합체는 <b>가설 생성용 구조 관찰</b>이며 전사·σ 결합·촉매의 증거가 아니다. "
        "원문의 대규모 통계(241종·2,072 homolog·dN/dS·접촉 순위 백분위)는 <b>재현하지 못했다 [미확인]</b>.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P("<b>키워드:</b> Claude Conjecture #269 · mini-RNAP · β/β′ 융합 · ECF σ · OGG51547.1 · OGG51546.1 · A0A1F6CQV8 · "
                "GAAC-N16-GTGTC · synteny · AlphaFold Server · AF3 · 계면 · PAE · NADFDGD · 활성부위", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #269 독립 컴퓨테이션 감사 — β/β′ 융합 mini-RNAP + ECF σ OGG51547.1: 5/5 synteny, 모티프 특이성 4/4 vs 0/128, GenBank σ 복구, AF3 복합체 5모델"],
        ["저자 · ORCID", "길보다 (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음"],
        ["상태", "로컬 preprint 패키지(미투고 · DOI 미할당) · 공개 GitHub push/Zenodo 없음"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-27 (KST): GenBank MFKF01000180.1 · NCBI Datasets 게놈 4종 · AlphaFold DB AF-A0A1F6CQV8-F1 v6 · PDB 6ALH · UniProt/UniParc · AF3 1잡(5모델, seed 269002)"],
        ["AF3 입력", "실행 1건: mini-RNAP(A0A1F6CQV8/OGG51546.1, 1,001 aa) + ECF σ(OGG51547.1, 199 aa), 1,200 aa (seed 269002). 미실행: 단독(269001), σ+promoter DNA/RNA(269003), 음성 대조"],
        ["라이선스", "코드 MIT · 문서·표·그림 CC BY 4.0 · AF3 파생 데이터는 AlphaFold Server Output Terms of Use"],
        ["정직성 고지", "검색된 공개 인덱스에서 #269 선행 감사 0팀(우선권 주장 아님, X 미검색). 원문 대규모 통계 10여 건 [미확인]. 음성 대조·DNA/RNA·in vitro 미실행. σ 사슬 pTM 0.47–0.48."],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-27<br/><b>업데이트: {UPDATE_TS}</b>",
         "초판(로컬 전용 패키지, <code>publish/minirnap269-sigma-audit/</code>; 미투고 · DOI 미할당). Phase 1 재검증(carrier σ OGG51547.1 복구; 5/5 synteny; 4/4 vs 0/128 모티프; "
         "활성부위 12/12; TM 0.929), AF3 복합체 1잡·5모델 원시 출력 전수 재계산(<code>scripts/01_analyze_af3_5models.py</code> → <code>results/af3_5model_table.csv/.json</code>, "
         "<code>af3_summary.json</code>, <code>template_hits.json</code>, <code>verified_numbers.json</code>), 그림 1–3(300 dpi PNG+PDF), 모델별 표(부록 A1), 주장별 판정(부록 B1)."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 1잡(5모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #269이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #269(버전 3, 2026-12-17T16:21:39Z 공개; 상태 <code>conjecture</code>·Open — Being tested/Grant in review 라벨 없음; "
        "<code>conjectures.claude.com/genome-gazing/269</code>; page <code>content_sha256 1018a30d…9400e00</code>)의 제목은 «여러 세균에서 σ 인자 옆에 암호화된 단백질이 소형 RNA 중합효소일 수 있다»이다[1]. 핵심 주장은 다음과 같다.", "body"))
    t_claims = [
        ["#", "난제 #269 주장", "원문 수치"],
        ["C1", "GTDB r232에서 β/β′ 융합 소형 homolog(~1,040 aa)가 241종에 존재(257 homolog / 199,923 대표게놈). 통상 β/β′를 대체하지 않으며, 단일 contig 53종 모두 통상 subunit도 보유.", "241종 · 257 · ~1,040 vs 2,749 aa · 53/53"],
        ["C2", "8문 스캔에서 미니 homolog 상류 3유전자 내 ECF σ(161/167; 상류 σ 207/212종). 후보 프로모터 모티프 <code>GAAC-N15–17-GTGTC</code>가 짝 σ 21/22, 비짝 σ 0/57.", "161/167 · 207/212 · 21/22 · 0/57"],
        ["C3", "금속결합 Asp D462/D464가 2,054/2,072(99.1 %) 보존; 활성부위 12잔기 보존; dN/dS 0.12–0.23(18속); flap·lobe 2·trigger loop 결손, bridge helix·양 DPBB 보존.", "2054/2072 · 12잔기 · 0.12–0.23"],
        ["C4", "AlphaFold DB 모델이 <i>E. coli</i> β+β′과 TM-score 0.94; coiled-coil R275·E295은 191/191 부재, R278은 보통 보존; OpenDDE σ docking은 비특이적(음성 대조 3/9도 dock).", "0.94 · 191/191 · 8.3–15.7 vs 3.5–4.8 Å"],
        ["C5", "단일 contig 53종에서 20 kb 내 recombinase/conjugation 없음; IMG/VR 바이러스 상동 0/255(YonO 428/500); synteny 36백분위(P=0.022).", "0/255 · 36%ile"],
        ["F1/F2", "후속 질문: mini-RNAP이 짝 σ 프로모터의 primer를 만드는가? 또는 아미노산이 RNA 서열을 지정하는가?", "—"],
        ["한계", "원문 스스로 명시: «짝지음은 중합효소 기능을 세우지 못 한다(anti-sigma-like 단백질 가능성)», «보존은 RNA 합성을 세우지 못 한다», «E. coli 일치는 독립 증거가 아니다», «σ docking은 비특이적이었다».", "원문 한계 절"],
    ]
    st.append(table_block(3, "난제 #269의 핵심 주장(원문 요약)", make_table(t_claims, [26, 300, 177], font_size=6.6, leading=8.9)))

    st.extend(h2("1.2 이 감사의 범위 · 선행 감사 원장 (0팀)"))
    st.append(P(
        "이 패키지는 공개 데이터와 AlphaFold Server로 계산 가능한 좁은 질문만 다룬다: (i) carrier의 짝 σ는 어디에 있는가? (ii) synteny·모티프 특이성·활성부위·fold가 재현되는가? "
        "(iii) AF3는 mini-RNAP과 짝 σ를 어떻게 결합시키며, 그 신뢰도는 얼마인가? 원문의 대규모 통계(241종·2,072 homolog·dN/dS·접촉 순위·IMG/VR)는 재현하지 않으며 <b>[미확인]</b>으로 표시한다. "
        "습식 실험은 없다.", "body"))
    t_prior = [
        ["소스 (2026-12-27)", "검색", "결과", "판정"],
        ["GitHub repo API", "\"miniature RNA polymerase\", \"mini-RNAP\", \"conjecture 269\", \"genome-gazing 269\", \"fused beta\" \"RNA polymerase\" sigma, genome-gazing", "관련 0 (무관 WOWII 그래프 1건; genome-gazing 저장소 8개는 다른 난제)", "<b>0팀</b>"],
        ["Zenodo API", "Claude Conjectures(36건 상위 25), miniature RNA polymerase, ECF sigma RNA polymerase", "#269 전담 0. Hubbs 25456726 = 44 genetic-code + C25·C26. 리더보드 스냅샷에 269 없음", "<b>0팀</b>"],
        ["Europe PMC", "\"Claude Conjecture\"(0), \"miniature RNA polymerase\"(0), ECF sigma factor fused RNA polymerase(426, 무관)", "해당 없음", "<b>0팀</b>"],
        ["일반 웹 검색", "#269 질의", "집계·가이드만: atomgrants(Athropic Exploration Grant 등재), note.com 가이드, bbuchfink wiki, 미러, Anthropic 페이지", "감사 아님"],
        ["EvoMeter 스냅샷", "grep 269", "0건", "0팀"],
        ["스카우팅(11:39 KST)", "허브 14종·Zenodo 36·GitHub 108 repo·Europe PMC·PostPrint·웹", "0팀, Top 2 빈자리", "0팀"],
        ["X(트위터)", "미검색", "—", "<b>[미확인]</b>"],
    ]
    st.append(table_block(4, "선행 감사 원장 — 검색된 공개 인덱스 범위에서 0팀(우선권 주장 아님)",
                          make_table(t_prior, [58, 150, 232, 63], font_size=6.4, leading=8.6)))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 재검증 (scripts/00_verify_phase1_audit.py)"))
    st.append(P(
        "<b>원자료(패키지에 재배포하지 않음; research 폴더에서 읽음):</b> GenBank <code>MFKF01000180.1</code>(11,035 bp), NCBI Datasets 게놈 패키지 4종(GCF_003574315.2 완전게놈, GCA_021371935.1·GCA_039679645.1(PRJNA743546), GCA_057547955.1(Ktedonobacterales Z4_9)), "
        "AlphaFold DB <code>AF-A0A1F6CQV8-F1</code> v6 PDB, UniProt A0A1F6CQV8 비활성 기록, Phase 1 결과 JSON. "
        "<b>재계산:</b> ① GenBank 레코드에서 A3F84_11330·A3F84_11335 CDS 좌표·가닥·번역 추출, 패키지 FASTA와 비교, 간격 계산, σ 시작코돈 상류 250 nt에서 <code>GAAC.{15,17}?GTGTC</code> 탐색; "
        "② 4개 게놈 패키지에서 5-mer containment 상위 hit를 mini-RNAP homolog로 잡고, 전사 방향 직전 유전자(σ)의 가닥·겹침/간격·상류 모티프 기록; "
        "③ sigma 산물 + 길이 140–320 aa으로 주석된 모든 ECF 크기 σ 유전자의 상류 250 nt에서 strict(<code>GAAC.{15,17}?GTGTC</code>) 및 완화(<code>GAAC.{14,19}?GTGTC</code>) 모티프 검사, 짝 σ와 다른 σ로 나눠 집계; "
        "④ RNAP subunit beta(beta′ 제외)·beta′·alpha·omega 주석 검색; ⑤ 쌍 ±20 kb 내 CDS에서 transposase/recombinase/conjug/integrase/phage/mobiliz/relaxase 검색; "
        "⑥ 12개 활성부위와 σ-facing 3잔기를 1,001-aa 서열에서 직접 확인; ⑦ 저장된 자체 multi-start TM(Kabsch+DP, gap −0.05)과 gap −0.5 민감도·AFDB pLDDT 통계; ⑧ 선행 감사 원장.", "body"))

    st.extend(h2("2.2 Phase 2 — AlphaFold Server 복합체 (job miniRNAP269_sigma, seed 269002)"))
    st.append(P(
        "입력 <code>inputs/af3_miniRNAP_269_ECFsigma_complex.json</code>: <code>dialect: alphafoldserver</code>, <code>version: 3</code>, <code>modelSeeds: [\"269002\"]</code>, "
        "사슬 A = mini-RNAP(A0A1F6CQV8 / OGG51546.1, 1,001 aa), 사슬 B = ECF σ(OGG51547.1, 199 aa), 둘 다 <code>useStructureTemplate: true</code>. 제출된 <code>*_job_request.json</code>이 입력 JSON과 seed·이름·두 서열·길이(1,001+199=1,200 aa) 모두 일치함을 스크립트가 확인했다. "
        "AF3 출력은 5모델(<code>model_0</code>…<code>model_4</code>), 모델당 <code>summary_confidences_*.json</code>·<code>full_data_*.json</code>(1,200×1,200 PAE·contact_probability, token pLDDT)·<code>model_*.cif</code>(중원자 9,429: A 7,761, B 1,668)·사슬별 템플릿 hit 4건.", "body"))
    t_metrics = [
        ["지표", "정의"],
        ["ipTM · pTM · ranking_score · has_clash · fraction_disordered · chain_ptm · chain_iptm · chain_pair_iptm · chain_pair_pae_min", "<code>summary_confidences_*.json</code>에서 그대로 읽음"],
        ["교차 PAE 최소", "PAE 행렬의 두 방향(행 A×열 B, 행 B×열 A) 각각의 최솟값과 위치"],
        ["계면 PAE", "그 모델에서 중원자 접촉(≤4.5 Å) 쌍의 PAE 부분행렬 평균·중앙·최소·최대"],
        ["교차 PAE 분포", "199×1,001 A→B token 쌍 중 PAE &lt;5, &lt;10, &lt;20 Å 비율과 중앙값"],
        ["pLDDT (Cα)", "mmCIF <code>B_iso_or_equiv</code>의 Cα 값: 사슬 평균·최소/최대·≥90/≥70 비율·계면 vs 비계면 평균"],
        ["접촉 잔기(주 정의)", "다른 사슬의 어느 중원자와도 ≤4.5 Å인 중원자를 하나라도 가진 잔기(#306 패키지와 동일 관례)"],
        ["잔기 쌍 접촉", "최소 중원자 거리 ≤4.5 Å인 (resA, resB) 쌍"],
        ["측쇄 극성 접촉 · 염교 · 골격 H-bond", "측쇄 N/O 쌍 ≤3.5 Å · 반대 전하 측쇄기(Asp/Glu O vs Arg/Lys/His N) ≤4.0 Å · 골격 N/O 쌍 ≤3.5 Å"],
        ["활성부위 접근성", "Shrake–Rupley SASA(구면점 128; C 1.70, N 1.55, O 1.52, S 1.80 Å)를 710–716 루프와 D712/D714/D716 측쇄(CG/OD1/OD2)에; 비결합 AFDB 모델(A 사슬 단독, 7,761 중원자)에 같은 계산"],
        ["촉매 부위 거리", "D712/D714/D716 카복실기, R677·R936 구아니디늄, R565(R278 등가) 측쇄에서 가장 가까운 σ 중원자 거리"],
        ["모델 간 재현성", "5×5 모델 쌍 Kabsch Cα RMSD: 복합체(1,200), 사슬 A, 사슬 B, 5/5 코어 계면 A(53)·B(38), 촉매 루프(7)"],
        ["AF3 템플릿 hit", "<code>templates/*_query_to_hit.json</code>: 정렬 잔기 수·질의 범위·템플릿 범위; 템플릿 CIF에서 PDB id·설명 파싱"],
    ]
    st.append(table_block(5, "AF3 5모델 전수 재계산 정의", make_table(t_metrics, [142, 361], font_size=6.5, leading=8.7)))
    st.append(P("<b>이 버전에서 실행하지 않은 것:</b> 단독 작업(seed 269001), σ+promoter DNA/RNA 작업(seed 269003, <code>inputs/</code>에 준비만 됨), 음성 대조 σ(비짝 ECF σ·스크램블 σ), Mg²⁺ 포함 모델, 분자동역학, 습식 실험.", "body"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 재검증"))
    st.append(Paragraph("3.1.1 carrier의 짝 σ를 scaffold MFKF01000180.1에서 복구 — OGG51547.1 (199 aa)", S["h3"]))
    st.append(P(
        "모델링된 carrier는 <i>Candidatus</i> Handelsmanbacteria bacterium RIFCSPLOWO2_12_FULL_64_10(MAG, PRJNA288027; scaffold <code>MFKF01000180.1</code>, 11,035 bp)이다. "
        "GenBank 레코드를 다시 파싱하면 CDS 6개(A3F84_11310–A3F84_11335)가 나오며, 핵심 두 개는 다음과 같다.", "body"))
    t_car = [
        ["유전자", "좌표 (1-based, GenBank)", "가닥", "단백질", "길이", "확인"],
        ["A3F84_11330", "complement(7,232..10,237), 3,006 nt", "−", "<b>OGG51546.1</b> = A0A1F6CQV8", "<b>1,001 aa</b>", "번역 == 입력 FASTA (True)"],
        ["A3F84_11335", "complement(10,239..10,838), 600 nt", "−", "<b>OGG51547.1</b>", "<b>199 aa</b>", "번역 == 입력 FASTA (True)"],
    ]
    st.append(table_block(6, "carrier scaffold MFKF01000180.1의 mini-RNAP–σ 쌍", make_table(t_car, [56, 132, 24, 112, 42, 137], font_size=6.5, leading=8.7)))
    st.append(P(
        "• 두 CDS는 같은 (−) 가닥이며 σ가 바로 위다: σ 시작코돈 ATG(10,836–10,838), σ 종료(10,239)와 mini-RNAP 종료(10,237) 사이 간격은 <b>정확히 1 nt</b>(10,238). "
        "• σ 시작코돈 상류 250 nt(자기 가닥)에 <b><code>GAACCTTTGTCTCTCCGCCGGTGTC</code></b>(GAAC + 16 nt + GTGTC)가 <b>−45..−21</b>(게놈 10,859–10,883)에 있다. "
        "• <b>UniProt 상태:</b> A0A1F6CQV8은 <b>Inactive/DELETED</b>(«Not part of a reference proteome»; UniParc <code>UPI0008C55A8F</code>, annotation score 0). 단백질은 GenBank 번역 <b>OGG51546.1</b>로 복구되며 AlphaFold DB <code>AF-A0A1F6CQV8-F1</code> v6 서열과 정확히 같다. "
        "• <b>왜 중요한가:</b> 원문 Data 목록(UniProt 13종)에는 이 carrier의 σ가 없다. 다른 종의 σ(예: <i>Capsulimonas</i> A0A402D305)를 쓰면 키메라 짝이 된다. 유전체상의 진짜 짝은 OGG51547.1이며, AF3 작업(seed 269002)의 B 사슬로 썼다.", "body"))

    st.append(Paragraph("3.1.2 synteny 5/5 — ECF σ 유전자는 mini-RNAP 바로 위, 같은 가닥 (그림 3A)", S["h3"]))
    t_syn = [
        ["Locus", "Homolog (protein_id; aa)", "짝 σ (locus; aa)", "겹침/간격", "모티프 (자기 가닥 5′→3′)", "위치"],
        ["<i>Capsulimonas corticalis</i> GCF_003574315.2 (NZ_AP025739.1 508,327–511,494, −)", "D5261_RS02290 / WP_165864517.1; <b>1,055</b>", "D5261_RS02295; 198", "<b>4 bp 겹침</b>", "<code>GAACCCGCACTCGTCCGCCGGTGTC</code>", "−47"],
        ["bacterium GCA_021371935.1 (JAJFVF010000005.1 37,741–40,764, +)", "LLG46_04150 / MCE5322492.1; <b>1,007</b>", "LLG46_04145; 198", "<b>1 bp 겹침</b>", "<code>GAACCTTTGCCTGGTGTGCGGTGTC</code>", "−47"],
        ["Armatimonadota GCA_039679645.1 (JBDKUO010000001.1 14,380–17,394, −)", "ABFD83_00080 / MEN6355459.1; <b>1,004</b>", "ABFD83_00085; 198", "<b>1 bp 겹침</b>", "<code>GAACCTTTATCAAGTGCGCGGTGTC</code>", "−47"],
        ["Ktedonobacterales Z4_9 GCA_057547955.1 (BAAJPD010000002.1 3,991,749–3,994,817, −)", "Z4ZAO_50890 / GAC1207673.1; <b>1,022</b>", "Z4ZAO_50900; 200", "<b>4 bp 겹침</b>", "<code>GAACTTTCCTTCCATGGTCGGTGTC</code>", "−67"],
        ["Handelsmanbacteria MAG MFKF01000180.1 (7,232–10,237, −)", "A3F84_11330 / <b>OGG51546.1</b>; <b>1,001</b>", "A3F84_11335 / <b>OGG51547.1</b>; 199", "<b>1 nt 간격</b>", "<code>GAACCTTTGTCTCTCCGCCGGTGTC</code>", "−45"],
    ]
    st.append(table_block(7, "5개 locus synteny — σ는 전사 방향 최근접 상류(offset 1), 같은 가닥, 1–4 bp 겹침 또는 1-nt 간격",
                          make_table(t_syn, [118, 84, 62, 42, 104, 27], font_size=5.9, leading=8.0)))

    st.append(Paragraph("3.1.3 프로모터 모티프 특이성: 짝 σ 4/4 vs 다른 σ 0/128 (그림 3B–C)", S["h3"]))
    t_spec = [
        ["게놈", "ECF 크기 σ (140–320 aa)", "strict 모티프", "짝 σ hit", "다른 σ hit", "variant-only"],
        ["<i>Capsulimonas</i> GCF_003574315.2", "41", "1", "1", "0", "0"],
        ["GCA_021371935.1", "25", "1", "1", "0", "0"],
        ["GCA_039679645.1", "26", "1", "1", "0", "0"],
        ["GCA_057547955.1", "40", "1", "1", "0", "0"],
        ["<b>합계</b>", "<b>132</b>", "<b>4</b>", "<b>4</b>", "<b>0 / 128</b>", "<b>0</b>"],
    ]
    st.append(table_block(8, "ECF 크기 σ 132개의 상류 250 nt 모티프 검사", make_table(t_spec, [142, 92, 62, 54, 60, 54], font_size=6.6, leading=8.9)))
    st.append(P(
        "모티프 양성 σ 4개는 정확히 짝 σ 4개이며, 완화 정규식(<code>GAAC.{14,19}?GTGTC</code>)은 추가 hit가 없다. 원문의 0/57보다 큰 음성 세트로 방향을 재현했다. "
        "주석된 σ 유전자와 250-nt 창만 사용했으므로 미주석 σ·sigma 산물명이 없는 σ는 놓칠 수 있다 <b>[미확인]</b>. "
        "<b>맥락:</b> RNAP subunit β·β′·α는 4/4, ω는 3/4 주석(GCA_057547955.1 미주석 — 작은 rpoZ ORF는 자주 미주석); 쌍 ±20 kb 이동성 유전자 0/4(창 내 CDS 29·38·32·34개).", "body"))

    st.append(Paragraph("3.1.4 활성부위 12/12 · DxDxD NADFDGD · σ-facing 패턴", S["h3"]))
    st.append(P(
        "1,001-aa A0A1F6CQV8 / OGG51546.1 서열에서 직접 확인: β′(<i>E. coli</i> β′ R425·N458·D460·D462·D464·R780) 등가 <b>R677 · N710 · D712 · D714 · D716 · R936</b> 6/6 일치; "
        "β(E813·D814·K1065·K1073·R1106·H1237) 등가 <b>E287 · D288 · K309 · K317 · R350 · H425</b> 6/6 일치. DxDxD 루프는 <b>710–716 <code>NADFDGD</code></b>(708–718 <code>QNADFDGDQAA</code>). "
        "σ-facing 패턴: <b>R275→A562</b>(R 부재), <b>R278→R565</b>(R 보존), <b>E295→A582</b>(E 부재). 완전 homolog 7개에서도 R275 등가는 Arg 0/7, E295 등가는 Glu 0(4개 매핑), R278 등가는 Arg 5/7 — 원문(191/191, «usually»)과 방향 일치(원문 전체 카운트는 [미확인]). "
        "D462/D464 등가는 7/7 보존, 세 번째 Asp는 6/7(Ktedonobacterales Z4_9 GAC1207673.1 <code>NFDGD</code>).", "body"))

    st.append(Paragraph("3.1.5 fold: PDB 6ALH 대비 자체 TM 0.929 (근사 · gap 민감)", S["h3"]))
    st.append(P(
        "참조 6ALH(<i>E. coli</i> RNAP elongation complex; β 사슬 I, β′ 사슬 J)[4]. 모델 <code>AF-A0A1F6CQV8-F1</code> v6(1,001 aa; Cα pLDDT 평균 91.5, 중앙 93.75, ≥90 72.0 %, &lt;70 2.7 %, 최소 39.7). "
        "자체 multi-start TM(Kabsch 중첩 + DP, gap −0.05): <b>TM 0.929</b>, 987쌍, Cα 중앙거리 <b>1.70 Å</b>; 모델 2–515 → β, 525–1,001 → β′. "
        "<b>자기반증:</b> 같은 DP를 gap −0.5로 두면 <b>0.600</b>(652쌍)에서 멈춘다 — 0.929는 공식 TM-align이 아닌 근사이고 정렬 파라미터에 민감하다. "
        "모델이 덮지 않은 <i>E. coli</i> 구간은 β flap·β′ trigger loop·lobe 2·βi4에 해당하며 bridge helix(β′ 769–804)와 양 DPBB는 덮는다(원문 방향과 일치).", "body"))

    st.append(Paragraph("3.1.6 재현하지 못한 원문 통계 [미확인]", S["h3"]))
    st.append(P(
        "241종·257 homolog·199,923 GTDB r232 reps; 161/167·207/212 σ 빈도; 2,054/2,072 D462/D464; dN/dS 0.12–0.23; 접촉 순위 백분위; 53/53 단일 contig 통상 subunit; IMG/VR 0/255; synteny 36백분위·P=0.022; 191/191 R275/E295 부재; «two natural sigma–homolog fusions» — "
        "이 수치들은 이 패키지에서 검증하지 않았으므로 이 패키지를 근거로 인용하면 안 된다.", "body"))

    # ---- Phase 2
    st.extend(h2("3.2 Phase 2 — AF3 복합체 (job miniRNAP269_sigma, seed 269002, 5모델)"))
    st.append(Paragraph("3.2.1 전역 신뢰도 (그림 1A–D)", S["h3"]))
    t_af3 = [
        ["모델", "ipTM", "pTM", "ranking", "사슬 pTM A", "사슬 pTM B", "PAE 최소 B→A (Å)", "PAE 최소 A→B (Å)", "pLDDT A", "pLDDT B"],
        ["m0", "0.75", "0.85", "0.78", "0.90", "0.48", "2.3 (B49–A578)", "2.5 (A562–B50)", "91.84", "66.27"],
        ["m1", "0.75", "0.84", "0.78", "0.90", "0.47", "2.3 (B49–A578)", "2.7 (A110–B40)", "91.65", "66.18"],
        ["m2", "0.74", "0.85", "0.78", "0.90", "0.48", "2.3 (B49–A578)", "2.6 (A562–B50)", "91.73", "66.70"],
        ["m3", "0.74", "0.84", "0.78", "0.90", "0.47", "2.2 (B49–A578)", "2.6 (A562–B50)", "91.57", "65.84"],
        ["m4", "0.74", "0.84", "0.77", "0.90", "0.47", "2.3 (B49–A578)", "2.7 (A110–B40)", "91.62", "65.17"],
    ]
    st.append(table_block(9, "AF3 5모델 전역 신뢰도 · 교차 PAE 최소 · 사슬 pLDDT", make_table(t_af3, [24, 28, 28, 34, 38, 38, 66, 66, 36, 36], font_size=6.1, leading=8.3)))
    st.append(P(
        "• <b>5/5 has_clash = 0.0</b>, fraction_disordered 0.02–0.03, chain_iptm 0.74–0.75(양 사슬). ipTM <b>0.74–0.75</b>, pTM 0.84–0.85 — 견고한 mini-RNAP(사슬 A pTM 0.90, pLDDT 91.6–91.8, ≥90 비율 74–75 %)이 주도. "
        "• <b>σ 사슬 자체는 저신뢰:</b> 사슬 pTM <b>0.47–0.48</b>, pLDDT <b>65.17–66.70</b>(≥70 비율 44.7 %), C-말단 절반(잔기 ~95–199)은 pLDDT 30–55(그림 1E). 계면 σ 잔기 평균 pLDDT 60.7–66.5로 비계면과 다르지 않다. "
        "• <b>교차 PAE:</b> 최소값은 B→A 방향 <b>2.20–2.30 Å</b>, <b>σ-B49–A578(5/5)</b>; A→B 최소 2.50–2.70 Å는 A562–B50(3/5) 또는 A110–B40(2/5). 그러나 199×1,001 A→B 전체 쌍 PAE <b>중앙 15.9–17.1 Å</b>, &lt;5 Å 1.35–1.71 %, &lt;10 Å 23.4–25.7 %(그림 1D); <b>접촉 잔기 쌍의 계면 PAE 평균 14.4–16.8 Å</b>(중앙 15.5–17.8, 범위 2.6–29.3). σ 잔기 82–84개(대략 σ 1–94)만 A에 대한 최소 PAE &lt;8 Å이고 σ 95–199는 A에 대해 거의 구속되지 않는다. "
        "• <b>읽는 법:</b> AF3는 한 접촉 패치(B49–A578 / B40–A110)와 mini-RNAP fold에는 확신이 있지만, σ fold와 σ 배향 전체에는 확신이 없다. ipTM 0.74–0.75를 고신뢰 복합체로 읽으면 안 된다.", "body"))

    st.append(Paragraph("3.2.2 계면: 5/5 코어 53(A) + 38(B) 잔기, 80 잔기 쌍 (그림 2A–C)", S["h3"]))
    st.append(P(
        "• 접촉 잔기(≤4.5 Å 중원자): 모델별 <b>A 64–89</b>(평균 74.6), <b>B 49–66</b>(평균 56.6); 잔기 쌍 117–154/모델(≥1 모델 합집합 231). "
        "• <b>5/5 코어(5모델 모두 접촉): A 53개, B 38개; 80 잔기 쌍.</b> 사슬 A 코어는 29; 109–135; 186–238; 349–351; 561–589; 710–750; 893–952 군집(그림 2A). 사슬 B 코어는 15–58, 78–127(그림 2B). "
        "• 최소 중원자 거리 2.00–2.35 Å; <b>최소 골격 거리 2.48–3.12 Å</b>. 계면은 측쇄 위주: 모델별 <b>염교 19–38</b>(≤4.0 Å)·<b>측쇄 극성 접촉 30–38</b>(≤3.5 Å)인데 <b>골격 H-bond는 1–3개</b>(≤3.5 Å). "
        "• 대표 5/5 접촉(m0 거리): A948(E)–B134(R) 2.35 Å; A952(D)–B138(R) 2.46 Å; A561(E)–B91(R) 2.48 Å; A430(K)–B106(E) 2.57 Å; <b>A425(H)–B106(E) 2.58 Å</b>; A568(R)–B51(E) 2.58 Å; A235(R)–B117(D) 2.73 Å; A585(Q)–B47(D) 2.37 Å; A234(N)–B119(S) 2.75 Å. "
        "mini-RNAP의 염기성 잔기(R235·K430·R565·R568·R677·H425…)와 σ의 산성 잔기(D47·E50·E51·E106·D117·D119·D134·D138…) 사이의 강한 정전기 계면이다. "
        "• <b>보존된 R278 등가 R565가 계면에 있다:</b> R565–σ D47 = <b>3.09–3.29 Å</b>(5/5); 부재한 E295 등가 A582는 σ Q50을 향하고(측쇄 3.17–3.39 Å, 전하 없음); 부재한 R275 등가 A562는 σ D47에서 6.3–6.7 Å. "
        "• AF3 contact probability: 최대 0.91; contact probability ≥0.5인 잔기 쌍 50개(모든 모델에서 동일).", "body"))

    st.append(Paragraph("3.2.3 σ는 NADFDGD 촉매 루프 가장자리에 닿는다 (그림 2D–E)", S["h3"]))
    st.append(P(
        "• 5모델 모두 루프 서열 <b>710–716 <code>NADFDGD</code></b>(입력과 동일). "
        "• <b>가장 가까운 σ 거리:</b> D712 카복실기 <b>3.54–4.31 Å</b>(4/5에서 σ A113 CB, m3은 σ F110); D714 <b>3.69–5.07 Å</b>; <b>D716 2.76–5.60 Å</b>(4/5에서 σ F110; m1은 σ G109 O); R677 구아니디늄 <b>2.46–5.61 Å</b>(σ F110); R936은 10.79–11.07 Å로 계면 밖. "
        "루프 4.5 Å 내 σ 중원자 7–14개, 관련 σ 잔기는 <b>110, 112, 113, 114</b>(m2에서 191 추가). "
        "• <b>가까운 방향족–카복실산 접촉:</b> σ <b>F110</b> 고리가 D714/D716 카복실기에 밀착한다(CZ/CE2–OD1 2.76–3.40 Å, 여러 모델). 통상 van der Waals 접촉(O+C ≈ 3.2 Å)보다 가깝고, 모델에 Mg²⁺·기질이 없다. 화학적으로 이례적이므로 <b>검증할 예측</b>으로 다뤄야 하며 확립된 결합 방식으로 읽으면 안 된다. "
        "• <b>접근성:</b> 710–716 SASA는 복합체에서 <b>617.4–631.0 Å²</b>, 비결합 AFDB 모델에서 <b>637.9 Å²</b> — 가림은 최대 <b>3.2 %</b>. D712/D714/D716 측쇄 SASA 38.1–42.1 / 39.0–40.6 / 35.0–40.2 Å²(비결합 43.3 / 38.9 / 42.3). <b>σ는 촉매 Asp를 덮지 않으며 활성 루프는 용매에 노출된 채다.</b>", "body"))

    st.append(Paragraph("3.2.4 모델 간 재현성 (그림 2F)", S["h3"]))
    t_rmsd = [
        ["Cα 집합", "Cα 수", "쌍별 RMSD 최소–최대 (Å)", "평균 (Å)", "최악 쌍"],
        ["복합체", "1,200", "0.90–6.07", "3.32", "m2–m4 (6.07)"],
        ["사슬 A (mini-RNAP)", "1,001", "0.33–0.48", "0.40", "m2–m3 (0.48)"],
        ["사슬 B (σ)", "199", "1.89–14.44", "7.58", "m2–m4 (14.44)"],
        ["코어 계면 A (5/5 코어, 53)", "53", "0.24–0.38", "0.32", "m3–m2 (0.38)"],
        ["코어 계면 B (5/5 코어, 38)", "38", "0.44–2.10", "1.12", "m2–m4 (2.10)"],
        ["촉매 루프 710–716", "7", "0.03–0.08", "0.05", "m4–m0 (0.08)"],
    ]
    st.append(table_block(10, "5모델 쌍(10쌍) Kabsch Cα RMSD", make_table(t_rmsd, [122, 38, 104, 52, 82], font_size=6.6, leading=8.9)))
    st.append(P(
        "mini-RNAP과 <b>코어 계면 패치는 모델 간 견고</b>하고, σ 사슬 전체는 재배향한다(m2가 이상치, 14.4 Å). σ 계면 잔기는 제자리(≤2.10 Å) — σ N-말단 계면 패치는 정해져 있고 σ C-말단 절반이 자유롭다는 해석과 일치한다.", "body"))

    st.append(Paragraph("3.2.5 AF3 템플릿 hit — AF3가 실제로 무엇을 기반으로 접었나", S["h3"]))
    t_tpl = [
        ["사슬", "hit", "템플릿 PDB", "설명", "정렬", "질의 범위", "템플릿 범위"],
        ["A", "0", "6WVJ", "DNA-directed RNA polymerase subunit beta", "147", "86–233", "409–569"],
        ["A", "1", "6WVJ", "DNA-directed RNA polymerase subunit beta", "246", "278–523", "893–1,156"],
        ["A", "2", "7MKN", "DNA-directed RNA polymerase subunit beta", "144", "84–229", "449–605"],
        ["A", "3", "7MKN", "DNA-directed RNA polymerase subunit beta", "111", "282–392", "1,036–1,146"],
        ["B", "0", "6IN7", "RNA polymerase σ-H factor", "189", "2–196", "4–192"],
        ["B", "1", "1OR7", "RNA polymerase σ-E factor", "185", "3–194", "8–192"],
        ["B", "2", "5WUQ", "ECF RNA polymerase σ factor SigW", "178", "9–192", "9–186"],
        ["B", "3", "6JCY", "ECF σ SigH/SigE", "155", "29–196", "40–194"],
    ]
    st.append(table_block(11, "AF3 템플릿 hit (templates/*_query_to_hit.json)", make_table(t_tpl, [24, 22, 46, 190, 32, 50, 52], font_size=6.4, leading=8.6)))
    st.append(P(
        "• <b>σ 사슬은 ECF σ 구조에 거의 전부 템플릿되었다</b>(4개 hit 각각 199잔기 중 155–189 정렬). 원문 스스로 «AlphaFold가 관련 중합효소 subunit을 기반으로 모델을 세웠을 수 있다»고 적은 한계의 구조적 대응물이다. σ fold(계면 나선 포함)는 템플릿 기반이므로 ECF σ fold와의 일치는 복합체의 독립 증거가 <b>아니다</b>. "
        "• 사슬 A는 세균 RNAP β subunit(6WVJ, 7MKN; hit당 11–25 %)에 템플릿되었다. mini-RNAP 쪽에 σ–RNAP 복합체 템플릿은 없다 — 계면 자세는 모델이 만든 것이며, 음성 대조 없이는 특이성도 시험되지 않았다(§Ⅳ).", "body"))

    # ---- figures
    st.append(PageBreak())
    st.append(figure_block(1, "fig1_af3_5model_confidence_and_pae.png",
                           "AF3 5모델 복합체(mini-RNAP A 1,001 aa + ECF σ OGG51547.1 B 199 aa, seed 269002) 신뢰도와 PAE. "
                           "(A) ipTM·pTM·사슬 pTM, (B) 사슬 pLDDT, (C) 교차 PAE 최소, (D) A→B PAE 분포, (E) σ pLDDT 프로파일과 접촉 잔기, (F) 계면 크기와 5/5 코어."))
    st.append(Spacer(1, 4))
    st.append(figure_block(2, "fig2_interface_contacts_and_residue_map.png",
                           "계면 접촉 잔기와 잔기 지도. (A) 사슬 A 접촉 잔기(5모델), (B) 사슬 B 접촉 잔기, (C) 잔기 쌍 접촉 지도, (D) 촉매 부위–σ 거리, "
                           "(E) 710–716 루프 SASA(비결합 AFDB 637.9 Å² 대비), (F) 모델 간 Cα RMSD."))
    st.append(Spacer(1, 4))
    st.append(figure_block(3, "fig3_locus_synteny_and_motif_specificity.png",
                           "5 locus synteny(5/5), 프로모터 모티프 GAAC-N16-GTGTC 5종 정렬, 모티프 특이성(짝 σ 4/4 vs 다른 σ 0/128), carrier scaffold MFKF01000180.1의 σ(OGG51547.1) 복구."))
    st.append(Spacer(1, 2))
    st.append(P("그림은 <code>figures/*.png</code>(300 dpi)와 <code>figures/*.pdf</code>로 제공; 수치는 <code>results/af3_5model_table.csv/.json</code>·<code>phase1_verification.json</code>에서 재현.", "note"))

    # ================= Ⅳ. 한계 =================
    st.extend(h1("Ⅳ", "한계와 자기반증"))
    lim = [
        ["#", "한계 · 자기반증", "내용"],
        ["1", "<b>음성 대조 없음</b>", "원문의 OpenDDE docking도 비특이적(음성 대조 3/9 dock). 이 감사는 비짝 ECF σ·스크램블/전하 역전 σ 대조를 AF3로 돌리지 않았다. 음성 대조 없이는 ipTM 0.74–0.75·염교 19–38개·PAE 최소 2.2 Å가 <b>이 짝에 특이적인지</b>를 가를 수 없다 — «AF3가 그럴듯한 정전기 계면을 만들 수 있다»는 뜻일 뿐."],
        ["2", "<b>프로모터 DNA/RNA 복합체 없음</b>", "준비된 작업 <code>af3_miniRNAP_269_ECFsigma_promoterDNA_RNA.json</code>(seed 269003; σ + 50 bp duplex + 4-nt RNA CAUA)과 단독 작업(seed 269001)은 실행하지 않았다. GAAC-N16-GTGTC 프로모터 결합·전사 개시 위치를 시험한 것이 없다(TSS는 σ70 관례 예측)."],
        ["3", "<b>습식 실험 없음</b>", "in vitro 전사 활성, σ 결합 친화도, 올리고머 상태 미검증. AF3는 구조 적합성 예측이며 결합·촉매 증거가 아니다."],
        ["4", "<b>seed 1개 · 5모델</b>", "단일 seed(269002)의 5모델은 독립 생물학적·통계적 반복이 아니다. 모든 범위는 한 seed의 모델 간 산포다."],
        ["5", "<b>σ 사슬 저신뢰 · 템플릿 기반</b>", "σ 사슬 pTM 0.47–0.48, pLDDT 65.2–66.7; σ의 78–95 %가 ECF σ 템플릿(6IN7·1OR7·5WUQ·6JCY)에 정렬. σ C-말단 절반은 모델 간 재배향(RMSD 최대 14.4 Å), mini-RNAP에 대한 위치는 거의 구속되지 않는다(교차 PAE 중앙 ~16 Å)."],
        ["6", "<b>계면 신뢰도가 국소적</b>", "PAE 최소 2.2–2.3 Å는 σ-B49–A578 한 곳; 접촉 쌍 평균 PAE 14.4–16.8 Å; 최소 PAE &lt;8 Å인 σ 잔기 82–84개(σ 1–94). 코어 패치(53+38 잔기) 밖 계면 자세는 불확실."],
        ["7", "<b>촉매 루프의 이례적 접촉</b>", "σ F110 고리가 D714/D716 카복실기에 2.76–3.40 Å로 밀착(통상 van der Waals보다 가까움). AF3 모델에 Mg²⁺이 없다. 모델링 인공물일 수 있으며, two-metal-ion 활성부위 + 기질 모델 전에는 생물학으로 읽을 수 없다."],
        ["8", "<b>활성부위가 가려지지 않음</b>", "710–716 SASA 변화 ≤3.2 % — 복합체가 촉매 Asp를 묻지 않는다. AF3는 σ가 촉매를 어떻게 조절하는지 구조 기전을 주지 않는다."],
        ["9", "<b>자체 TM 근사</b>", "TM 0.929는 공식 TM-align이 아닌 자체 multi-start(Kabsch+DP)이며 gap −0.5에서 0.600으로 떨어진다. 실험적 mini-RNAP 구조와의 직접 좌표 중첩은 없다(알려진 구조 없음)."],
        ["10", "<b>Phase 1 범위</b>", "모티프 특이성은 4개 게놈의 <i>주석된</i> ECF 크기 σ 132개와 250-nt 창만 사용 — 미주석 σ·비-시그니처 σ 계열은 놓칠 수 있다. carrier σ는 MAG scaffold 하나에서 온 것."],
        ["11", "<b>원문 대규모 통계 [미확인]</b>", "241종·257 homolog·199,923 reps; 161/167·207/212; 2,054/2,072; dN/dS; 접촉 순위; 53/53; IMG/VR 0/255; synteny P=0.022; 191/191; two natural fusions — 이 패키지에서 재현하지 않았다."],
        ["12", "<b>선행 감사 원장 범위</b>", "GitHub API·Zenodo API·Europe PMC·웹 검색·EvoMeter 스냅샷에서 0팀; X 미검색 [미확인]. 우선권 주장 아님."],
    ]
    st.append(table_block(12, "한계 · 자기반증 표", make_table(lim, [18, 92, 393], font_size=6.4, leading=8.7)))

    # ================= Ⅴ. 결론 =================
    st.extend(h1("Ⅴ", "결론과 다음 단계 (v1.1.0 대상)"))
    st.append(P(
        "#269의 독립 검증 가능한 핵심은 살아남는다: 5/5 좌석에서 ECF σ가 β/β′-융합 mini-RNAP 바로 위 같은 가닥(1–4 bp 겹침 또는 1-nt 간격)에 있고, GAAC-N16-GTGTC 모티프는 짝 σ 5/5에 있으며 다른 ECF 크기 σ <b>128개 중 0개</b>, 12개 촉매 잔기와 <code>NADFDGD</code> 루프가 온전하고, AlphaFold DB fold는 <i>E. coli</i> RNAP와 자체 TM 0.929(gap 민감)다. "
        "원문 Data 목록에서 빠진 carrier의 짝 σ는 이 감사에서 GenBank <code>MFKF01000180.1</code>을 통해 <b>OGG51547.1</b>(199 aa)로 복구했다.", "body"))
    st.append(P(
        "새 AF3 복합체(seed 269002, 5모델)는 <b>중간 신뢰도·국소적</b> 계면이다: ipTM 0.74–0.75와 σ-B49–A578의 PAE 최소 2.2–2.3 Å, 염교가 주도하는 5/5 코어 53+38 잔기(80 잔기 쌍), 보존된 R278 등가 R565–σ D47 염교, 그리고 <code>NADFDGD</code> 루프 가장자리에 닿는 σ 표면(D716 2.76–5.60 Å; 루프 SASA 가림 ≤3.2 %) — "
        "그러나 σ 사슬 pTM 0.47–0.48, pLDDT 65–67, 템플릿 기반 σ folding, 교차 PAE 중앙 ~16 Å, 이례적 F110–카복실산 접촉, 그리고 <b>음성 대조·DNA/RNA 복합체·습식 실험이 없다</b>. "
        "이것은 검증할 가설이지, mini-RNAP이 이 σ를 인식하거나 RNA를 합성한다는 증명이 아니다.", "body"))
    t_next = [
        ["우선순위", "v1.1.0 보강 항목", "왜"],
        ["1", "음성 대조 σ: 같은 게놈의 비짝 ECF σ, 전하 역전/스크램블 σ, 사슬 순서 반전 — 계면(ipTM·염교 수·R565–D47 패치)이 살아남는가?", "음성 대조 없이는 결합 특이성 주장 불가"],
        ["2", "단독 작업(seed 269001) — σ 유무에 따른 fold 비교", "σ가 mini-RNAP fold를 바꾸는지"],
        ["3", "프로모터 DNA/RNA 복합체(seed 269003) — σ가 GAAC-N16-GTGTC 모티프를 인식하는가? RNA 3′ 끝 위치는?", "원문 후속 F1/F2; 전사 기능 가설"],
        ["4", "Mg²⁺ + 기질/유사체로 NADFDGD 자리 재모델링; F110–D716 접촉이 풀리는지", "촉매 부위 기하의 물리적 타당성"],
        ["5", "검증된 계면 예측기(ipSAE 등)·contact probability 보정", "계면 신뢰도의 독립 척도"],
        ["6", "습식: co-expression/pull-down, 프로모터 duplex in vitro 전사, primer extension/MS", "기능의 유일한 직접 시험"],
    ]
    st.append(table_block(13, "v1.1.0 보강 우선순위", make_table(t_next, [40, 280, 183], font_size=6.5, leading=8.8)))

    # ================= Ⅵ. 재현 =================
    st.extend(h1("Ⅵ", "재현 · 파일"))
    st.append(P(
        "<b>재현 명령</b> (cwd = <code>publish/minirnap269-sigma-audit</code>):<br/>"
        "<font name='NotoSansKR' size='7.2'>python3 scripts/00_verify_phase1_audit.py → scripts/01_analyze_af3_5models.py → scripts/02_make_fig1_af3_confidence_pae.py → "
        "scripts/03_make_fig2_interface_contacts.py → scripts/04_make_fig3_locus_motif.py → scripts/05_build_ko_pdf.py</font><br/>"
        "요구: Python 3.12, numpy, pandas, matplotlib, biopython, reportlab, pymupdf(선택). AF3 원시 출력은 Output Terms에 따라 재배포하지 않으며, 스크립트는 "
        "<code>--af3-root ../../../research/minirnap-269/af3_miniRNAP_sigma</code>를 기본값으로 읽는다.", "body"))
    t_files = [
        ["경로", "내용"],
        ["<code>MANUSCRIPT.md</code> · <code>MANUSCRIPT_KO.pdf</code>", "영문 원고 · 국문 PDF(ReportLab; 표지·문서정보표·버전이력·머리글/꼬리글에 업데이트 표기, 그림 1–3)"],
        ["<code>README.md</code> · <code>CITATION.cff</code> · <code>NOTICE.md</code>", "패키지 개요·재현 · 인용 메타데이터 · 출처·AI 협업·AF3 약관·주장하지 않는 것"],
        ["<code>LICENSE</code> · <code>LICENSE-DATA</code> · <code>terms_of_use.md</code>", "MIT(코드) · CC BY 4.0(문서·표·그림) · AlphaFold Server Output Terms of Use 원문 사본"],
        ["<code>inputs/</code>", "AF3 작업 JSON 3종(monomer 269001 · complex 269002[실행] · promoterDNA_RNA 269003), 검증 FASTA, 서열 메타데이터, README"],
        ["<code>scripts/00–05</code>", "Phase 1 재검증 · AF3 5모델 분석 · 그림 1–3 · 국문 PDF 빌더"],
        ["<code>results/af3_5model_table.csv/.json</code>", "모델별 69열 지표 + 접촉 잔기·잔기 쌍 행렬·촉매 기하·RMSD·템플릿"],
        ["<code>results/af3_summary.json</code> · <code>template_hits.json</code> · <code>verified_numbers.json</code>", "범위·코어·RMSD 요약 · 템플릿 hit 목록 · 헤드라인 수치와 표 SHA-256"],
        ["<code>results/phase1_verification.json</code>", "Phase 1 재계산 결과(carrier·synteny·특이성·활성부위·TM·이동성·원장·체크 요약)"],
        ["<code>figures/</code>", "fig1·fig2·fig3 (300 dpi PNG + PDF)"],
    ]
    st.append(table_block(14, "패키지 파일", make_table(t_files, [150, 353], font_size=6.5, leading=8.7)))

    st.extend(h2("참고문헌"))
    refs = [
        "[1] Claude Conjecture #269, «A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase», Version 3, 2026-12-17. https://conjectures.claude.com/genome-gazing/269 (page content_sha256 1018a30d…9400e00).",
        "[2] GenBank MFKF01000180.1 — Candidatus Handelsmanbacteria bacterium RIFCSPLOWO2_12_FULL_64_10 scaffold MFKF01000180, 11,035 bp (BioProject PRJNA288027). https://www.ncbi.nlm.nih.gov/nuccore/MFKF01000180.1",
        "[3] AlphaFold DB AF-A0A1F6CQV8-F1 v6 (A0A1F6CQV8 = OGG51546.1). https://alphafold.ebi.ac.uk/entry/A0A1F6CQV8",
        "[4] RCSB PDB 6ALH — CryoEM structure of E. coli RNA polymerase elongation complex; Kang JY et al., eLife 2017. https://www.rcsb.org/structure/6ALH",
        "[5] UniProt P0A8V2 (rpoB, β) · P0A8T7 (rpoC, β′), E. coli K-12. https://www.uniprot.org/uniprotkb/P0A8V2 · https://www.uniprot.org/uniprotkb/P0A8T7",
        "[6] UniProt A0A1F6CQV8 (Inactive/DELETED; UniParc UPI0008C55A8F). https://www.uniprot.org/uniparc/UPI0008C55A8F",
        "[7] NCBI Datasets genomes: GCF_003574315.2 (Capsulimonas corticalis), GCA_021371935.1, GCA_039679645.1 (PRJNA743546), GCA_057547955.1 (Ktedonobacterales Z4_9).",
        "[8] AlphaFold Server output terms of use. https://alphafoldserver.com/output-terms",
        "[9] Abramson J et al., Accurate structure prediction of biomolecular interactions with AlphaFold 3, Nature 2024. doi:10.1038/s41586-024-07487-w",
        "[10] Iyer LM, Aravind L., Insights from the architecture of the RNA polymerase β′ subunit, J Struct Biol 2012. doi:10.1016/j.jsb.2011.12.013",
        "[11] Forrest D et al., Structural and functional analysis of YonO, Nat Commun 2017. doi:10.1038/ncomms15774",
    ]
    for r in refs:
        st.append(Paragraph(esc(r).replace("&lt;", "<"), S["ref"]))

    # ================= 부록 A =================
    st.extend(h1("부록 A", "AF3 5모델 전체 표 (선택 열)"))
    t_app = [
        ["m", "ipTM", "pTM", "사슬 pTM A", "사슬 pTM B", "PAE min B→A", "PAE min A→B", "계면 PAE 평균", "pLDDT A", "pLDDT B", "접촉 A/B", "쌍", "염교", "극성", "bb H", "최소 중원", "최소 골격", "루프 SASA"],
        ["0", "0.75", "0.85", "0.90", "0.48", "2.3", "2.5", "14.90", "91.84", "66.27", "78/57", "132", "35", "36", "1", "2.35", "3.12", "631.0"],
        ["1", "0.75", "0.84", "0.90", "0.47", "2.3", "2.7", "14.35", "91.65", "66.18", "64/49", "117", "27", "30", "1", "2.28", "3.12", "626.8"],
        ["2", "0.74", "0.85", "0.90", "0.48", "2.3", "2.6", "16.78", "91.73", "66.70", "89/66", "154", "38", "38", "3", "2.20", "2.48", "626.4"],
        ["3", "0.74", "0.84", "0.90", "0.47", "2.2", "2.6", "15.66", "91.57", "65.84", "73/56", "124", "19", "31", "1", "2.20", "2.94", "628.0"],
        ["4", "0.74", "0.84", "0.90", "0.47", "2.3", "2.7", "15.49", "91.62", "65.17", "69/55", "126", "34", "30", "1", "2.00", "3.10", "617.4"],
    ]
    st.append(table_block("A1", "5모델 지표 (전체 69열은 results/af3_5model_table.csv)",
                          make_table(t_app, [14, 24, 24, 28, 28, 32, 32, 32, 30, 30, 32, 22, 22, 22, 22, 26, 26, 34], font_size=5.8, leading=7.8)))
    st.append(P(
        "참고: 촉매 거리(m): D712 4.31/3.73/3.58/4.24/3.54; D714 3.86/4.61/5.07/4.90/3.69; D716 3.40/5.60/3.25/2.76/2.88; R677 3.98/5.61/2.46/2.52/2.99; R565 3.25/3.09/3.29/3.22/3.20 Å. "
        "교차 PAE 분포(A→B) &lt;5 Å 1.71/1.62/1.57/1.61/1.35 %, &lt;10 Å 25.7/24.9/24.0/24.0/23.4 %, 중앙값 15.9/16.7/16.7/17.1/17.0 Å. "
        "비결합 AFDB 710–716 SASA 637.9 Å² (D712 43.3, D714 38.9, D716 42.3 측쇄).", "note"))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정"))
    t_verdict = [
        ["주장 [1]", "이 패키지가 시험한 것", "결과", "판정"],
        ["C1: 241종·257 homolog·199,923 reps", "재계산 안 함(GTDB r232 미다운로드)", "—", "<b>[미확인]</b>"],
        ["C2: σ 상류 3유전자(161/167; 207/212)", "게놈 4종 + carrier = 5 locus", "σ가 mini-RNAP 바로 위(offset 1), 같은 가닥, 1–4 bp 겹침 / 1-nt 간격 — 5/5", "<b>지지 (n=5)</b>"],
        ["C2: 모티프 GAAC-N15–17-GTGTC, paired 21/22 · unpaired 0/57", "5/5 짝 σ 모티프; 4개 게놈 ECF σ 132개 검사", "5/5 GAAC-N16-GTGTC; 4/132 = 짝 σ 4개, 다른 σ <b>0/128</b>", "<b>지지 (더 큰 음성 세트)</b>"],
        ["C3: D462·D464 2,054/2,072", "완전 homolog 7개", "D462/D464 등가 7/7 보존; 셋째 Asp 6/7", "<b>부분 지지 (n=7)</b>"],
        ["C3: 활성부위 12잔기 보존", "1,001-aa 서열 직접 확인", "12/12 동일; NADFDGD 710–716", "<b>지지</b>"],
        ["C3: dN/dS 0.12–0.23", "재계산 안 함", "—", "<b>[미확인]</b>"],
        ["C3: 접촉 순위 백분위·YonO 99.8 %", "재계산 안 함", "—", "<b>[미확인]</b>"],
        ["C3: flap·lobe 2·trigger loop 결손, bridge helix·DPBB 보존", "저장된 구조정렬 피복", "미피복 β 830–1057·β′ 807–1316; bridge helix·DPBB 피복", "<b>지지(방향)</b>"],
        ["C4: AFDB 모델 TM 0.94", "자체 multi-start TM vs 6ALH", "<b>0.929</b>(987쌍, 중앙 1.70 Å); gap −0.5 → 0.600", "<b>지지(근사·gap 민감)</b>"],
        ["C4: R275·E295 191/191 부재, R278 보통 보존", "서열 직접 확인 + homolog 7개", "R275→A562, E295→A582, R278→R565; 7개 스캔 방향 일치", "<b>지지 (n=7)</b>"],
        ["C4: OpenDDE docking 비특이적", "재실행 안 함; AF3 음성 대조 없음", "—", "<b>[미확인]</b> / 열림"],
        ["C5: 53/53 통상 subunit 공존", "게놈 4종 주석", "β·β′·α 4/4, ω 3/4", "<b>부분 지지 (n=4)</b>"],
        ["C5: 20 kb 내 mobility 없음", "게놈 4종 ±20 kb", "0/4", "<b>지지 (n=4)</b>"],
        ["C5: IMG/VR 0/255·synteny P=0.022", "재계산 안 함", "—", "<b>[미확인]</b>"],
        ["원문 한계: pairing은 anti-sigma-like일 수도", "fold·계면·음성 대조", "mini-RNAP은 1,000-aa RNAP fold; AF3 계면은 중간·국소적이고 음성 대조 없음", "<b>열림</b>"],
        ["N1: Data 목록에 carrier σ 없음", "MFKF01000180.1 재파싱", "<b>OGG51547.1</b>(A3F84_11335, 199 aa) 복구", "<b>이 감사</b>"],
        ["N2: AF3 복합체 모델", "1잡·5모델, seed 269002", "ipTM 0.74–0.75, PAE min 2.2–2.3 Å, 코어 53+38·80쌍, 루프 가장자리, SASA 가림 ≤3.2 %", "<b>이 감사</b>"],
    ]
    st.append(table_block("B1", "주장별 판정 요약", make_table(t_verdict, [112, 100, 212, 79], font_size=6.5, leading=8.8)))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어"))
    gloss = [
        ["용어", "정의"],
        ["mini-RNAP", "β/β′ 융합 소형 RNA 중합효소 homolog(~1,001–1,055 aa). 모델 서열 A0A1F6CQV8 / OGG51546.1 / A3F84_11330 (1,001 aa)."],
        ["OGG51547.1", "carrier scaffold MFKF01000180.1의 paired ECF σ(A3F84_11335, 199 aa). 원문 Data 목록에 없던 것을 이 감사에서 복구."],
        ["ECF σ", "ExtraCytoplasmic function σ 인자(σ70 계열, 보통 140–320 aa). 4개 게놈에 132개 주석."],
        ["GAAC-N16-GTGTC", "모티프: GAAC + 16 nt + GTGTC(25 nt). 5개 짝 σ 상류(−47/−47/−47/−67/−45)에서 발견; 다른 ECF σ 0/128."],
        ["synteny", "유전자 순서 보존. 5/5에서 σ가 mini-RNAP 바로 위(전사 방향 offset 1), 같은 가닥, 1–4 bp 겹침 또는 1-nt 간격."],
        ["NADFDGD", "β′ 촉매 루프 710–716(모델 번호). D712·D714·D716이 Mg²⁺ 결합 촉매 Asp. *E. coli* β′ 460–466."],
        ["활성부위 12잔기", "β′ R677·N710·D712·D714·D716·R936 + β E287·D288·K309·K317·R350·H425. 모델 서열에서 12/12 동일."],
        ["R278 등가 R565", "σ-facing coiled-coil 잔기. R275→A562(부재), R278→R565(보존), E295→A582(부재). AF3에서 R565–σ D47 염교 3.09–3.29 Å."],
        ["AF3 / ipTM / pTM / PAE / pLDDT", "AlphaFold Server(AlphaFold 3); 계면 신뢰도 / 전체 신뢰도 / 예측 정렬 오차(Å) / 잔기 신뢰도(Cα). 고신뢰 ipTM>0.8, pLDDT>70."],
        ["교차 PAE 최소", "PAE 행렬의 두 방향(A→B, B→A) 최솟값. 이 작업: B→A 2.20–2.30 Å(σ-B49–A578, 5/5), A→B 2.50–2.70 Å."],
        ["접촉 잔기", "다른 사슬의 어느 중원자와도 ≤4.5 Å인 잔기. 5/5 코어 A 53 · B 38, 잔기 쌍 80."],
        ["염교 · 극성 접촉 · 골격 H-bond", "반대 전하 측쇄기 ≤4.0 Å · 측쇄 N/O ≤3.5 Å · 골격 N/O ≤3.5 Å. 모델별 19–38 · 30–38 · 1–3."],
        ["SASA (Shrake–Rupley)", "용매 접근 표면적. 710–716 루프 617.4–631.0 Å² vs 비결합 AFDB 637.9 Å² → 가림 ≤3.2 %."],
        ["Kabsch RMSD", "SVD 최적 강체 중첩(반사 제외) 후 Cα RMSD. 사슬 A 0.33–0.48 Å, 사슬 B 1.89–14.44 Å, 코어 계면 A 0.24–0.38 Å."],
        ["[미확인] 표기", "원문의 대규모 통계처럼 이 패키지에서 재계산·확인하지 못한 것. [지지]·[확인]은 직접 재계산한 것."],
    ]
    st.append(make_table(gloss, [90, 413], font_size=6.5, leading=8.8))

    st.append(Spacer(1, 6))
    st.append(P(
        f"<b>문서 최종 업데이트: {UPDATE_TS}.</b> 본 보고서의 모든 수치는 2026-12-27(KST) 공개 데이터(GenBank MFKF01000180.1, NCBI Datasets 게놈 4종, AlphaFold DB AF-A0A1F6CQV8-F1 v6, PDB 6ALH, UniProt/UniParc)와 "
        "AlphaFold Server 실측 1건(작업 miniRNAP269_sigma, seed 269002, 5모델)에 한정된다. 습식 실험 검증 전 단계의 계산 프리프린트(로컬 패키지, 미투고 · DOI 미할당)이며, "
        "모든 수치는 <code>scripts/00_verify_phase1_audit.py</code>·<code>scripts/01_analyze_af3_5models.py</code>로 재계산 가능하다. AF3 Server 출력은 AlphaFold Server Output Terms of Use 적용을 받는다. 의료·임상 조언이 아니다.", "note"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(PKG_PDF)
    doc.multiBuild(story)
    try:
        import fitz
        d = fitz.open(PKG_PDF)
        n = d.page_count
        d.close()
    except Exception:
        n = -1
    print("built", PKG_PDF, os.path.getsize(PKG_PDF), "pages", n, "updated", UPDATE_TS)


if __name__ == "__main__":
    main()
