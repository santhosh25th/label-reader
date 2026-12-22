# 🏷️ Industrial Label Reader

**Turn a photo of an equipment label into a checked, searchable record.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![YOLO26](https://img.shields.io/badge/Detection-YOLO26n-111F68)
![PaddleOCR](https://img.shields.io/badge/OCR-PaddleOCR-0062B0)
![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)

![App screenshot](docs/app.png)

*The motor photo in this screenshot is an AI-generated sample.*

## Why it exists
Copying serial numbers and ratings from equipment labels by hand is slow and easy to get wrong.
This app reads the label and lets a person verify it before it is stored.

## How it works
```mermaid
flowchart LR
    A[📷 Photo] --> B[🔍 YOLO26n finds the label]
    B --> C[✂️ Crop]
    C --> D[📝 PaddleOCR reads text]
    D --> E[✅ Human check]
    E --> F[(🗄️ SQLite)]
```

## Features
- Fine-tuned label detector (pretrained YOLO26n)
- Editable OCR text before saving
- Serial number and equipment ID extraction
- Search, delete and CSV export of records

## Model results
| Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|
| 0.99 | 1.00 | 1.00 | 0.85 |

Fine-Tuned for 100 epochs on an RTX 3050 laptop GPU. The dataset had 68 images, and these scores come from
a validation set of only 14 images (16 labels), so expect lower accuracy on new photos.

## Quick start (Windows, Python 3.12, NVIDIA GPU)
```bash
git clone https://github.com/santhosh25th/label-reader.git
cd label-reader
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
| File | Job |
|---|---|
| `app.py` | Web interface |
| `pipeline.py` | Detection and OCR |
| `database.py` | Field extraction and storage |
| `prepare_images.py` | Cleans downloaded images |
| `split_data.py` | Training and validation split |
| `models/best.pt` | Trained detector |

## Roadmap
- [ ] Add more real-world photos
- [ ] Evaluate on a separate test set
- [ ] Measure OCR character accuracy
- [ ] Extract more fields (voltage, power, RPM)

## Author
**Santhosh S**, third-year B.Tech IT student. Built as an internship project.
