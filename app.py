import streamlit as st
import qrcode
import barcode
from barcode.writer import ImageWriter
from PIL import Image
from io import BytesIO
import numpy as np
import zxingcpp

st.set_page_config(
    page_title="QR & Barcode Suite",
    page_icon="📷",
    layout="wide"
)

st.title("📷 QR & Barcode Generator + Scanner")

tab1, tab2, tab3 = st.tabs([
    "QR Generator",
    "Barcode Generator",
    "Scanner"
])

# ==================================================
# QR GENERATOR
# ==================================================

with tab1:

    st.header("Generate QR Code")

    qr_text = st.text_area(
        "Enter text or URL"
    )

    if st.button("Generate QR"):

        if qr_text.strip():

            qr = qrcode.QRCode(
                version=1,
                box_size=10,
                border=4
            )

            qr.add_data(qr_text)
            qr.make(fit=True)

            qr_img = qr.make_image(
                fill_color="black",
                back_color="white"
            )

            # Convert to real PIL Image
            qr_img = qr_img.get_image()

            st.image(
                qr_img,
                caption="Generated QR Code"
            )

            buffer = BytesIO()

            qr_img.save(
                buffer,
                format="PNG"
            )

            buffer.seek(0)

            st.download_button(
                "Download QR",
                data=buffer,
                file_name="qr_code.png",
                mime="image/png"
            )

# ==================================================
# BARCODE GENERATOR
# ==================================================

with tab2:

    st.header("Generate Barcode")

    barcode_text = st.text_input(
        "Enter text",
        value="123456789"
    )

    if st.button("Generate Barcode"):

        try:

            barcode_buffer = BytesIO()

            code128 = barcode.get(
                "code128",
                barcode_text,
                writer=ImageWriter()
            )

            code128.write(barcode_buffer)

            barcode_buffer.seek(0)

            barcode_img = Image.open(
                barcode_buffer
            )

            st.image(
                barcode_img,
                caption="Generated Barcode"
            )

            barcode_buffer.seek(0)

            st.download_button(
                "Download Barcode",
                data=barcode_buffer,
                file_name="barcode.png",
                mime="image/png"
            )

        except Exception as e:

            st.error(str(e))

# ==================================================
# SCANNER
# ==================================================

with tab3:

    st.header("Scan QR / Barcode")

    uploaded = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded is not None:

        try:

            # Open image and convert to RGB
            image = Image.open(uploaded).convert("RGB")

            st.image(
                image,
                caption="Uploaded Image",
                use_container_width=True
            )

            # Convert PIL image to NumPy array
            img_np = np.array(image)

            # Scan QR / Barcode
            results = zxingcpp.read_barcodes(img_np)

            if len(results) > 0:

                st.success(
                    f"Found {len(results)} code(s)"
                )

                for result in results:

                    st.write(
                        f"### Type: {result.format}"
                    )

                    st.code(result.text)

            else:

                st.warning(
                    "No QR Code or Barcode detected."
                )

        except Exception as e:

            st.error(
                f"Scanner Error: {str(e)}"
            )