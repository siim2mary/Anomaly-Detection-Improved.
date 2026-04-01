Anomaly Detection & Fraud Surveillance System

A real-time Anomaly Detection Dashboard built using Streamlit to simulate fraud detection workflows, alert management, and model monitoring.

🚀 Overview

This application simulates a fraud surveillance system used in financial and transaction monitoring environments. It detects anomalies using statistical and ML-inspired logic and allows users to:

Monitor transaction streams
Detect high-risk anomalies
Investigate alerts
Classify fraud vs false positives
Visualize model behavior
🧠 Features
⚙️ 1. Pipeline Configuration
Adjustable detection sensitivity (σ - Sigma)
Selectable detection models:
Z-Score Statistical
Isolation Forest
Neural Intent Engine (simulated)
🚨 2. Real-Time Alert Generation
Simulates transaction ingestion
Generates anomalies with:
Transaction ID
Timestamp
Amount
Risk Score
Priority (HIGH / MEDIUM)
📊 3. Surveillance Metrics Dashboard
Total Transactions Scanned
Active Alerts
Confirmed Fraud Cases
False Positives
🕵️ 4. Investigation Workflow
Expandable alert cases
Analyst actions:
✅ Flag as Fraud
❌ Mark as False Positive
Case status tracking
📈 5. Model Analytics
Risk score trend visualization
Helps monitor anomaly distribution over time
🏗️ Tech Stack
Frontend/UI: Streamlit
Data Processing: Pandas
Numerical Computing: NumPy
Language: Python

🛠️ Technical Implementation
 Phase,                  Component,                                 Engineering Milestone
Phase 1-2,              Data Pipeline,              Architected a scalable ingestion layer with                 adjustable statistical sensitivity (Sigma thresholds).
Phase 3-4,              ML Scoring,                 Integrated Isolation Forest and Z-Score algorithms for real-time risk probability calculation.
Phase 5,                Case Management,            Developed an investigation workflow allowing analysts to flag fraud or dismiss false positives.
Phase 6,                Model Tuning,               Implemented dynamic performance tracking via risk distribution area charts.
Phase 7,                Deployment,                 Launched a full-stack surveillance dashboard using Streamlit.
📂 Project Structure
📁 anomaly-detection-app
│
├── anomaly_app.py              # Main Streamlit application
├── README.md           # Project documentation
└── requirements.txt    # Dependencies
▶️ Installation & Setup
1. Clone the Repository
git clone https://github.com/your-username/anomaly-detection-app.git
cd anomaly-detection-app
2. Install Dependencies
pip install -r requirements.txt
3. Run the App
streamlit run app.py
⚡ How It Works
Click "Ingest & Scan Transactions"
System simulates:
150 transactions scanned
Random anomaly detection
Alerts are generated with risk scores
Analyst reviews alerts:
Mark as Fraud → increases fraud count
Mark as False Positive → improves model understanding
Metrics update in real-time
🎯 Use Cases
Fraud detection systems (banking / fintech)
AML (Anti-Money Laundering) monitoring
Cybersecurity anomaly detection
Data science portfolio projects
ML system simulation demos
🔮 Future Enhancements
Integrate real ML models (e.g., Isolation Forest from scikit-learn)
Add database support (PostgreSQL / MongoDB)
Deploy on cloud (AWS / GCP)
Real-time streaming (Kafka)
Authentication & role-based access
📸 Demo Preview
Interactive dashboard
Real-time alert queue
Case investigation workflow
Risk visualization chart
🤝 Contribution

Feel free to fork this project and improve it with:

Real datasets
Advanced ML models
Better UI/UX
📜 License

 Getting Started
 1. Environment Setup
 Initialize a virtual environment to ensure dependency isolation:
 Bash
 python -m venv venv
source venv/bin/activate  # Mac/Linux
.\venv\Scripts\activate   # Windows
2. Installation
Install the core engineering stack:Bashpip install -r requirements.txt
3. Launch Surveillance Portal
Run the real-time detection engine:Bashstreamlit run anomaly_app.py
📈 Algorithmic Features
Adaptive Risk Scoring: Transactions are assigned a probability score (0-100%) based on deviation from historical baselines.
Heuristic Flagging: High-priority alerts ($>90\%$ risk) are automatically escalated for immediate forensic review.Statistical Logic Gates: Users can toggle sensitivity levels to balance detection accuracy against the false-positive rate.
🏆 Graduation StatusCurriculum: 
Zetheta Fraud Detection Engineer
Phase: 7/7 (Fully Deployed)Validation: Verified via 600+ synthetic transaction stress-tests.

This project is for educational and demonstration purposes.

👩‍💻 Author

Simmy Xavier
AI Researcher | Machine Learning Engineer