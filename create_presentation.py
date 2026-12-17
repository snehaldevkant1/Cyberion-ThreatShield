from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


OUT = Path(r"D:\Project 2\Cyberion ThreatShield\presentation\Cyberion_ThreatShield_Final_Presentation.pptx")
OUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = RGBColor(9, 20, 40)
BLUE = RGBColor(38, 116, 195)
CYAN = RGBColor(54, 190, 205)
WHITE = RGBColor(244, 248, 252)
LIGHT = RGBColor(205, 218, 233)
GREEN = RGBColor(74, 190, 150)
AMBER = RGBColor(232, 180, 65)
RED = RGBColor(230, 95, 95)
GRAY = RGBColor(127, 145, 165)


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def add_textbox(slide, text, left, top, width, height, size=20, color=WHITE, bold=False):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.font.name = "Aptos"
    paragraph.font.size = Pt(size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = color
    return box


def add_title(slide, title, subtitle=None):
    add_textbox(slide, title, 0.65, 0.38, 12.0, 0.58, 28, WHITE, True)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.03), Inches(1.1), Inches(0.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = CYAN
    bar.line.fill.background()
    if subtitle:
        add_textbox(slide, subtitle, 0.65, 1.15, 11.8, 0.38, 12, LIGHT)


def add_footer(slide, number):
    add_textbox(slide, "Cyberion ThreatShield | Simulated APT29 training telemetry", 0.65, 7.08, 9.5, 0.20, 8, GRAY)
    add_textbox(slide, str(number), 12.1, 7.02, 0.55, 0.24, 9, GRAY, True).text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT


def add_bullets(slide, bullets, left=0.82, top=1.7, width=11.7, height=4.9, size=18):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    for i, item in enumerate(bullets):
        paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        paragraph.text = item
        paragraph.level = 0
        paragraph.font.name = "Aptos"
        paragraph.font.size = Pt(size)
        paragraph.font.color.rgb = WHITE
        paragraph.space_after = Pt(10)
        paragraph.text = "• " + item


def add_card(slide, title, body, left, top, width, height, accent=BLUE):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(16, 32, 58)
    card.line.color.rgb = accent
    card.line.width = Pt(1.5)
    add_textbox(slide, title, left + 0.22, top + 0.18, width - 0.44, 0.42, 16, accent, True)
    add_textbox(slide, body, left + 0.22, top + 0.72, width - 0.44, height - 0.88, 13, LIGHT)


def base_slide():
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = NAVY
    return slide


# 1 - Title
slide = base_slide()
add_textbox(slide, "CYBERION THREATSHIELD", 0.75, 1.55, 11.8, 0.75, 38, WHITE, True)
add_textbox(slide, "Detection Engineering & Threat Hunting", 0.75, 2.35, 11.8, 0.55, 24, CYAN, True)
add_textbox(slide, "APT29 training telemetry assessment", 0.75, 3.05, 9.5, 0.38, 16, LIGHT)
tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(4.05), Inches(3.7), Inches(0.62))
tag.fill.solid()
tag.fill.fore_color.rgb = BLUE
tag.line.fill.background()
add_textbox(slide, "Intern detection engineering project", 0.95, 4.18, 3.3, 0.28, 13, WHITE, True)
add_footer(slide, 1)

# 2 - Objective
slide = base_slide()
add_title(slide, "Project Objective", "Scope, mission and intended outcomes")
add_bullets(slide, [
    "Review public training telemetry and identify suspicious behaviors.",
    "Create and test Sigma detection rules.",
    "Perform threat hunts and correlate process activity.",
    "Document incident-style cases, response playbooks and coverage.",
    "Do not build a production response platform or imply real-world compromise.",
])
add_footer(slide, 2)

# 3 - Architecture
slide = base_slide()
add_title(slide, "Data Flow and Project Workflow", "From sample telemetry to documented evidence")
steps = [
    ("1", "Telemetry", "APT29 JSONL\nZeek DNS"),
    ("2", "Review", "Jupyter notebooks\nField analysis"),
    ("3", "Detect", "11 standalone rules\n4 correlations"),
    ("4", "Investigate", "Hunts and process GUIDs"),
    ("5", "Document", "Cases, IOCs,\nplaybooks"),
]
for i, (num, title, body) in enumerate(steps):
    left = 0.7 + i * 2.48
    add_card(slide, f"{num}. {title}", body, left, 2.15, 2.12, 2.2, CYAN if i < 3 else GREEN)
    if i < 4:
        arrow = slide.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(left + 2.13), Inches(2.88), Inches(0.28), Inches(0.48))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = BLUE
        arrow.line.fill.background()
add_footer(slide, 3)

# 4 - Data sources
slide = base_slide()
add_title(slide, "Data Sources", "Training datasets used in the assessment")
add_card(slide, "APT29 host JSONL", "196,081 events processed\nWindows process, process-access,\nnetwork and DNS events\nSimulated host activity", 0.75, 1.75, 5.85, 3.25, RED)
add_card(slide, "Zeek DNS log", "21 DNS records\nNOERROR, NXDOMAIN and other\ninternal and external-style queries\nNo confirmed C2 finding", 6.75, 1.75, 5.85, 3.25, CYAN)
add_textbox(slide, "Both sources are training telemetry. Findings describe recorded training activity, not a live enterprise incident.", 0.75, 5.45, 11.85, 0.58, 14, AMBER, True)
add_footer(slide, 4)

# 5 - Detection coverage
slide = base_slide()
add_title(slide, "Sigma Detection Rules", "15 tested rules: 11 standalone and 4 correlations")
add_card(slide, "Standalone rules (11)", "Hidden PowerShell bypass\nPowerShell gzip/Base64 script block\nPowerShell access to LSASS\nPowerShell remote thread in LSASS\nSCR launched from ProgramData\nSCR TCP connection\nSCR DNS query\nEvent ID 4672 special privileges\nPSEXESVC service installation (7045)\nPSEXESVC write access to ADMIN$ (5145)\nRundll32 WebDAV DavSetCookie", 0.75, 1.72, 5.85, 3.95, BLUE)
add_card(slide, "Correlation rules (4)", "SCR launch -> TCP connection\nPowerShell launch -> LSASS access\nSCR launch -> TCP -> DNS sequence\nADMIN$ write request -> PSEXESVC service install\n\nMatches are investigation leads, not proof of malicious activity.", 6.75, 1.72, 5.85, 3.95, GREEN)
add_textbox(slide, "Rules were tested against available simulated telemetry; assess false positives and context during investigation.", 0.75, 6.02, 11.85, 0.38, 13, LIGHT)
add_footer(slide, 5)

# 6 - Hunt 1
slide = base_slide()
add_title(slide, "Threat Hunt 1: Failed Logons", "Hypothesis, method and result")
add_card(slide, "Hypothesis", "Repeated failed logons may indicate password guessing.", 0.75, 1.72, 3.55, 2.0, AMBER)
add_card(slide, "Method", "Exact failed-logon phrase search followed by broader keyword review.", 4.88, 1.72, 3.55, 2.0, BLUE)
add_card(slide, "Result", "Inconclusive: exact search found zero events; broad matches were unrelated.", 9.02, 1.72, 3.55, 2.0, RED)
add_textbox(slide, "Conclusion: no failed-logon evidence was confirmed by the searches performed.", 0.75, 5.25, 11.85, 0.55, 16, AMBER, True)
add_footer(slide, 6)

# 7 - Hunt 2
slide = base_slide()
add_title(slide, "Threat Hunt 2: Hidden PowerShell", "Process chain and suspicious execution")
add_bullets(slide, [
    "The tuned rule detects the direct PowerShell launch at record #6930; related child activity was reviewed separately.",
    "PID 2976 launched hidden PowerShell with execution-policy bypass and read code from monkey.png.",
    "The command extracted bytes from monkey.png and executed recovered code.",
    "The process later accessed LSASS.",
])
add_card(slide, "ATT&CK", "T1059.001 PowerShell\nT1027.003 Steganography\nT1003.001 LSASS Memory", 9.25, 1.65, 3.35, 3.2, RED)
add_footer(slide, 7)

# 8 - Case 1
slide = base_slide()
add_title(slide, "Case 01: PowerShell Access to LSASS", "Simulated credential-access investigation")
add_card(slide, "Timeline", "02:58:44 UTC - Hidden PowerShell PID 2976 starts\n03:05:16 UTC - LSASS accessed twice", 0.75, 1.72, 4.05, 2.6, RED)
add_card(slide, "Evidence", "Process GUID links launch and LSASS events\nRecords #6930, #53267 and #53270\nBroad access values 0x1F3FFF and 0x1FFFFF", 5.05, 1.72, 4.05, 2.6, BLUE)
add_card(slide, "Assessment", "True positive for simulated malicious activity\nDoes not prove credentials were extracted\nInitial entry point unknown", 9.35, 1.72, 3.25, 2.6, AMBER)
add_footer(slide, 8)

# 9 - Case 2
slide = base_slide()
add_title(slide, "Case 02: SCR Execution and Staging", "Multi-signal process investigation")
timeline = [
    ("02:55:56", "PID 8524 launched from explorer.exe"),
    ("02:55:59", "TCP connection to 192.168.0.5:1234"),
    ("02:56:00", "DNS queries, including SCRANTON"),
    ("02:57:00", "Created monkey.png"),
]
y = 1.65
for time, text in timeline:
    add_card(slide, time, text, 0.75, y, 5.5, 0.95, BLUE)
    y += 1.08
add_card(slide, "Assessment", "True positive for suspicious activity in the training scenario.\n\nLikely root cause: execution of the observed SCR program; its origin and network purpose remain unknown.\n\nNo confirmed exfiltration, credential extraction, or persistence.", 7.0, 1.65, 5.55, 3.45, AMBER)
add_textbox(slide, "This is not a real-world compromise finding.", 7.0, 5.42, 5.55, 0.42, 14, RED, True)
add_footer(slide, 9)

# 10 - Correlations
slide = base_slide()
add_title(slide, "Correlation Rules", "Four temporal relationships validated")
add_card(slide, "1. SCR launch -> TCP", "Records #373 and #567\nSame Process GUID; within five minutes", 0.75, 1.75, 5.7, 1.85, CYAN)
add_card(slide, "2. PowerShell -> LSASS", "Records #6930, #53267 and #53270\nGrouped by PID 2976", 6.85, 1.75, 5.7, 1.85, RED)
add_card(slide, "3. SCR -> TCP -> DNS", "Records #373, #567 and #583\nSame Process GUID; ordered sequence", 0.75, 3.9, 5.7, 1.85, GREEN)
add_card(slide, "4. ADMIN$ -> PSEXESVC", "Four write-access requests followed by service installs\nSame NASHUA host; 18–21 seconds later", 6.85, 3.9, 5.7, 1.85, AMBER)
add_footer(slide, 10)

# 11 - ATT&CK matrix
slide = base_slide()
add_title(slide, "ATT&CK Coverage", "20 techniques assessed: 6 covered, 13 partially covered, 1 not covered")
add_card(slide, "Covered by tested rule + direct evidence (6)", "T1059.001 PowerShell\nT1003.001 LSASS Memory\nT1055 Process Injection\nT1543.003 Windows Service\nT1021.002 Admin Shares\nT1218.011 Rundll32", 0.75, 1.7, 5.3, 3.95, GREEN)
add_card(slide, "Partial / not covered (14)", "Partial: T1204.002, T1078, T1021.001,\nT1059.003, T1016, T1070.004,\nT1560.001, T1053.005, T1005, T1135,\nT1570, T1105, T1027.003\n\nNot covered: T1071.004 DNS\n\nPartial rows lack specific detection or\nconclusive evidence; DNS C2 was not found.", 6.25, 1.7, 6.35, 3.95, AMBER)
add_textbox(slide, "Coverage counts match the evidence-qualified matrix; partial techniques are not presented as confirmed detections.", 0.75, 5.92, 11.85, 0.42, 14, GREEN, True)
add_footer(slide, 11)

# 12 - Limitations
slide = base_slide()
add_title(slide, "Methodology and Limitations", "How evidence was handled")
add_card(slide, "Method", "Hypothesis-first hunts\nSigma syntax and match tests\nUTC timeline correlation\nProcess GUID and PID linkage", 0.75, 1.72, 5.85, 3.25, BLUE)
add_card(slide, "Limitations", "Simulated telemetry only\nRule match is not proof\nExact IOC reputation not verified\nNo confirmed C2 or credential extraction", 6.75, 1.72, 5.85, 3.25, AMBER)
add_footer(slide, 12)

# 13 - Conclusion
slide = base_slide()
add_title(slide, "Conclusion and Recommendations", "What to deliver next")
add_bullets(slide, [
    "Preserve clear separation between observations, hypotheses and unknowns.",
    "The 15-rule target is met (11 standalone, 4 correlations); all rules have evidence and documented limitations.",
    "The matrix has 6 Covered, 13 Partially Covered, and 1 Not Covered technique.",
    "Two evidence-backed false-positive tuning passes are complete; a third remains outstanding pending a benign example.",
    "Exact IOC reputation was not verified; public references provide dataset and actor context only.",
])
add_textbox(slide, "All findings remain limited to simulated APT29 training telemetry.", 0.82, 6.23, 11.7, 0.38, 14, CYAN, True)
add_footer(slide, 13)

prs.save(OUT)
print(OUT)
