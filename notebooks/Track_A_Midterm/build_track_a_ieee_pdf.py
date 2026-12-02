"""Build Track_A_IEEE.pdf (4-page IEEE two-column report) from results/.

Usage (from notebooks/Track_A_Midterm):
    uv run --with reportlab python build_track_a_ieee_pdf.py

To add author information before final submission, fill in AUTHOR_NAME,
STUDENT_ID, and TEAM_NAME below and re-run the command above.
"""

from pathlib import Path
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    FrameBreak,
    Image,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

# =====================================================================
# Author block (fill in before final submission and re-run this script)
# =====================================================================
AUTHOR_NAME = ""   # e.g., "Liang-You Chen"
STUDENT_ID = ""    # e.g., "M11517068"
TEAM_NAME = ""     # e.g., "Team XX"
COURSE_LINE = "CISE2181 Machine Learning, Track A"
AFFILIATION = "National Yunlin University of Science and Technology"

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
OUTPUT_PDF = BASE_DIR / "Track_A_IEEE.pdf"

PAGE_W, PAGE_H = letter
MARGIN_L = 0.65 * inch
MARGIN_R = 0.65 * inch
MARGIN_T = 0.62 * inch
MARGIN_B = 0.60 * inch
COL_GAP = 0.24 * inch
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R
COL_W = (CONTENT_W - COL_GAP) / 2.0


def draw_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9)
    canvas.drawCentredString(PAGE_W / 2.0, 0.36 * inch, str(doc.page))
    canvas.restoreState()


def make_styles():
    return {
        "title": ParagraphStyle(
            "Title",
            fontName="Times-Roman",
            fontSize=21,
            leading=25,
            alignment=TA_CENTER,
            spaceAfter=6,
        ),
        "author": ParagraphStyle(
            "Author",
            fontName="Times-Roman",
            fontSize=10.5,
            leading=13.5,
            alignment=TA_CENTER,
            spaceAfter=1,
        ),
        "abstract": ParagraphStyle(
            "Abstract",
            fontName="Times-Roman",
            fontSize=9,
            leading=11.5,
            alignment=TA_JUSTIFY,
            spaceAfter=5,
        ),
        "section": ParagraphStyle(
            "Section",
            fontName="Times-Roman",
            fontSize=10,
            leading=12.5,
            alignment=TA_CENTER,
            spaceBefore=8,
            spaceAfter=5,
        ),
        "subsection": ParagraphStyle(
            "Subsection",
            fontName="Times-Italic",
            fontSize=9.5,
            leading=12,
            alignment=TA_LEFT,
            spaceBefore=6,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "Body",
            fontName="Times-Roman",
            fontSize=9.5,
            leading=12,
            alignment=TA_JUSTIFY,
            spaceAfter=5.5,
        ),
        "table_title": ParagraphStyle(
            "TableTitle",
            fontName="Times-Roman",
            fontSize=8.5,
            leading=10.5,
            alignment=TA_CENTER,
            spaceBefore=4,
            spaceAfter=3,
        ),
        "caption": ParagraphStyle(
            "Caption",
            fontName="Times-Roman",
            fontSize=8.3,
            leading=10.2,
            alignment=TA_JUSTIFY,
            spaceBefore=4,
            spaceAfter=6,
        ),
        "ref": ParagraphStyle(
            "Ref",
            fontName="Times-Roman",
            fontSize=8.3,
            leading=10.2,
            alignment=TA_JUSTIFY,
            leftIndent=14,
            firstLineIndent=-14,
            spaceAfter=3.2,
        ),
    }


def make_ieee_table(headers, rows, col_widths):
    data = [headers] + rows
    tbl = Table(data, colWidths=col_widths)
    tbl.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Times-Roman"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.2),
                ("LEADING", (0, 0), (-1, -1), 10.0),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LINEABOVE", (0, 0), (-1, 0), 0.9, colors.black),
                ("LINEBELOW", (0, 0), (-1, 0), 0.5, colors.black),
                ("LINEBELOW", (0, -1), (-1, -1), 0.9, colors.black),
                ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    return tbl


def scaled_image(path: Path, max_w: float, max_h: float) -> Image:
    with PILImage.open(path) as im:
        w, h = im.size
    scale = min(max_w / w, max_h / h)
    return Image(str(path), width=w * scale, height=h * scale)


def build_pdf():
    st = make_styles()

    # Compute header height dynamically so optional author lines never collide
    extra_author_lines = []
    id_parts = [p for p in [AUTHOR_NAME.strip(), STUDENT_ID.strip(), TEAM_NAME.strip()] if p]
    if id_parts:
        extra_author_lines.append(" · ".join(id_parts))
    header_h = 1.48 * inch + (0.20 * inch if extra_author_lines else 0.0)

    p1_col_h = PAGE_H - MARGIN_T - MARGIN_B - header_h - 0.08 * inch
    p2_col_h = PAGE_H - MARGIN_T - MARGIN_B

    # Page 3: top 2 columns + bottom full-width Fig. 1
    p3_bot_h = 3.10 * inch
    p3_top_h = PAGE_H - MARGIN_T - MARGIN_B - p3_bot_h - 0.14 * inch

    # Page 4: top full-width Section VI + Fig. 2 + bottom 2 columns
    p4_top_h = 4.55 * inch
    p4_bot_h = PAGE_H - MARGIN_T - MARGIN_B - p4_top_h - 0.10 * inch

    frame_kwargs = dict(leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    tpl_p1 = PageTemplate(
        id="Page1",
        frames=[
            Frame(MARGIN_L, PAGE_H - MARGIN_T - header_h, CONTENT_W, header_h, id="p1_hdr", **frame_kwargs),
            Frame(MARGIN_L, MARGIN_B, COL_W, p1_col_h, id="p1_left", **frame_kwargs),
            Frame(MARGIN_L + COL_W + COL_GAP, MARGIN_B, COL_W, p1_col_h, id="p1_right", **frame_kwargs),
        ],
        onPage=draw_page_number,
    )
    tpl_p2 = PageTemplate(
        id="Page2",
        frames=[
            Frame(MARGIN_L, MARGIN_B, COL_W, p2_col_h, id="p2_left", **frame_kwargs),
            Frame(MARGIN_L + COL_W + COL_GAP, MARGIN_B, COL_W, p2_col_h, id="p2_right", **frame_kwargs),
        ],
        onPage=draw_page_number,
    )
    tpl_p3 = PageTemplate(
        id="Page3",
        frames=[
            Frame(MARGIN_L, MARGIN_B + p3_bot_h + 0.14 * inch, COL_W, p3_top_h, id="p3_left", **frame_kwargs),
            Frame(MARGIN_L + COL_W + COL_GAP, MARGIN_B + p3_bot_h + 0.14 * inch, COL_W, p3_top_h, id="p3_right", **frame_kwargs),
            Frame(MARGIN_L, MARGIN_B, CONTENT_W, p3_bot_h, id="p3_fig", **frame_kwargs),
        ],
        onPage=draw_page_number,
    )
    tpl_p4 = PageTemplate(
        id="Page4",
        frames=[
            Frame(MARGIN_L, PAGE_H - MARGIN_T - p4_top_h, CONTENT_W, p4_top_h, id="p4_top", **frame_kwargs),
            Frame(MARGIN_L, MARGIN_B, COL_W, p4_bot_h, id="p4_left", **frame_kwargs),
            Frame(MARGIN_L + COL_W + COL_GAP, MARGIN_B, COL_W, p4_bot_h, id="p4_right", **frame_kwargs),
        ],
        onPage=draw_page_number,
    )

    doc = BaseDocTemplate(
        str(OUTPUT_PDF),
        pagesize=letter,
        title="Supervised Defect Inspection on MVTec AD: Transfer Learning and Label Preservation",
        author=" ".join(id_parts) if id_parts else "CISE2181 Track A",
    )
    doc.addPageTemplates([tpl_p1, tpl_p2, tpl_p3, tpl_p4])

    story = []

    # ---------------- PAGE 1: Header ----------------
    story.append(
        Paragraph(
            "Supervised Defect Inspection on MVTec AD:<br/>Transfer Learning and Label Preservation",
            st["title"],
        )
    )
    for line in extra_author_lines:
        story.append(Paragraph(line, st["author"]))
    story.append(Paragraph(COURSE_LINE, st["author"]))
    story.append(Paragraph(AFFILIATION, st["author"]))
    story.append(FrameBreak())

    # ---------------- PAGE 1: Left Column ----------------
    story.append(
        Paragraph(
            "<i>Abstract</i>—<b>We evaluate supervised defect classification on tile, transistor, and toothbrush images "
            "using a stratified half of each product’s labeled inspection set for development. Ninety ResNet-18 runs "
            "compare four training strategies and six individual augmentations across three seeds. Unaugmented "
            "fine-tuning achieves mean image AUROCs of 0.687, 0.872, and 0.489, respectively. Cropping improves "
            "average tile AUROC but can remove every annotated defect pixel. Transistor error maps further show "
            "strong responses to fixture features. Together, these observations distinguish improved test ranking "
            "from preservation of the visual evidence for a defect.</b>",
            st["abstract"],
        )
    )
    story.append(
        Paragraph(
            "<i>Index Terms</i>—<b>Industrial inspection, transfer learning, data augmentation, defect classification.</b>",
            st["abstract"],
        )
    )
    story.append(Paragraph("I. INTRODUCTION", st["section"]))
    story.append(
        Paragraph(
            "A crop of a defective part can look entirely good when the damaged region lies outside the crop. "
            "A supervised classifier nevertheless receives the original defect label. In small inspection datasets, "
            "this creates a practical tension: a transform can regularize a model while making some individual labels unreliable.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "We ask how the choice of trainable layers and training-image transformations affects image-level discrimination. "
            "The three products test different visual cues: tile contains surface textures, transistor inspection depends partly "
            "on lead and case geometry, and toothbrush defects occupy a small object sample.",
            st["body"],
        )
    )
    story.append(FrameBreak())

    # ---------------- PAGE 1: Right Column ----------------
    story.append(Paragraph("II. DATA AND EXPERIMENTAL DESIGN", st["section"]))
    story.append(
        Paragraph(
            "We use MVTec AD [1], [2]. For each product, only the official test directory supplies labeled good and defective "
            "images for this supervised Track A experiment. We divide it approximately 50/50 by defect type using split seed 42. "
            "We reserve 20% of the development half for validation, stratified by binary label.",
            st["body"],
        )
    )
    story.append(Paragraph("TABLE I<br/>FIXED IMAGE COUNTS", st["table_title"]))
    story.append(
        make_ieee_table(
            ["Product", "Train", "Val.", "Held-out good", "Held-out defect"],
            [
                ["Tile", "46", "12", "17", "42"],
                ["Transistor", "40", "10", "30", "20"],
                ["Toothbrush", "16", "5", "6", "15"],
            ],
            [0.82 * inch, 0.48 * inch, 0.42 * inch, 0.85 * inch, 0.90 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "The same split is used for every comparison. We train four strategies without augmentation. We then hold the "
            "fine-tuning strategy fixed and apply each of six transforms separately. Sharing the unaugmented control gives "
            "ten unique conditions per product. Training seeds 0, 1, and 2 yield 90 runs.",
            st["body"],
        )
    )
    story.append(Paragraph("A. Backbone and optimization", st["subsection"]))
    story.append(
        Paragraph(
            "ResNet-18 [3] receives 224 × 224 RGB inputs, normalized with ImageNet statistics. We replace its output layer "
            "with a two-class head. AdamW uses weight decay 0.05 and cosine learning-rate decay. Training uses class-weighted "
            "cross-entropy, batch size 16, and a maximum of 30 epochs. We restore the lowest validation-loss checkpoint, with "
            "patience six epochs.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "Prior classroom work had already used these held-out images. The present comparisons were fixed for the rerun, "
            "but the results do not constitute a new external test.",
            st["body"],
        )
    )

    # ---------------- PAGE 2: Left Column ----------------
    story.append(NextPageTemplate("Page2"))
    story.append(PageBreak())
    story.append(Paragraph("III. TRANSFER LEARNING", st["section"]))
    story.append(
        Paragraph(
            "We compare feature reuse at four levels of adaptation. The scratch model initializes randomly and trains at 0.001. "
            "Frozen keeps ImageNet features fixed and trains its new head at 0.001. Fine-tuning updates the full pretrained "
            "network at 0.0001. Discriminative fine-tuning updates the backbone at 0.0001 and the head at 0.001. This design "
            "examines the task dependence of feature transfer discussed in [4].",
            st["body"],
        )
    )
    story.append(Paragraph("TABLE II<br/>UNAUGMENTED IMAGE AUROC", st["table_title"]))
    story.append(
        make_ieee_table(
            ["Strategy", "Tile", "Transistor", "Toothbrush"],
            [
                ["scratch", "0.586 ± 0.040", "0.586 ± 0.246", "0.485 ± 0.028"],
                ["frozen", "0.960 ± 0.027", "0.693 ± 0.087", "0.563 ± 0.223"],
                ["finetune", "0.687 ± 0.113", "0.872 ± 0.038", "0.489 ± 0.154"],
                ["discriminative", "0.877 ± 0.181", "0.813 ± 0.086", "0.489 ± 0.156"],
            ],
            [0.86 * inch, 0.87 * inch, 0.87 * inch, 0.87 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "For tile, full fine-tuning changes mean AUROC by -0.273 relative to frozen features. The paired differences over "
            "the three runs are -0.349, -0.174, -0.297.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "For transistor, full fine-tuning changes mean AUROC by +0.179 relative to frozen features. The paired differences "
            "over the three runs are +0.170, +0.090, +0.277.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "For toothbrush, full fine-tuning changes mean AUROC by -0.074 relative to frozen features. The paired differences "
            "over the three runs are -0.022, -0.011, -0.189.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "Tables report mean ± sample standard deviation across training seeds within a product. This measures training "
            "variability conditional on the split. It does not measure sampling uncertainty across production lines.",
            st["body"],
        )
    )
    story.append(FrameBreak())

    # ---------------- PAGE 2: Right Column ----------------
    story.append(Paragraph("IV. EVALUATION AND CALIBRATION", st["section"]))
    story.append(
        Paragraph(
            "AUROC assesses ranking over the entire held-out score range. Recall@5%FPR is the largest empirical recall at a "
            "held-out false-positive rate no greater than 5%. A separate operating threshold is chosen from validation good "
            "scores to limit validation false alarms. We apply that threshold to held-out probabilities to obtain confusion counts.",
            st["body"],
        )
    )
    story.append(Paragraph("TABLE III<br/>UNAUGMENTED FINE-TUNING AT LOW FALSE-ALARM RATES", st["table_title"]))
    story.append(
        make_ieee_table(
            ["Product", "R@5%FPR", "Op. recall", "Op. FPR"],
            [
                ["tile", "0.460 ± 0.144", "0.548 ± 0.095", "0.216 ± 0.034"],
                ["transistor", "0.567 ± 0.058", "0.767 ± 0.029", "0.211 ± 0.069"],
                ["toothbrush", "0.178 ± 0.038", "0.333 ± 0.115", "0.444 ± 0.096"],
            ],
            [0.80 * inch, 0.89 * inch, 0.89 * inch, 0.89 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(Paragraph("TABLE IV<br/>HELD-OUT CONFUSION COUNTS", st["table_title"]))
    story.append(
        make_ieee_table(
            ["Product", "TN", "FP", "FN", "TP"],
            [
                ["tile", "13.3 ± 0.6", "3.7 ± 0.6", "19.0 ± 4.0", "23.0 ± 4.0"],
                ["transistor", "23.7 ± 2.1", "6.3 ± 2.1", "4.7 ± 0.6", "15.3 ± 0.6"],
                ["toothbrush", "3.3 ± 0.6", "2.7 ± 0.6", "10.0 ± 1.7", "5.0 ± 1.7"],
            ],
            [0.75 * inch, 0.68 * inch, 0.68 * inch, 0.68 * inch, 0.68 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "Only three tile, six transistor, and one toothbrush good images are available for threshold calibration. "
            "A 5% validation budget therefore allows zero false alarms for every product. The classifier sets the threshold "
            "immediately above the largest validation good score. A single unusual good image can change that operating point substantially.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "The held-out toothbrush set contains six good images. One false alarm already gives an FPR of 16.7%, so its "
            "empirical Recall@5%FPR is determined entirely by points with zero false alarms. This coarse resolution matters "
            "when interpreting seed-to-seed variation.",
            st["body"],
        )
    )

    # ---------------- PAGE 3: Top Left Column ----------------
    story.append(NextPageTemplate("Page3"))
    story.append(PageBreak())
    story.append(Paragraph("V. AUGMENTATION AND LABEL PRESERVATION", st["section"]))
    story.append(
        Paragraph(
            "Each transform is applied only during training. Horizontal flip has probability 0.5. Rotation samples 0°, 90°, "
            "180°, or 270° uniformly. Color jitter varies brightness, contrast, and saturation by 0.3 and hue by 0.05. "
            "Gaussian blur uses a seven-pixel kernel and sigma from 0.5 to 2.5. Random resized crop retains 0.4–1.0 of the "
            "area at an aspect ratio of 0.9–1.1. Random erasing uses probability 0.5 and area fraction 0.02–0.15.",
            st["body"],
        )
    )
    story.append(Paragraph("TABLE V<br/>PAIRED CHANGE IN AUROC FROM NO AUGMENTATION", st["table_title"]))
    story.append(
        make_ieee_table(
            ["Transform", "Tile", "Transistor", "Toothbrush"],
            [
                ["hflip", "0.022 ± 0.024", "0.004 ± 0.060", "0.022 ± 0.029"],
                ["rot90", "0.106 ± 0.076", "-0.017 ± 0.111", "-0.033 ± 0.117"],
                ["color", "0.137 ± 0.113", "-0.028 ± 0.025", "-0.007 ± 0.013"],
                ["blur", "0.143 ± 0.143", "-0.033 ± 0.068", "0.033 ± 0.040"],
                ["crop", "0.167 ± 0.121", "0.022 ± 0.041", "0.019 ± 0.100"],
                ["erasing", "-0.003 ± 0.036", "-0.012 ± 0.064", "-0.011 ± 0.033"],
            ],
            [0.74 * inch, 0.91 * inch, 0.91 * inch, 0.91 * inch],
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "For tile, crop raises mean AUROC from 0.687 to 0.854. Blur and color jitter also improve ranking. Texture "
            "features can remain informative when the field of view or illumination changes. This is a possible explanation "
            "for the pattern in Table V, rather than a measured mechanism.",
            st["body"],
        )
    )
    story.append(FrameBreak())

    # ---------------- PAGE 3: Top Right Column ----------------
    story.append(Paragraph("A. Does a cropped image still justify its label?", st["subsection"]))
    story.append(
        Paragraph(
            "We apply the same sampled crop to each defect-labeled training image and its ground-truth mask. Across 50 trials "
            "per image, we count the fraction of crops retaining less than 10% of the original annotated pixels. The rates are "
            "2.3% for tile, 4.1% for transistor, and 1.5% for toothbrush. This diagnostic uses 256-pixel masks; training "
            "samples its crops after resizing to 224 pixels.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "For transistor, crop raises mean AUROC from 0.872 to 0.893, even though it has the highest rate of near-complete "
            "mask loss in the crop diagnostic. Fig. 1 explains how both findings can hold: AUROC aggregates ranking across "
            "held-out images, whereas a missing mask identifies one training view with an unreliable label.",
            st["body"],
        )
    )
    story.append(
        Paragraph(
            "For toothbrush, blur gives the largest mean improvement, from 0.489 to 0.522. Right-angle rotation lowers mean "
            "AUROC to 0.456. With 16 training images and only one fixed split, the experiment provides limited evidence about "
            "whether these changes transfer to other camera setups.",
            st["body"],
        )
    )
    story.append(FrameBreak())

    # ---------------- PAGE 3: Bottom Full-Width Fig. 1 ----------------
    fig1 = scaled_image(RESULTS_DIR / "crop_transistor.png", CONTENT_W, 2.48 * inch)
    fig1.hAlign = "CENTER"
    story.append(fig1)
    story.append(
        Paragraph(
            "Fig. 1. Label-breaking crop from the transistor training set. Left: the cyan crop excludes the red cut-lead "
            "annotation, which covers 1.13% of the original image. Center: the transformed input still carries the defective "
            "label. Right: zero annotated defect pixels remain.",
            st["caption"],
        )
    )

    # ---------------- PAGE 4: Top Full-Width Section VI + Fig. 2 ----------------
    story.append(NextPageTemplate("Page4"))
    story.append(PageBreak())
    story.append(Paragraph("VI. ERROR ANALYSIS", st["section"]))
    fig2 = scaled_image(RESULTS_DIR / "errors_transistor.png", CONTENT_W, 3.65 * inch)
    fig2.hAlign = "CENTER"
    story.append(fig2)
    story.append(
        Paragraph(
            "Fig. 2. Three false negatives (left) and three false positives (right) for unaugmented transistor fine-tuning, "
            "seed 0. Rows show the input and score, the ground-truth overlay, and the defect-class Grad-CAM [5]. Each "
            "heatmap is normalized separately.",
            st["caption"],
        )
    )
    story.append(FrameBreak())

    # ---------------- PAGE 4: Bottom Left Column ----------------
    story.append(Paragraph("A. Missed defects", st["subsection"]))
    story.append(
        Paragraph(
            "The operating threshold is 0.210. The cut lead scores 0.092, the damaged case 0.137, and the bent lead 0.138. "
            "In the cut-lead image, the mask follows the lower leads while the strongest heatmap response appears at the "
            "upper-left board hole. In the damaged-case image the mask marks the lower-right case edge, but the response "
            "concentrates on the left board margin. The bent-lead mask is also low in the frame, away from the warmest "
            "upper-corner responses.",
            st["body"],
        )
    )
    story.append(Paragraph("B. False alarms", st["subsection"]))
    story.append(
        Paragraph(
            "Good images 013, 008, and 049 score 0.365, 0.304, and 0.294. Image 013 has a broad left-edge response; image 008 "
            "highlights lateral board holes; image 049 emphasizes the upper-left hole. The recurrence of board features in both "
            "missed and falsely flagged parts suggests sensitivity to fixture appearance. Grad-CAM indicates an association "
            "with the model score and cannot establish the physical cause.",
            st["body"],
        )
    )
    story.append(FrameBreak())

    # ---------------- PAGE 4: Bottom Right Column ----------------
    story.append(Paragraph("VII. CONCLUSION", st["section"]))
    story.append(
        Paragraph(
            "A single training prescription gives different outcomes across products. Crop improves tile ranking and can still "
            "remove all evidence for a specific defect. Transistor heatmaps expose a second issue: visually salient board "
            "holes can dominate the response while the marked damage lies on a lead. Evaluating both label preservation and "
            "operating-point errors gives a more complete account than mean AUROC alone.",
            st["body"],
        )
    )
    story.append(Paragraph("REFERENCES", st["section"]))
    refs = [
        "[1] P. Bergmann, M. Fauser, D. Sattlegger, and C. Steger, “MVTec AD—A comprehensive real-world dataset for unsupervised anomaly detection,” in <i>Proc. CVPR</i>, 2019.",
        "[2] P. Bergmann, K. Batzner, M. Fauser, D. Sattlegger, and C. Steger, “The MVTec anomaly detection dataset: A comprehensive real-world dataset for unsupervised anomaly detection,” <i>Int. J. Comput. Vis.</i>, vol. 129, 2021.",
        "[3] K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image recognition,” in <i>Proc. CVPR</i>, 2016.",
        "[4] J. Yosinski, J. Clune, Y. Bengio, and H. Lipson, “How transferable are features in deep neural networks?” in <i>Adv. Neural Inf. Process. Syst.</i>, 2014.",
        "[5] R. R. Selvaraju et al., “Grad-CAM: Visual explanations from deep networks via gradient-based localization,” in <i>Proc. ICCV</i>, 2017.",
    ]
    for r in refs:
        story.append(Paragraph(r, st["ref"]))

    doc.build(story)
    print(f"Built {OUTPUT_PDF} ({OUTPUT_PDF.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_pdf()
