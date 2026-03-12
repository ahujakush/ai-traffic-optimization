# 🚦 AI-Powered Traffic Flow Optimization System

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![YOLO](https://img.shields.io/badge/Model-YOLOv8-green)

---

# 📌 Project Overview

Traffic congestion is one of the biggest challenges in modern cities. Traditional traffic signals operate on fixed timers and cannot adapt to real-time traffic conditions.

This project presents an **AI-based traffic optimization system** that analyzes traffic frames, detects vehicles using deep learning, predicts congestion levels using machine learning, and adjusts traffic signal timing accordingly.

The system also provides an **interactive dashboard** that visualizes traffic statistics and performance metrics.

---

# ✨ Key Features

- Vehicle detection using **YOLOv8 deep learning model**
- Automatic vehicle counting from traffic frames
- Traffic density classification (**Low / Medium / High**)
- Congestion prediction using a **Machine Learning model**
- Dynamic traffic signal timing optimization
- Real-time **traffic monitoring dashboard**
- Visual analytics using graphs and traffic metrics

---

# 🏗 System Architecture

The system processes traffic data through several stages:

```
Traffic Video Input
      ↓
Frame Extraction
      ↓
Vehicle Detection (YOLO Model)
      ↓
Vehicle Counting
      ↓
Congestion Prediction (Random Forest Model)
      ↓
Signal Timing Optimization
      ↓
Dashboard Visualization
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|--------|
| Python | Core programming language |
| YOLOv8 | Vehicle detection model |
| OpenCV | Image processing |
| Scikit-learn | Machine learning prediction |
| Streamlit | Dashboard interface |
| Pandas & NumPy | Data processing |
| Plotly | Data visualization |

---

# 📂 Project Structure

```
ai_traffic_optimization
│
├── dashboard.py
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── data
│   ├── frames
│   ├── processed
│   └── dataset.csv
│
├── models
│   └── congestion_model.pkl
│
└── src
```

---

# 📊 Dataset

The project uses traffic video frames extracted from publicly available datasets.

Example datasets:

- Traffic Video Analysis Dataset
- Vehicle Detection Dataset

Frames extracted from these videos are used for vehicle detection and congestion estimation.

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/ahujakush/ai-traffic-optimization.git
```

Navigate to the project folder

```bash
cd ai-traffic-optimization
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Project

Run the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

Open the dashboard in your browser:

```
http://localhost:8501
```

---

# 📈 Performance Metrics

The system evaluates traffic conditions using the following metrics:

- Vehicle Count
- Traffic Density Level
- Flow Rate
- Waiting Time
- Throughput
- Congestion Index

---

# 🚀 Future Scope

Possible improvements include:

- Integration with **real-time traffic cameras**
- Multi-intersection traffic control
- IoT sensor integration
- Advanced congestion prediction models
- Smart city deployment

---

# 👨‍💻 Author

**Kush Ahuja**  
Final Year Project

---

# 📜 License

This project is intended for **academic and research purposes only**.
