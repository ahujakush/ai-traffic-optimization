AI-Powered Traffic Flow Optimization System








Project Overview

Traffic congestion is one of the biggest challenges in modern cities. Traditional traffic signal systems operate on fixed time intervals and cannot adapt to real-time traffic conditions.

This project proposes an AI-based traffic optimization system that analyzes traffic video frames, detects vehicles using deep learning, predicts congestion levels using machine learning, and adjusts signal timing dynamically. The system also provides a dashboard that visualizes traffic statistics and performance metrics.

The goal of this project is to demonstrate how artificial intelligence can support smarter and more efficient traffic management systems.

Key Features

Vehicle detection using YOLOv8 deep learning model

Automatic vehicle counting from traffic frames

Traffic density classification (Low / Medium / High)

Congestion prediction using machine learning model

Dynamic signal timing optimization

Real-time traffic monitoring dashboard

Visual analytics using graphs and traffic metrics

System Architecture

The system processes traffic data through several stages:

Traffic Video Input
→ Frame Extraction
→ Vehicle Detection (YOLO Model)
→ Vehicle Counting
→ Congestion Prediction (Random Forest Model)
→ Signal Timing Optimization
→ Dashboard Visualization

Technologies Used
Technology	Purpose
Python	Core programming language
YOLOv8	Vehicle detection model
OpenCV	Image processing
Scikit-learn	Machine learning prediction
Streamlit	Dashboard interface
Pandas & NumPy	Data processing
Plotly	Data visualization
Project Structure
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
Dataset

The project uses traffic video frames extracted from publicly available datasets.

Example datasets include:

Traffic Video Analysis Dataset (Kaggle)

Vehicle Detection Dataset (Kaggle)

Frames extracted from these videos are used for vehicle detection and congestion estimation.

Installation
Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-traffic-optimization.git
Navigate to the project directory
cd ai-traffic-optimization
Install dependencies
pip install -r requirements.txt
Running the Project

Start the Streamlit dashboard:

streamlit run dashboard.py

Then open the following address in your browser:

http://localhost:8501

The dashboard will display detected vehicles, traffic density level, and signal timing recommendations.

Performance Metrics

The system evaluates traffic performance using the following metrics:

Vehicle Count

Traffic Density Level

Flow Rate

Waiting Time

Throughput

Congestion Index

These metrics help evaluate the effectiveness of the traffic optimization system.

Future Scope

Possible future improvements include:

Integration with real-time traffic camera feeds

Multi-intersection traffic control

IoT sensor integration

Deep learning-based congestion prediction

Smart city deployment

Author

Kush Ahuja
Final Year AI Project

License

This project is intended for academic and research purposes.
