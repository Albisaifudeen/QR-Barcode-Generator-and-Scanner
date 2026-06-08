from barcode import Code128
from barcode.writer import ImageWriter
from io import BytesIO

def generate_barcode(data):

    barcode_buffer = BytesIO()

    barcode_obj = Code128(
        data,
        writer=ImageWriter()
    )

    barcode_obj.write(barcode_buffer)

    barcode_buffer.seek(0)

    return barcode_buffer