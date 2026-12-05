import os
import unittest
from unittest.mock import patch

from main import get_api_key, get_aqi_level


class ApiKeyTests(unittest.TestCase):
    def test_saved_key_takes_precedence_over_environment(self):
        with patch.dict(os.environ, {"OWM_API_KEY": " environment-key "}):
            self.assertEqual(get_api_key({"api_key": " saved-key "}), "saved-key")

    def test_environment_key_is_used_when_no_saved_key_exists(self):
        with patch.dict(os.environ, {"OWM_API_KEY": " environment-key "}):
            self.assertEqual(get_api_key({}), "environment-key")

    def test_blank_keys_are_treated_as_missing(self):
        with patch.dict(os.environ, {"OWM_API_KEY": "  "}):
            self.assertIsNone(get_api_key({"api_key": "  "}))


class AqiLevelTests(unittest.TestCase):
    def test_known_aqi_levels(self):
        self.assertEqual(get_aqi_level(1)[0], "Good")
        self.assertEqual(get_aqi_level(5)[0], "Very Unhealthy")

    def test_unknown_aqi_level(self):
        self.assertEqual(get_aqi_level(0)[0], "Unknown")


if __name__ == "__main__":
    unittest.main()
