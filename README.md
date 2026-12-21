# Industrial Label Reader
Detects industrial labels with YOLO26n, reads them with PaddleOCR,
and saves the checked text to SQLite.

## Run (Windows, Python 3.12, NVIDIA GPU)
    py -3.12 -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

## Results
Validation on 14 images (16 labels): precision 0.99, recall 1.00,
mAP50-95 0.85. This is a small test set, so real-world results may differ.