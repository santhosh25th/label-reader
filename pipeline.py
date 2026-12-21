import sys
from ultralytics import YOLO  # keep this import before paddleocr
from paddleocr import PaddleOCR

detector = YOLO("models/best.pt")
ocr = PaddleOCR(lang="en", device="cpu", enable_mkldnn=False,
                use_doc_orientation_classify=False,
                use_doc_unwarping=False,
                use_textline_orientation=False)

def read_label(path):
    result = detector.predict(path, conf=0.5, device=0, verbose=False)[0]
    plates = []
    for box in result.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        crop = result.orig_img[y1:y2, x1:x2]  # cut out just the plate
        lines = []
        for page in ocr.predict(crop):
            lines += page["rec_texts"]
        plates.append({"confidence": float(box.conf[0]), "lines": lines})
    return plates

if __name__ == "__main__":
    plates = read_label(sys.argv[1])
    if not plates:
        print("No nameplate found")
    for p in plates:
        print(f"\nPlate found (confidence {p['confidence']:.2f})")
        print("\n".join(p["lines"]))