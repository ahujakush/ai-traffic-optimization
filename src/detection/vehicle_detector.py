from ultralytics import YOLO
import os
import cv2

# Load YOLOv8 nano model (lightweight + fast)
model = YOLO("yolov8n.pt")

FRAME_INPUT_PATH = "data/frames"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

def detect_vehicles():
    for file in os.listdir(FRAME_INPUT_PATH):
        if file.endswith(".jpg"):
            image_path = os.path.join(FRAME_INPUT_PATH, file)

            results = model(image_path)

            annotated_frame = results[0].plot()

            output_file = os.path.join(OUTPUT_PATH, file)
            cv2.imwrite(output_file, annotated_frame)

            print(f"Processed {file}")

if __name__ == "__main__":
    detect_vehicles()
