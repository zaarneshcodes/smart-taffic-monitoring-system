import cv2
import os

video = "traffic.mp4"
output_folder = "obj_train_data"

cap = cv2.VideoCapture(video)

frame_number = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    filename = f"frame_{frame_number:06d}.jpg"
    cv2.imwrite(os.path.join(output_folder, filename), frame)

    frame_number += 1

cap.release()

print("Frames extracted:", frame_number)