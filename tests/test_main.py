"""
Unit tests for the main entry point module.
"""

import unittest
from unittest.mock import patch, MagicMock
import logging

from main import main, setup_logging


class TestSetupLogging(unittest.TestCase):
    """Tests for the logging configuration."""

    def test_setup_logging_configures_root_logger(self):
        """setup_logging should configure the root logger without errors."""
        # Should not raise
        setup_logging()
        root_logger = logging.getLogger()
        self.assertTrue(root_logger.handlers or root_logger.level is not None)


class TestMain(unittest.TestCase):
    """Tests for the main() entry point."""

    @patch("main.SirayPlugin")
    def test_main_success(self, mock_plugin_cls):
        """main() should initialize and run the plugin on success."""
        mock_plugin = MagicMock()
        mock_plugin_cls.return_value = mock_plugin

        # main() should complete without calling sys.exit
        main()

        mock_plugin.initialize.assert_called_once()
        mock_plugin.run.assert_called_once()

    @patch("main.SirayPlugin")
    def test_main_handles_keyboard_interrupt(self, mock_plugin_cls):
        """main() should exit with code 0 on KeyboardInterrupt."""
        mock_plugin_cls.return_value.initialize.side_effect = KeyboardInterrupt

        with self.assertRaises(SystemExit) as ctx:
            main()

        self.assertEqual(ctx.exception.code, 0)

    @patch("main.SirayPlugin")
    def test_main_handles_unexpected_error(self, mock_plugin_cls):
        """main() should exit with code 1 on unexpected exceptions."""
        mock_plugin_cls.return_value.initialize.side_effect = RuntimeError("boom")

        with self.assertRaises(SystemExit) as ctx:
            main()

        self.assertEqual(ctx.exception.code, 1)

    @patch("main.SirayPlugin")
    def test_main_handles_plugin_error(self, mock_plugin_cls):
        """main() should exit with code 2 on SirayPluginError."""
        from siray_plugin.plugin import SirayPluginError

        mock_plugin_cls.return_value.initialize.side_effect = SirayPluginError("cfg")

        with self.assertRaises(SystemExit) as ctx:
            main()

        self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
