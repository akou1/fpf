from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display



pdfmetrics.registerFont(TTFont("Calibri", "calibri.ttf"))


def fill_pdf_form(template_path: str, output_path: str, name: str, price: str):
    # 1. أنشئ صفحة مؤقتة تحتوي على النصوص
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)


    text = "السع ج"
    reshaped = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped)
    can.setFont("Calibri", 14)
    can.drawRightString(492, 612, bidi_text)   

    # ✏️ حدد الإحداثيات حسب مكان الحقول في القالب
    can.setFont("Helvetica", 8)     
    can.drawRightString(242, 424, "6622233444 cle: 77")
    can.drawRightString(242, 410, "6622233444 cle: 77")
    can.drawRightString(242, 396, "6622233444 cle: 77")
    can.drawRightString(242, 382, "6622233444 cle: 77")
    can.drawRightString(242, 368, "6622233444 cle: 77")
    can.drawRightString(242, 354, "6622233444 cle: 77")
    can.drawRightString(242, 340, "6622233444 cle: 77")
    can.drawRightString(242, 326, "6622233444 cle: 77")
    can.drawRightString(242, 312, "6622233444 cle: 77")
    can.drawRightString(242, 298, "6622233444 cle: 77")
    can.drawRightString(242, 284, "6622233444 cle: 77")
    can.drawRightString(242, 273, "6622233444 cle: 77")
    can.drawRightString(242, 259, "6622233444 cle: 77")
    # can.drawString(485, 615, "Top of A4")

    can.save()

    # 2. أعد تعيين المؤشر إلى بداية الملف المؤقت
    packet.seek(0)

    # 3. اقرأ القالب الأصلي والصفحة الجديدة
    new_pdf = PdfReader(packet)
    existing_pdf = PdfReader(open(template_path, "rb"))
    output = PdfWriter()

    # 4. دمج الصفحة الجديدة مع الصفحة الأولى من القالب
    page = existing_pdf.pages[0]
    page.merge_page(new_pdf.pages[0])
    output.add_page(page)

    # 5. حفظ الملف النهائي
    with open(output_path, "wb") as outputStream:
        output.write(outputStream)

    print(f"✅ تم إنشاء PDF جديد في: {output_path}")

# - X من 0 إلى 595.32
# - Y من 0 إلى 841.92


fill_pdf_form(
    template_path="forme2.pdf",
    output_path="filled_form.pdf",
    name="akou",
    price="3500",
)
