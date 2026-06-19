# 🧱 Containerized Data Processing Pipeline (Python + Docker)

A lightweight, production-style data processing pipeline built using Python and Docker.  
The project demonstrates end-to-end data ingestion, validation, transformation, and output generation in a reproducible containerized environment.

---

## 🚀 Overview

This project simulates a basic enterprise data processing workflow:

- Ingests structured CSV data
- Performs data validation and cleansing
- Applies transformations and enrichment logic
- Generates analytical summary metrics
- Outputs processed data and reports

The pipeline is fully containerized to ensure consistent execution across environments.

---

## 🏗️ Architecture
Input Data (CSV)
↓
Validation Layer
↓
Transformation Layer
↓
Aggregation Layer
↓
Output (Cleaned Data + Summary Report)


All processing runs inside a Docker container with mounted volumes for input/output.

---

## 📁 Project Structure
data-processing-service/
│
├── app/
│ ├── main.py # Pipeline entry point
│ ├── validator.py # Data validation logic
│ ├── processor.py # Transformation + aggregation logic
│
├── data/
│ └── input.csv # Sample input dataset
│
├── output/ # Generated outputs
│ ├── cleaned.csv
│ └── summary.json
│
├── tests/ # Unit tests
├── Dockerfile
├── requirements.txt
└── README.md


---

## ⚙️ How to Run Locally

### 1. Install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### 2. Run pipeline locally
```bash
python app/main.py

---

🐳 Run with Docker
1. Build image
docker build -t data-pipeline .

2. Run container with mounted volumes
docker run --rm \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/output:/app/output \
  data-pipeline
---

📊 Sample Output
Summary Report (JSON)
{
  "total_records": 4,
  "avg_salary": 42500.0,
  "departments": {
    "engineering": 2,
    "finance": 1,
    "hr": 1
  }
}