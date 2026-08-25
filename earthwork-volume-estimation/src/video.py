# pyrefly: ignore [missing-import]
import cv2
import os
import json

# List of potential paths to look for the configuration file
script_dir = os.path.dirname(os.path.abspath(__file__))
config_paths = [
    os.path.join(script_dir, "../video_config.json"), # earthwork-volume-estimation/video_config.json
    os.path.join(script_dir, "video_config.json"),    # earthwork-volume-estimation/src/video_config.json
    "earthwork-volume-estimation/video_config.json",
    "video_config.json"
]

config = {}
for path in config_paths:
    if os.path.exists(path):
        try:
            with open(path, "r") as f:
                config = json.load(f)
            print(f"Loaded configuration from {os.path.abspath(path)}")
            break
        except Exception as e:
            print(f"Error loading config from {path}: {e}")

# Apply configurations with default fallbacks
video_path = config.get("video_path", "earthwork-volume-estimation/data/raw/dronesite.mp4")
output_folder = config.get("output_folder", "earthwork-volume-estimation/data/dronesite")
frame_interval = config.get("frame_interval", 30)

print(f"Video path: {video_path}")
print(f"Output folder: {output_folder}")
print(f"Frame interval: every {frame_interval} frames")

os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print(f"Error: Could not open video file: {video_path}")
    print("Please make sure the file exists and is in the correct path.")
    exit(1)

count = 0
saved = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    if count % frame_interval == 0:
        frame_path = f"{output_folder}/frame_{saved:04d}.jpg"
        cv2.imwrite(frame_path, frame)
        saved += 1

    count += 1

cap.release()

print(f"Saved {saved} frames to {output_folder}.")
