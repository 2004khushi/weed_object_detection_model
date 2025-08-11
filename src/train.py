from ultralytics import YOLO

# Load a pre-trained YOLOv9 model
model = YOLO('yolov9c.pt')  # 'c' is for the compact version, 'e' is for the enhanced

# Train the model on your dataset
# The data.yaml file from Roboflow tells the model where to find the data
results = model.train(data='data/data.yaml', epochs=100, imgsz=640)

# You can save the best model weights
model.save('models/best_weed_detector.pt')