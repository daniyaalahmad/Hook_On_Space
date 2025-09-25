import pytest
import yaml
from src.analysis import TemporalAnalysis
from datetime import datetime, timedelta
from freezegun import freeze_time

@pytest.fixture
def analysis_fixture():
    # Create a dummy config for testing
    config = {
        'negative_emotions': ['sadness', 'anger'],
        'alert_thresholds': {
            'low': {'duration_minutes': 5, 'intensity_threshold': 0.7, 'min_data_points': 2},
            'high': {'duration_minutes': 10, 'intensity_threshold': 0.8, 'min_data_points': 3}
        }
    }
    with open('tests/test_config.yaml', 'w') as f:
        yaml.dump(config, f)

    analysis = TemporalAnalysis(config_path='tests/test_config.yaml')
    return analysis

def test_no_crisis(analysis_fixture):
    analysis_fixture.add_emotion_data({'emotions': {'sadness': 0.5}})
    assert analysis_fixture.check_for_crisis() is None

def test_low_alert(analysis_fixture):
    with freeze_time("2023-01-01 12:00:00") as freezer:
        analysis_fixture.add_emotion_data({'emotions': {'sadness': 0.75}})
        freezer.tick(timedelta(seconds=1))
        analysis_fixture.add_emotion_data({'emotions': {'sadness': 0.75}})
        assert analysis_fixture.check_for_crisis() == 'low'

def test_high_alert(analysis_fixture):
    with freeze_time("2023-01-01 12:00:00") as freezer:
        # Move time to a point where we can add recent data
        freezer.move_to("2023-01-01 12:05:00")

        # Add data points that fall within the 'high' alert window
        for _ in range(3):
            analysis_fixture.add_emotion_data({'emotions': {'anger': 0.85}})
            freezer.tick(timedelta(seconds=1))

        # Move time forward, but keep the data points within the 10-minute window
        freezer.move_to("2023-01-01 12:11:00")
        assert analysis_fixture.check_for_crisis() == 'high'

def test_false_positive_reduction(analysis_fixture):
    analysis_fixture.add_emotion_data({'emotions': {'sadness': 0.75}})
    assert analysis_fixture.check_for_crisis() is None, "Should not trigger with only one data point"

def test_history_cleanup(analysis_fixture):
    with freeze_time("2023-01-01 12:00:00") as freezer:
        analysis_fixture.add_emotion_data({'emotions': {'sadness': 0.9}})
        freezer.move_to("2023-01-01 12:21:00")
        analysis_fixture._cleanup_history()
        assert len(analysis_fixture.emotion_history) == 0