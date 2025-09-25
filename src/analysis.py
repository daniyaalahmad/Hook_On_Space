import yaml
from datetime import datetime, timedelta

class TemporalAnalysis:
    def __init__(self, config_path='configs/crisis_thresholds.yaml'):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        self.emotion_history = []

    def add_emotion_data(self, emotion_data):
        """Adds new emotion data to the history."""
        emotion_data['timestamp'] = datetime.now()
        self.emotion_history.append(emotion_data)
        self._cleanup_history()

    def _cleanup_history(self):
        """Removes old emotion data from the history."""
        max_duration = max(t['duration_minutes'] for t in self.config['alert_thresholds'].values())
        cutoff = datetime.now() - timedelta(minutes=max_duration)
        self.emotion_history = [e for e in self.emotion_history if e['timestamp'] > cutoff]

    def check_for_crisis(self):
        """
        Checks for sustained negative emotions and returns the highest alert level triggered.
        """
        for alert_level, thresholds in sorted(self.config['alert_thresholds'].items(), key=lambda item: item[1]['duration_minutes'], reverse=True):
            duration = timedelta(minutes=thresholds['duration_minutes'])
            intensity = thresholds['intensity_threshold']
            min_data_points = thresholds.get('min_data_points', 1)

            recent_emotions = [e for e in self.emotion_history if e['timestamp'] > (datetime.now() - duration)]

            if len(recent_emotions) < min_data_points:
                continue

            negative_count = 0
            for emotion_point in recent_emotions:
                is_negative = False
                for emotion, value in emotion_point['emotions'].items():
                    if emotion in self.config['negative_emotions'] and value >= intensity:
                        is_negative = True
                        break
                if is_negative:
                    negative_count += 1

            if negative_count >= min_data_points:
                # Check if the negative points are consecutive from the most recent
                consecutive_negative = 0
                for emotion_point in reversed(recent_emotions):
                    is_negative = False
                    for emotion, value in emotion_point['emotions'].items():
                        if emotion in self.config['negative_emotions'] and value >= intensity:
                            is_negative = True
                            break
                    if is_negative:
                        consecutive_negative += 1
                    else:
                        break

                if consecutive_negative >= min_data_points:
                    return alert_level

        return None