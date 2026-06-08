import numpy as np
import zxingcpp

def scan_image(image):

    img_np = np.array(image)

    detected = zxingcpp.read_barcodes(img_np)

    results = []

    for item in detected:

        results.append(
            {
                "type": str(item.format),
                "data": item.text
            }
        )

    return results