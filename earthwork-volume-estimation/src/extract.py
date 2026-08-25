# pyrefly: ignore [missing-import]
import cv2
import os

video_path = "data/raw/drone.mp4"
output_folder = "data/frames"

os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)

count = 0
saved = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Save every 30th frame
    if count % 30 == 0:
        frame_path = f"{output_folder}/frame_{saved:04d}.jpg"
        cv2.imwrite(frame_path, frame)
        saved += 1

    count += 1

cap.release()

print(f"Saved {saved} frames.")