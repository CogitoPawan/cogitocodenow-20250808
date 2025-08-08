anomaly-detection
│   README.md
│   requirements.txt
├───config
│       config.py
├───src
│   ├───app.py
│   ├───models.py
│   ├───routes.py
│   ├───services
│   │       anomaly_detection_service.py
│   │       alert_service.py
│   │
│   ├───utils
│   │       logger.py
│   │
│   ├───tests
│           test_anomaly_detection_service.py
│           test_alert_service.py

# Anomaly Detection from Weekly Sales Data

## Project Description
A system implementing anomaly detection on weekly sales data to identify outliers, sending real-time alerts, and providing a user-friendly interface for visualization.

## Requirements
- Python 3.9+
- PostgreSQL
- Redis
- Docker (for containerized deployment)
- Azure DevOps (for CI/CD)

## Setup Instructions
1. Clone the repository:

2. Create virtual environment and install dependencies:

3. Configure your database settings in `config/config.py`.

4. Run the application:

5. Run tests:

## Development Tools
- Flask
- FastAPI
- SQLAlchemy
- PostgreSQL
- Redis
- React.js
- Tailwind CSS
- Docker
- Azure DevOps

## Architecture
See `architecture_diagram.png` for detailed system architecture.

Flask==2.1.2
FastAPI==0.78.0
SQLAlchemy==1.4.32
psycopg2==2.9.1
redis==4.3.0
PyJWT==2.4.0
requests==2.27.1
pytest==7.1.2

# Example unit tests for alert service if implemented
from src.services.alert_service import AlertService

def test_send_alert():
    alert_service = AlertService()
    response = alert_service.send_alert("2023-01-22", 1200)
    assert response == "Alert sent successfully"