from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

from src.analysis import TemporalAnalysis
from src.alerts import AlertSystem
from src.notifications import NotificationSystem
from configs.logging_config import setup_logging
from error_handling import AppError, app_error_handler

# Setup logging
setup_logging()

app = FastAPI()
app.add_exception_handler(AppError, app_error_handler)

# Initialize components
analysis = TemporalAnalysis()
alerts = AlertSystem()
notifications = NotificationSystem()

class EmotionData(BaseModel):
    emotions: Dict[str, float]

@app.post("/emotion")
async def process_emotion_data(data: EmotionData):
    """
    Receives emotion data, processes it for crisis detection,
    and sends alerts if necessary.
    """
    analysis.add_emotion_data(data.dict())
    alert_level = analysis.check_for_crisis()

    if alert_level:
        alert = alerts.generate_alert(alert_level, data.dict())
        if alert:
            notifications.send_alert_to_ground_control(alert)
            return {"status": "alert_sent", "level": alert_level}

    return {"status": "ok"}

@app.post("/override/{alert_level}")
async def manual_override(alert_level: str):
    """Manually overrides an alert level."""
    alerts.manual_override(alert_level)
    return {"status": f"override for '{alert_level}' activated"}

@app.post("/clear_override/{alert_level}")
async def clear_override(alert_level: str):
    """Clears a manual override for an alert level."""
    alerts.clear_override(alert_level)
    return {"status": f"override for '{alert_level}' cleared"}

@app.get("/alerts")
async def get_active_alerts():
    """Returns all active alerts."""
    return {"active_alerts": alerts.get_active_alerts()}