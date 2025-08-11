from ultralytics import YOLO

# Load your custom-trained model
model = YOLO('models/best_weed_detector.pt')

# Run inference on a specific image
results = model.predict('data/test/images/resized_784e81599711b37ea13b9a157b758b50fc3809c0_jpg.rf.3b8259553cc14b05df6ebcc8c15012e0.jpg', save=True, conf=0.5)