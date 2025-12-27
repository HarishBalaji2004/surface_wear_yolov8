# Surface Wear and Texture Degradation Detection

This project implements surface wear and texture degradation detection on road surfaces using the YOLOv8 deep learning framework. A pretrained YOLOv8 model is fine-tuned using a dataset containing both images and videos of road surfaces.

## Overview
The model analyzes road surface conditions from images and video frames and generates annotated outputs highlighting degraded or worn regions. Video inputs are processed frame-by-frame to demonstrate near real-time detection capability.

## Dataset
- Road surface images
- Road surface videos  
The dataset includes different surface conditions and visual variations to support effective detection.

## Model
- Framework: YOLOv8 (Ultralytics)
- Base model: Pretrained YOLOv8
- Training: Partial fine-tuning due to computational constraints

## Outputs
- Annotated images
- Annotated videos showing detected regions  
Outputs are automatically saved in the `runs/detect/` directory.

## How to Run

1. Activate virtual environment: venv\Scripts\activate
2. Run detection: python detect.py
3. View results: runs/detect/predict/


## Evaluation
Model performance is assessed using:
- Precision
- Recall
- mAP (Mean Average Precision)  
along with qualitative visual analysis of detection results.

## Notes
- The project focuses on visual detection and demonstration.
- Accuracy metrics depend on training duration and dataset quality.
- The approach can be extended with further fine-tuning and domain-specific datasets.

## Author
Harish Balaji
