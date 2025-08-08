# Example unit tests for alert service if implemented
from src.services.alert_service import AlertService

def test_send_alert():
    alert_service = AlertService()
    response = alert_service.send_alert("2023-01-22", 1200)
    assert response == "Alert sent successfully"