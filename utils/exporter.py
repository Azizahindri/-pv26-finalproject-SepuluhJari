import csv
from datetime import datetime

def export_to_csv(sessions, filename):
    # sessions: list of (id, wpm, accuracy, duration, quote_text, author, played_at)
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["No", "WPM", "Akurasi (%)", "Durasi (detik)", "Penulis", "Kutipan", "Waktu"])
        for i, row in enumerate(sessions, 1):
            writer.writerow([
                i,
                f"{row[1]:.1f}",
                f"{row[2]:.1f}",
                row[3],
                row[5],
                row[4],
                row[6]
            ])
    return filename

def export_to_pdf(sessions, username, filename):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
    except ImportError:
        return None, "reportlab belum terinstal. Jalankan: pip install reportlab"

    try:
        doc = SimpleDocTemplate(filename, pagesize=A4)
        styles = getSampleStyleSheet()
        elements = []

        elements.append(Paragraph(f"Laporan Latihan Mengetik - {username}", styles["Title"]))
        elements.append(Paragraph(
            f"Dicetak: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            styles["Normal"]
        ))
        elements.append(Spacer(1, 20))

        headers = ["No", "WPM", "Akurasi (%)", "Durasi (s)", "Penulis", "Waktu"]
        table_data = [headers]
        for i, row in enumerate(sessions, 1):
            table_data.append([
                str(i),
                f"{row[1]:.1f}",
                f"{row[2]:.1f}",
                str(row[3]),
                str(row[5]),
                str(row[6])
            ])

        table = Table(table_data, colWidths=[30, 50, 70, 60, 100, 130])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e2b714")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#323437")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f5f5")]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))
        elements.append(table)
        doc.build(elements)
        return filename, None

    except Exception as e:
        return None, str(e)