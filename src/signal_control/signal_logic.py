import csv
from src.prediction.congestion_predictor import predict_density

INPUT_CSV = "data/dataset.csv"

def signal_decision(density):

    if density == "Low":
        return 30
    elif density == "Medium":
        return 60
    else:
        return 90

def simulate_signal_control():

    with open(INPUT_CSV, mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            frame = row["frame_name"]
            vehicle_count = int(row["vehicle_count"])

            # ML prediction instead of rule-based
            predicted_density = predict_density(vehicle_count)

            green_time = signal_decision(predicted_density)

            print(f"{frame} → {vehicle_count} vehicles → Predicted: {predicted_density} → Green Light: {green_time} sec")

if __name__ == "__main__":
    simulate_signal_control()
