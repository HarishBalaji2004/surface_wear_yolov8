from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/last.pt")

model.train(
    data="data.yaml",
    resume=True
)
