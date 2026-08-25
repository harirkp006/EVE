from ultralytics import YOLO

print("Loading model...")

model = YOLO("model/best.pt")

print("Model loaded successfully!")

# Test prediction on an image
# Replace test.jpg with your image path
results = model.predict(
    source="uploads/dronesite.avi",
    save=True
)

print("Prediction completed!")