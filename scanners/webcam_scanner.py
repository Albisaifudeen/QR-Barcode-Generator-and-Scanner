import cv2
import zxingcpp

def start_webcam_scanner():

    cap = cv2.VideoCapture(0)

    while True:

        success, frame = cap.read()

        if not success:
            break

        results = zxingcpp.read_barcodes(frame)

        for result in results:

            text = result.text

            try:
                points = result.position

                pts = [
                    (int(points.top_left.x), int(points.top_left.y)),
                    (int(points.top_right.x), int(points.top_right.y)),
                    (int(points.bottom_right.x), int(points.bottom_right.y)),
                    (int(points.bottom_left.x), int(points.bottom_left.y))
                ]

                for i in range(4):
                    cv2.line(
                        frame,
                        pts[i],
                        pts[(i + 1) % 4],
                        (0, 255, 0),
                        2
                    )

                cv2.putText(
                    frame,
                    text,
                    pts[0],
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            except:
                pass

        cv2.imshow(
            "QR / Barcode Scanner",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()