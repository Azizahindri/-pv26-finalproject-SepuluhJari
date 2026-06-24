import csv
from datetime import datetime

def export_to_csv(sessions, filename):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["No", "User", "WPM", "Akurasi (%)", "Durasi (detik)", "Penulis", "Kutipan", "Waktu"])
        
        for i, row in enumerate(sessions, 1):
            writer.writerow([
                i,
                row[1],                  
                f"{float(row[3]):.1f}",  
                f"{float(row[4]):.1f}",  
                row[5],                 
                row[7],                 
                row[6],                 
                row[8]                  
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

        elements.append(Paragraph(f"Laporan Global Leaderboard Latihan Mengetik", styles["Title"]))
        elements.append(Paragraph(
            f"Dicetak: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            styles["Normal"]
        ))
        elements.append(Spacer(1, 20))

        headers = ["No", "User", "WPM", "Akurasi (%)", "Durasi (s)", "Penulis", "Waktu"]
        table_data = [headers]
        
        for i, row in enumerate(sessions, 1):
            table_data.append([
                str(i),
                str(row[1]),             
                f"{float(row[3]):.1f}", 
                f"{float(row[4]):.1f}",  
                str(row[5]),            
                str(row[7]),       
                str(row[8])          
            ])

        table = Table(table_data, colWidths=[25, 75, 45, 65, 50, 95, 125])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e2b714")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#323437")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f5f5")]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"), 
            ("ALIGN", (1, 1), (1, -1), "LEFT"),    
            ("ALIGN", (5, 1), (5, -1), "LEFT"),   
        ]))
        elements.append(table)
        doc.build(elements)
        return filename, None

    except Exception as e:
        return None, str(e)