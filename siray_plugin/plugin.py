"""
Core plugin logic for the Siray AI Dify Plugin.

This module contains the main plugin class that handles initialization,
configuration validation, and execution of the Siray AI integration
within the Dify platform.

Usage::

    from siray_plugin.plugin import SirayPlugin

    plugin = SirayPlugin()
    plugin.initialize()
    plugin.run()
"""

import logging

from siray_plugin.config import (
    APP_NAME,
    APP_VERSION,
    SIRAY_API_KEY,
    SIRAY_API_BASE_URL,
    DEFAULT_TIMEOUT,
    MAX_RETRIES,
)

logger = logging.getLogger(__name__)


class SirayPluginError(Exception):
    """Base exception for Siray plugin errors."""


class ConfigurationError(SirayPluginError):
    """Raised when required configuration is missing or invalid."""


class SirayPlugin:
    """
    Main plugin class for the Siray AI Dify integration.

    Attributes:
        name: Human-readable plugin name.
        version: Current plugin version string.
        is_initialized: Whether the plugin has been successfully initialized.
    """

    def __init__(self):
        self.name = APP_NAME
        self.version = APP_VERSION
        self.is_initialized = False
        self._api_base_url = SIRAY_API_BASE_URL
        self._api_key = SIRAY_API_KEY
        self._timeout = DEFAULT_TIMEOUT
        self._max_retries = MAX_RETRIES

    def validate_configuration(self):
        """
        Validate that all required configuration values are present.

        Raises:
            ConfigurationError: If required configuration is missing.
        """
        warnings = []

        if not self._api_key:
            warnings.append(
                "SIRAY_API_KEY is not set. "
                "API features will be unavailable until configured."
            )

        if not self._api_base_url:
            raise ConfigurationError("SIRAY_API_BASE_URL must be set.")

        for warning in warnings:
            logger.warning(warning)

        return len(warnings) == 0

    def initialize(self):
        """
        Initialize the plugin and its components.

        Validates configuration and prepares the plugin for execution.

        Raises:
            ConfigurationError: If critical configuration is missing.
        """
        logger.info("Initializing %s v%s...", self.name, self.version)

        self.validate_configuration()

        # Future integration points:
        # - Initialize Siray API client
        # - Register Dify plugin hooks
        # - Load cached data or state

        self.is_initialized = True
        logger.info("Initialization complete.")

    def run(self):
        """
        Execute the main plugin logic.

        Raises:
            RuntimeError: If the plugin has not been initialized.
        """
        if not self.is_initialized:
            raise RuntimeError(
                "Plugin must be initialized before running. "
                "Call initialize() first."
            )

        logger.info("%s is running.", self.name)
        logger.info("Foundation setup successful — ready for API integration.")

    def health_check(self):
        """
        Perform a basic health check of the plugin.

        Returns:
            dict: Health status including name, version, and readiness.
        """
        return {
            "name": self.name,
            "version": self.version,
            "initialized": self.is_initialized,
            "api_configured": bool(self._api_key),
            "status": "healthy" if self.is_initialized else "not_initialized",
        }
