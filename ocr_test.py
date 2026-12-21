from paddleocr import PaddleOCR

# Load the OCR models (downloads them the first time)
ocr = PaddleOCR(
    lang="en",
    device="cpu",
    enable_mkldnn=False,  # avoids a common CPU error
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
)

# Read the text in the photo
for page in ocr.predict("label.jpg"):
    for text, score in zip(page["rec_texts"], page["rec_scores"]):
        print(f"{text}   (confidence: {score:.2f})")
