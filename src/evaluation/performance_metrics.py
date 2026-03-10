import pandas as pd

DATA_PATH = "data/dataset.csv"

def calculate_metrics():

    df = pd.read_csv(DATA_PATH)

    avg_vehicle_count = df["vehicle_count"].mean()

    congestion_ratio = len(df[df["density"] == "High"]) / len(df)

    avg_wait_time = 0
    for density in df["density"]:
        if density == "Low":
            avg_wait_time += 10
        elif density == "Medium":
            avg_wait_time += 30
        else:
            avg_wait_time += 60

    avg_wait_time = avg_wait_time / len(df)

    throughput = 100 - (congestion_ratio * 100)

    print("\nTraffic Performance Metrics\n")
    print(f"Average Vehicle Count: {avg_vehicle_count:.2f}")
    print(f"Congestion Ratio: {congestion_ratio:.2f}")
    print(f"Estimated Average Waiting Time: {avg_wait_time:.2f} sec")
    print(f"Traffic Throughput Efficiency: {throughput:.2f}%")

if __name__ == "__main__":
    calculate_metrics()
