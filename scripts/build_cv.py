"""Generate the one-page CV PDF from the about-page facts."""

from pathlib import Path

from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

OUT = Path(__file__).resolve().parents[1] / "cv" / "maria-fedorova-cv.pdf"
GREEN = Color(47 / 255, 123 / 255, 33 / 255)
INK = Color(20 / 255, 20 / 255, 20 / 255)
MUTED = Color(80 / 255, 80 / 255, 80 / 255)

EXPERIENCE = [
    ("May 2022 – present", "Digital Designer (UI/UX) · TechLab", "Amsterdam · Initiated UX research for landing pages, redesigned the main mobile template (partly rolled out), analytics and competitor analysis, built a one-click project setup automation."),
    ("Mar 2020 – May 2022", "UI/UX Designer · Freelance", "Journey maps, personas, interface audits, user flows and mockups for websites and mobile apps."),
    ("Apr 2016 – Mar 2018", "Software Automation Engineer, QA Manager · AOL", "Dublin · Set up the QA process, led test automation, trained developers and QA."),
    ("Apr 2012 – Mar 2016", "Quality Assurance Engineer · Sigma", "Kharkiv · Test plans, manual and automated testing for international clients."),
    ("Aug 2011 – Aug 2012", "Senior Laboratory Assistant · Kharkiv National Medical University", "Research data collection and processing under strict protocols."),
]

EDUCATION = [
    ("2019 – 2021", "MSc Psychology", "V. N. Karazin Kharkiv National University"),
    ("2004 – 2010", "Doctor of Medicine, Community Health & Preventive Medicine", "Kharkiv National Medical University"),
    ("Certificates", "Professional Certificate in User Research", "UX Design Institute, accredited by Glasgow Caledonian University · Google UX Design · JavaScript · HTML & CSS"),
]


def wrap(c, text, font, size, width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = word if not line else f"{line} {word}"
        if c.stringWidth(trial, font, size) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=A4)
    width, height = A4
    left = 16 * mm
    right = width - 16 * mm
    y = height - 16 * mm

    c.setFillColor(GREEN)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(left, y, "MARIA FEDOROVA")
    c.setFillColor(INK)
    c.setFont("Helvetica", 10)
    y -= 14
    c.drawString(left, y, "UX researcher & designer  ·  Amsterdam")
    y -= 12
    c.setFillColor(MUTED)
    c.drawString(left, y, "m.fedorova.ddesign@gmail.com  ·  Open to UX research roles, Amsterdam / hybrid")

    y -= 16
    c.setStrokeColor(GREEN)
    c.setLineWidth(1.5)
    c.line(left, y, right, y)

    y -= 16
    c.setFillColor(INK)
    c.setFont("Helvetica", 10)
    intro = "Medical school taught me evidence-based thinking. A Master's in psychology gave me the theory behind behaviour. Six years of QA trained my eye for the moment a product breaks for a real person. Today I bring all three to UX research and design in Amsterdam."
    for line in wrap(c, intro, "Helvetica", 10, right - left):
        c.drawString(left, y, line)
        y -= 13

    def heading(label):
        nonlocal y
        y -= 8
        c.setFillColor(GREEN)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(left, y, label.upper())
        y -= 6
        c.setStrokeColor(Color(0.9, 0.9, 0.88))
        c.setLineWidth(0.4)
        c.line(left, y, right, y)
        y -= 14

    heading("Experience")
    for dates, title, detail in EXPERIENCE:
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 9)
        c.drawString(left, y, dates)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(left + 42 * mm, y, title)
        y -= 12
        c.setFont("Helvetica", 9)
        c.setFillColor(INK)
        for line in wrap(c, detail, "Helvetica", 9, right - left - 42 * mm):
            c.drawString(left + 42 * mm, y, line)
            y -= 11
        y -= 4

    heading("Education & certificates")
    for dates, title, detail in EDUCATION:
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 9)
        c.drawString(left, y, dates)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(left + 42 * mm, y, title)
        y -= 12
        c.setFont("Helvetica", 9)
        for line in wrap(c, detail, "Helvetica", 9, right - left - 42 * mm):
            c.drawString(left + 42 * mm, y, line)
            y -= 11
        y -= 3

    heading("Research, tools, languages")
    c.setFillColor(INK)
    c.setFont("Helvetica", 9)
    lines = [
        "Research: user interviews, usability testing, competitor analysis, affinity & empathy mapping, personas & journey maps, analytics & A/B testing.",
        "Tools: Figma, Miro, prototyping & wireframing, Webflow, HTML/CSS, Git.",
        "Languages: Ukrainian and Russian — native. English — full professional. Dutch — A2–B1.",
    ]
    for text in lines:
        for line in wrap(c, text, "Helvetica", 9, right - left):
            c.drawString(left, y, line)
            y -= 12

    c.save()
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
