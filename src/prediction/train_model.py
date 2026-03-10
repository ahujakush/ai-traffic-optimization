import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

DATA_PATH = "data/dataset.csv"
MODEL_PATH = "models/congestion_model.pkl"

def train_model():
    df = pd.read_csv(DATA_PATH)

    # Features and label
    X = df[["vehicle_count"]]
    y = df["density"]

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train model
    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    print("Model Performance:\n")
    print(classification_report(y_test, y_pred))

    # Save model
    joblib.dump(model, MODEL_PATH)
    print("\nModel saved successfully!")

if __name__ == "__main__":
    train_model()
