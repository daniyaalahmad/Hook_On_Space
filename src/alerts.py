import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class AlertSystem:
    def __init__(self):
        self.active_alerts = {}
        self.manual_overrides = set()

    def generate_alert(self, alert_level, emotion_data):
        """Generates a new alert or updates an existing one."""
        if alert_level in self.manual_overrides:
            logger.info(f"Alert for level '{alert_level}' is manually overridden. Skipping.")
            return None

        alert = {
            "level": alert_level,
            "timestamp": datetime.now(),
            "emotion_data": emotion_data,
            "message": f"High concern: Sustained '{alert_level}' emotions detected."
        }
        self.active_alerts[alert_level] = alert
        logger.warning(f"Generated alert: {alert['message']}")
        return alert

    def get_active_alerts(self):
        """Returns all active alerts."""
        return list(self.active_alerts.values())

    def manual_override(self, alert_level):
        """Manually overrides an alert level."""
        logger.info(f"Manually overriding alerts for level '{alert_level}'.")
        self.manual_overrides.add(alert_level)
        if alert_level in self.active_alerts:
            del self.active_alerts[alert_level]

    def clear_override(self, alert_level):
        """Clears a manual override for an alert level."""
        logger.info(f"Clearing manual override for alert level '{alert_level}'.")
        if alert_level in self.manual_overrides:
            self.manual_overrides.remove(alert_level)