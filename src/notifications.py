import logging

logger = logging.getLogger(__name__)

class NotificationSystem:
    def send_alert_to_ground_control(self, alert):
        """
        Simulates sending an alert to ground control.
        In a real system, this would integrate with a messaging queue or API.
        """
        if alert:
            message = (
                f"--- GROUND CONTROL ALERT ---\n"
                f"Level: {alert['level'].upper()}\n"
                f"Time: {alert['timestamp']}\n"
                f"Message: {alert['message']}\n"
                f"Details: {alert['emotion_data']}\n"
                f"--------------------------"
            )
            logger.info("Sending alert to ground control:")
            logger.info(message)
            return True
        return False