from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_report(
    subject,
    prediction,
    confidence,
    spam_probability,
    indicators,
    spam_features=None,
    legitimate_features=None
):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        title="MailGuard AI Security Report",
        author="Eva Abou Harb"
    )

    styles = getSampleStyleSheet()
    styles["Title"].textColor = colors.HexColor("#102a43")
    styles["Heading2"].textColor = colors.HexColor("#087ea4")

    elements = []

    def add_text(text):
        elements.append(
            Paragraph(escape(str(text)), styles["BodyText"])
        )
        elements.append(Spacer(1, 8))

    def add_heading(text):
        elements.append(Spacer(1, 12))
        elements.append(
            Paragraph(text, styles["Heading2"])
        )

    # REPORT HEADER
    elements.append(
        Paragraph("MailGuard AI", styles["Title"])
    )

    add_text("Intelligent Email Threat Detection System")
    add_text("Developed by Eva Abou Harb")
    add_text(
        f"Scan Date: {datetime.now():%B %d, %Y - %H:%M}"
    )

    # ANALYSIS SUMMARY
    add_heading("Threat Analysis Summary")

    add_text(f"Email Subject: {subject or 'Not provided'}")

    result = (
        "SPAM DETECTED"
        if prediction == 1
        else "LIKELY LEGITIMATE"
    )

    data = [
        ["Analysis Metric", "Result"],
        ["Classification", result],
        ["Model Confidence", f"{confidence:.2f}%"],
        ["Spam Probability", f"{spam_probability:.2f}%"],
        ["Warning Indicators", str(len(indicators))]
    ]

    table = Table(data, colWidths=[220, 220])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#102a43")),
        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),
        ("FONTNAME", (0, 0), (-1, 0),
         "Helvetica-Bold"),
        ("BACKGROUND", (0, 1), (-1, -1),
         colors.HexColor("#eef4f8")),
        ("GRID", (0, 0), (-1, -1),
         0.5, colors.lightgrey),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10)
    ]))

    elements.append(table)

    # SECURITY INDICATORS
    add_heading("Security Indicators")

    if indicators:
        for indicator in indicators:
            add_text(f"- {indicator}")
    else:
        add_text("No predefined warning indicators found.")

    # EXPLAINABLE AI
    add_heading("Explainable AI Findings")

    add_text("Features contributing toward spam:")

    for feature in spam_features or []:
        add_text(f"- {feature}")

    add_text("Features contributing toward legitimacy:")

    for feature in legitimate_features or []:
        add_text(f"- {feature}")

    add_text(
        "Feature contributions reflect model behavior "
        "and do not independently establish email safety."
    )

    # RECOMMENDED ACTION
    add_heading("Recommended Security Actions")

    if prediction == 1 or indicators:
        recommendations = [
            "Avoid clicking unexpected links.",
            "Do not share sensitive information.",
            "Verify the sender independently.",
            "Report suspicious emails when appropriate."
        ]
    else:
        recommendations = [
            "Verify unexpected requests.",
            "Remain cautious when opening attachments.",
            "Follow standard email security practices."
        ]

    for recommendation in recommendations:
        add_text(f"- {recommendation}")

    # DISCLAIMER
    add_heading("Disclaimer")

    add_text(
        "Model probabilities are estimates, not verified "
        "real-world risk levels. Security indicators are "
        "heuristic warnings, not confirmed threats."
    )

    elements.append(Spacer(1, 20))

    add_text(
        "MailGuard AI 2026 | Developed by Eva Abou Harb"
    )

    doc.build(elements)

    buffer.seek(0)

    return buffer.getvalue()