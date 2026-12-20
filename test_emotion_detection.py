"""Deterministic unit tests using a mocked Watson response."""
import unittest
from unittest.mock import Mock, patch
import requests
from EmotionDetection import emotion_detector


class EmotionDetectionTests(unittest.TestCase):
    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_joy(self, post):
        response = Mock(status_code=200)
        response.json.return_value = {"emotionPredictions": [{"emotion": {
            "anger": 0.01, "disgust": 0.02, "fear": 0.01,
            "joy": 0.95, "sadness": 0.01,
        }}]}
        post.return_value = response
        self.assertIn("dominant emotion is joy", emotion_detector("I feel happy"))
        post.assert_called_once()

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_blank_input(self, post):
        self.assertIn("Invalid input", emotion_detector("  "))
        post.assert_not_called()

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_bad_request(self, post):
        post.return_value = Mock(status_code=400)
        self.assertIn("Invalid input", emotion_detector("example"))

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_service_failure(self, post):
        post.side_effect = requests.ConnectionError("offline")
        self.assertIn("unavailable", emotion_detector("example"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
