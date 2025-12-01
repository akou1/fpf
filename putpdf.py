from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display


# pdfmetrics.registerFont(TTFont("Calibri", "calibri.ttf"))
pdfmetrics.registerFont(TTFont("ArabicFontb", "Calibrib.ttf"))
pdfmetrics.registerFont(TTFont("ArabicFont", "Calibri.ttf"))


def fill_pdf_form(template_path: str, output_path: str, data: dict):
    # 1. أنشئ صفحة مؤقتة تحتوي على النصوص
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    name = data.get("name", "")
    lastname = data.get("lastname", "")
    date_necence = data.get("date_necence", "")
    place_necence = data.get("place_necence", "")
    telephone = data.get("telephone", "")
    numperiden = data.get("numperiden", "")
    adresse = data.get("adresse", "")
    date_ident = data.get("date_ident", "")
    price_prim = data.get("price_prim", "")
    perc = data.get("perc", "")
    allprice = data.get("allprice", "")
    numcute = data.get("numcute", "")
    montontperm = data.get("montontperm", "")
    datecute = data.get("datecute", "")
    ncompte = data.get("ncompte", "")
    ccp = data.get("ccp", "")

    # text = "066622884"
    # reshaped = arabic_reshaper.reshape(text)
    # bidi_text = get_display(reshaped)
    # can.setFont("Calibri", 10)
    can.setFont("ArabicFont", 14)

    # can.drawRightString(440, 539, bidi_text)  n card
    # can.drawRightString(440, 555, bidi_text) telepho
    # can.drawRightString(440, 569, bidi_text)  place nec
    # can.drawRightString(440, 585, bidi_text) date necence
    # can.drawRightString(440, 599, bidi_text) pre
    # can.drawRightString(440, 614, bidi_text) name
    #
    # c:\Windows\Fonts\TRADO.TTF c:\Windows\Fonts\TRADBDO.TTF
    # ✏️ حدد الإحداثيات حسب مكان الحقول في القالب
    can.setFont("ArabicFont", 8)
    can.drawRightString(440, 614, get_display(arabic_reshaper.reshape(f"{name}")))
    can.drawRightString(440, 599, get_display(arabic_reshaper.reshape(f"{lastname}")))
    can.drawRightString(440, 585, get_display(arabic_reshaper.reshape(f"{date_necence}")))
    can.drawRightString(440, 569, get_display(arabic_reshaper.reshape(f"{place_necence}")))
    can.drawRightString(440, 555, get_display(arabic_reshaper.reshape(f"{telephone}")))
    can.drawRightString(440, 540, get_display(arabic_reshaper.reshape(f"{numperiden}")))
    can.drawRightString(440, 526, get_display(arabic_reshaper.reshape(f"{date_ident}")))
    can.drawRightString(440, 512, get_display(arabic_reshaper.reshape(f"{adresse}")))
    can.drawRightString(173, 614, get_display(arabic_reshaper.reshape(f"{price_prim}")))
    can.drawRightString(173, 599, get_display(arabic_reshaper.reshape(f"{perc}")))
    can.drawRightString(173, 584, get_display(arabic_reshaper.reshape(f"{allprice}")))
    can.drawRightString(173, 569, get_display(arabic_reshaper.reshape(f"{numcute}")))
    can.drawRightString(173, 555, get_display(arabic_reshaper.reshape(f"{montontperm}")))
    can.drawRightString(173, 541, get_display(arabic_reshaper.reshape(f"{datecute}")))

    # can.drawRightString(440, 599, get_display(arabic_reshaper.reshape(f"{name}")))

    can.drawRightString(242, 424, f"{ccp}")
    can.drawRightString(242, 410, f"{ccp}")
    can.drawRightString(242, 396, f"{ccp}")
    can.drawRightString(242, 382, f"{ccp}")
    can.drawRightString(242, 368, f"{ccp}")
    can.drawRightString(242, 354, f"{ccp}")
    can.drawRightString(242, 340, f"{ccp}")
    can.drawRightString(242, 326, f"{ccp}")
    can.drawRightString(242, 312, f"{ccp}")
    can.drawRightString(242, 298, f"{ccp}")
    can.drawRightString(242, 284, f"{ccp}")
    can.drawRightString(242, 273, f"{ccp}")
    can.drawRightString(242, 259, f"{ccp}")
    can.setFont("ArabicFontb", 8)

    can.drawRightString(246, 523, get_display(arabic_reshaper.reshape(f"{ncompte}")))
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


data = {
    "name": " الالا االبس تابتسا تاسب تات عكّو",
    "lastname": "بن يوسف",
    "place_necence": "غرداية، الجزائر",
    "date_necence": "13/02/1996",
    "telephone": "0666228894",
    "ccp": "06662288 cle: 33",
    "numperiden": "234567890098765",
    "date_ident": "13/02/1998",
    "adresse": " حي البياضة الشوايحة",
    "price_prim": "200000 دج",
    "perc": "10%",
    "allprice": "123456 دج",
    "numcute": "12",
    "montontperm": "12345678 دج",
    "datecute": "13/12/1969",
    "ncompte": "حساب رقم : 123455666 مفتاح : 33",
}
fill_pdf_form("forme2.pdf", "filled_form.pdf", data)

# - X من 0 إلى 595.32
# - Y من 0 إلى 841.92


# fill_pdf_form(
#     template_path="forme2.pdf",
#     output_path="filled_form.pdf",
#     name="akou",
#     price="3500",
# )
