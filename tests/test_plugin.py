"""
Unit tests for the SirayPlugin class.
"""

import unittest
from unittest.mock import patch

from siray_plugin.plugin import SirayPlugin, ConfigurationError


class TestSirayPluginInit(unittest.TestCase):
    """Tests for SirayPlugin initialization."""

    def test_default_attributes(self):
        """Plugin should have sensible defaults after construction."""
        plugin = SirayPlugin()
        self.assertEqual(plugin.name, "Siray AI Dify Plugin")
        self.assertEqual(plugin.version, "0.1.0")
        self.assertFalse(plugin.is_initialized)

    def test_initialize_sets_flag(self):
        """initialize() should set is_initialized to True."""
        plugin = SirayPlugin()
        plugin.initialize()
        self.assertTrue(plugin.is_initialized)


class TestSirayPluginValidation(unittest.TestCase):
    """Tests for configuration validation."""

    @patch("siray_plugin.plugin.SIRAY_API_BASE_URL", "https://api.siray.ai/v1")
    @patch("siray_plugin.plugin.SIRAY_API_KEY", "test-key-123")
    def test_valid_configuration_returns_true(self):
        """validate_configuration returns True when all config is present."""
        plugin = SirayPlugin()
        plugin._api_key = "test-key-123"
        plugin._api_base_url = "https://api.siray.ai/v1"
        self.assertTrue(plugin.validate_configuration())

    def test_missing_api_key_logs_warning(self):
        """validate_configuration should warn when API key is missing."""
        plugin = SirayPlugin()
        plugin._api_key = ""
        # Should not raise, just warn
        result = plugin.validate_configuration()
        self.assertFalse(result)

    def test_missing_base_url_raises(self):
        """validate_configuration should raise when base URL is empty."""
        plugin = SirayPlugin()
        plugin._api_base_url = ""
        with self.assertRaises(ConfigurationError):
            plugin.validate_configuration()


class TestSirayPluginRun(unittest.TestCase):
    """Tests for the run method."""

    def test_run_without_initialize_raises(self):
        """run() before initialize() should raise RuntimeError."""
        plugin = SirayPlugin()
        with self.assertRaises(RuntimeError):
            plugin.run()

    def test_run_after_initialize_succeeds(self):
        """run() after initialize() should complete without errors."""
        plugin = SirayPlugin()
        plugin.initialize()
        # Should not raise
        plugin.run()


class TestSirayPluginHealthCheck(unittest.TestCase):
    """Tests for the health check endpoint."""

    def test_health_check_before_init(self):
        """Health check should report not_initialized before init."""
        plugin = SirayPlugin()
        health = plugin.health_check()
        self.assertEqual(health["status"], "not_initialized")
        self.assertFalse(health["initialized"])

    def test_health_check_after_init(self):
        """Health check should report healthy after init."""
        plugin = SirayPlugin()
        plugin.initialize()
        health = plugin.health_check()
        self.assertEqual(health["status"], "healthy")
        self.assertTrue(health["initialized"])

    def test_health_check_contains_required_keys(self):
        """Health check response should contain all required keys."""
        plugin = SirayPlugin()
        health = plugin.health_check()
        required_keys = {"name", "version", "initialized", "api_configured", "status"}
        self.assertEqual(set(health.keys()), required_keys)


class TestSirayPluginConfig(unittest.TestCase):
    """Tests for the config module."""

    def test_config_imports(self):
        """Config module should export expected constants."""
        from siray_plugin.config import APP_NAME, APP_VERSION, LOG_LEVEL
        self.assertIsInstance(APP_NAME, str)
        self.assertIsInstance(APP_VERSION, str)
        self.assertIn(LOG_LEVEL, ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"))

    def test_package_exports(self):
        """Package __init__ should re-export APP_NAME and APP_VERSION."""
        from siray_plugin import APP_NAME, APP_VERSION
        self.assertEqual(APP_NAME, "Siray AI Dify Plugin")
        self.assertEqual(APP_VERSION, "0.1.0")


if __name__ == "__main__":
    unittest.main()
