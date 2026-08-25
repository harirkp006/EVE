# pyrefly: ignore [missing-import]
import cv2
import os

video_path = "earthwork-volume-estimation/data/raw/dronesite.mp4"
output_folder = "earthwork-volume-estimation/data/dronesite"


os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)

count = 0
saved = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    if count % 30 == 0:
        frame_path = f"{output_folder}/frame_{saved:04d}.jpg"
        cv2.imwrite(frame_path, frame)
        saved += 1

    count += 1

cap.release()

print(f"Saved {saved} frames.")
