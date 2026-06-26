from io import BytesIO
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import (
    getSampleStyleSheet
)

def generate_pdf(
    disease,
    confidence,
    info
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "AgriVision AI Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1,12)
    )

    content.append(
        Paragraph(
            f"Disease: {disease}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Confidence: {confidence:.2f}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            info["description"],
            styles["Normal"]
        )
    )

    doc.build(content)

    buffer.seek(0)

    return buffer