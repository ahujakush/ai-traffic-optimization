from ultralytics import YOLO
import os
import csv

model = YOLO("yolov8n.pt")

FRAME_INPUT_PATH = "data/frames"
CSV_OUTPUT = "data/dataset.csv"

VEHICLE_CLASSES = ["car", "truck", "bus", "motorbike"]

def count_vehicles():

    with open(CSV_OUTPUT, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["frame_name", "vehicle_count", "density"])

        for img in os.listdir(FRAME_INPUT_PATH):
            if img.endswith(".jpg"):

                image_path = os.path.join(FRAME_INPUT_PATH, img)
                results = model(image_path)

                vehicle_count = 0

                for box in results[0].boxes:
                    cls_id = int(box.cls[0])
                    class_name = model.names[cls_id]

                    if class_name in VEHICLE_CLASSES:
                        vehicle_count += 1

                # Density classification
                if vehicle_count <= 5:
                    density = "Low"
                elif vehicle_count <= 15:
                    density = "Medium"
                else:
                    density = "High"

                writer.writerow([img, vehicle_count, density])

                print(f"{img} → {vehicle_count} vehicles → {density}")

if __name__ == "__main__":
    count_vehicles()
