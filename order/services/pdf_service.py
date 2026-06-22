# =========================================================
# PDF SERVICES
# order/services/pdf_service.py
# =========================================================

from io import BytesIO

from django.http import HttpResponse

from reportlab.platypus import (

    SimpleDocTemplate,

    Paragraph,

    Spacer,

    Table,

    TableStyle,

)

from reportlab.lib import colors

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import A4


# =========================================================
# GENERATE ORDER INVOICE PDF
# =========================================================

def generate_order_invoice_pdf(
    *,
    order,
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(

        buffer,

        pagesize=A4,

        rightMargin=40,

        leftMargin=40,

        topMargin=40,

        bottomMargin=28,

    )

    styles = getSampleStyleSheet()

    elements = []

    # =====================================================
    # TITLE
    # =====================================================

    title = Paragraph(

        f"Invoice - {order.order_number}",

        styles['Title']

    )

    elements.append(title)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # CUSTOMER INFO
    # =====================================================

    customer_info = Paragraph(

        f"""
        <b>Customer:</b> {order.customer_name}<br/>
        <b>Email:</b> {order.customer_email}<br/>
        <b>Phone:</b> {order.customer_phone}<br/>
        <b>Address:</b> {order.shipping_address}<br/>
        <b>Status:</b> {order.status}<br/>
        """,

        styles['BodyText']

    )

    elements.append(customer_info)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # ITEMS TABLE
    # =====================================================

    data = [

        [

            'Product',

            'Qty',

            'Unit Price',

            'Total',

        ]

    ]

    for item in order.items.all():

        data.append([

            item.product_name,

            str(item.quantity),

            f"${item.unit_price}",

            f"${item.total_price}",

        ])

    table = Table(data)

    table.setStyle(

        TableStyle([

            (

                'BACKGROUND',

                (0, 0),

                (-1, 0),

                colors.grey

            ),

            (

                'TEXTCOLOR',

                (0, 0),

                (-1, 0),

                colors.whitesmoke

            ),

            (

                'GRID',

                (0, 0),

                (-1, -1),

                1,

                colors.black

            ),

            (

                'FONTNAME',

                (0, 0),

                (-1, 0),

                'Helvetica-Bold'

            ),

        ])

    )

    elements.append(table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # TOTALS
    # =====================================================

    totals = Paragraph(

        f"""
        <b>Subtotal:</b> ${order.subtotal}<br/>
        <b>Tax:</b> ${order.tax}<br/>
        <b>Shipping Fee:</b> ${order.shipping_fee}<br/>
        <b>Total:</b> ${order.total_charge}<br/>
        """,

        styles['BodyText']

    )

    elements.append(totals)

    # =====================================================
    # BUILD PDF
    # =====================================================

    doc.build(elements)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf


# =========================================================
# GENERATE RECEIPT PDF
# =========================================================

def generate_order_receipt_pdf(
    *,
    order,
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(

        buffer,

        pagesize=A4,

    )

    styles = getSampleStyleSheet()

    elements = []

    # =====================================================
    # TITLE
    # =====================================================

    title = Paragraph(

        f"Receipt - {order.order_number}",

        styles['Title']

    )

    elements.append(title)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # RECEIPT INFO
    # =====================================================

    receipt_info = Paragraph(

        f"""
        <b>Receipt Number:</b>
        {order.receipt.receipt_number}<br/>

        <b>Order Number:</b>
        {order.order_number}<br/>

        <b>Paid At:</b>
        {order.purchased_at}<br/>

        <b>Total Paid:</b>
        ${order.total_charge}<br/>
        """,

        styles['BodyText']

    )

    elements.append(receipt_info)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # THANK YOU
    # =====================================================

    thank_you = Paragraph(

        "Thank you for your purchase.",

        styles['Heading2']

    )

    elements.append(thank_you)

    # =====================================================
    # BUILD PDF
    # =====================================================

    doc.build(elements)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf