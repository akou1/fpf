from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display
from datetime import datetime

# تسجيل الخط العربي
pdfmetrics.registerFont(TTFont("ArabicFont", "Calibri.ttf"))


def reshape(text):
    return get_display(arabic_reshaper.reshape(text))


def generate_installments(start_date, duration, amount, account_number):
    base_date = datetime.strptime(start_date, "%Y-%m-%d")
    rows = [["الشهر", "تاريخ الاقتطاع", "المبلغ", "رقم الحساب"]]

    max_months = 12
    for i in range(min(duration, max_months)):
        month_name = f"الشهر {i+1}"
        date = base_date.replace(
            month=((base_date.month + i - 1) % 12 + 1),
            year=base_date.year + ((base_date.month + i - 1) // 12),
        )
        date_str = date.strftime("%d/%m/%Y")
        rows.append([month_name, date_str, amount, account_number])

    if duration > max_months:
        remaining = duration - max_months
        last_date = base_date.replace(
            month=((base_date.month + max_months - 1) % 12 + 1),
            year=base_date.year + ((base_date.month + max_months - 1) // 12),
        )
        last_date_str = last_date.strftime("%d/%m/%Y")
        rows.append([f"باقي - {remaining} أشهر", last_date_str, amount, account_number])

    # تشكيل النص العربي داخل الجدول
    reshaped_rows = [[reshape(cell) for cell in row] for row in rows]
    return reshaped_rows


def create_pdf_table(output_path, table_data):
    can = canvas.Canvas(output_path, pagesize=A4)
    can.setFont("ArabicFont", 12)

    # إنشاء الجدول
    table = Table(table_data, colWidths=[100, 120, 100, 120])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, -1), "ArabicFont"),
                ("FONTSIZE", (0, 0), (-1, -1), 12),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
            ]
        )
    )

    # رسم الجدول
    table.wrapOn(can, 50, 700)
    table.drawOn(can, 50, 700 - len(table_data) * 20)

    can.save()
    print(f"✅ تم إنشاء جدول الأقساط في: {output_path}")


# بيانات الإدخال
start_date = "2026-01-05"
duration = 16  # عدد الأشهر
amount = "3500 دج"
account_number = "1234567890 cle : 55"

# توليد الجدول وإنشاء PDF
table_data = generate_installments(start_date, duration, amount, account_number)
create_pdf_table("formidable.pdf", table_data)
