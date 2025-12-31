from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/last.pt")

model.predict(
    source="road_inputs",
    conf=0.25,
    save=True,
    stream=True
)