"""
Configuration module for the Siray AI Dify Plugin.

Centralizes application-wide constants, default settings,
and environment-based configuration loading.
"""

import os

# --------------------------------------------------
# Application Metadata
# --------------------------------------------------

APP_NAME = "Siray AI Dify Plugin"
APP_VERSION = "0.1.0"

# --------------------------------------------------
# Environment Configuration
# --------------------------------------------------

# Base URL for the Siray AI API (override via environment variable)
SIRAY_API_BASE_URL = os.getenv("SIRAY_API_BASE_URL", "https://api.siray.ai/v1")

# API key for authentication (must be set in environment)
SIRAY_API_KEY = os.getenv("SIRAY_API_KEY", "")

# Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOG_LEVEL = os.getenv("SIRAY_LOG_LEVEL", "INFO").upper()

# --------------------------------------------------
# Plugin Defaults
# --------------------------------------------------

DEFAULT_TIMEOUT = int(os.getenv("SIRAY_TIMEOUT", "30"))
MAX_RETRIES = int(os.getenv("SIRAY_MAX_RETRIES", "3"))
